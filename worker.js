/**
 * Cloudflare Worker entry point for SinoCareRoute
 * - Single backend source of truth for POST /api/lead
 * - Fails loudly (503) if WEBHOOK_URL is missing (prevents silent lead loss)
 * - Anti-spam: honeypot check + dwell-time check + per-IP rate limiting + optional Turnstile
 * - Serves all static assets from ./web via env.ASSETS
 */

const RATE_WINDOW_MS = 10 * 60 * 1000; // 10 minutes
const MAX_REQUESTS_PER_IP = 5;
const ipHits = new Map();

function isRateLimited(ip) {
  const now = Date.now();
  const timestamps = (ipHits.get(ip) || []).filter((t) => now - t < RATE_WINDOW_MS);
  if (timestamps.length >= MAX_REQUESTS_PER_IP) {
    ipHits.set(ip, timestamps);
    return true;
  }
  timestamps.push(now);
  ipHits.set(ip, timestamps);
  return false;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // 301 canonical redirect: www.sinocareroute.com -> sinocareroute.com
    if (url.hostname === "www.sinocareroute.com") {
      url.hostname = "sinocareroute.com";
      url.protocol = "https:";
      return Response.redirect(url.toString(), 301);
    }

    // Redirect legacy /favicon.ico requests to /favicon.svg to eliminate 404 noise
    if (url.pathname === "/favicon.ico") {
      return Response.redirect(`${url.origin}/favicon.svg`, 301);
    }

    if (url.pathname === "/api/lead" && request.method === "POST") {
      try {
        const clientIp = request.headers.get("CF-Connecting-IP") || "unknown";
        if (isRateLimited(clientIp)) {
          return new Response(
            JSON.stringify({ ok: false, error: "Too many requests. Please wait a few minutes." }),
            { status: 429, headers: { "Content-Type": "application/json" } }
          );
        }

        const body = await request.json();

        // Anti-spam honeypot & instant bot submit trap
        if (String(body.company_website || "").trim().length > 0) {
          return new Response(
            JSON.stringify({ ok: true, message: "Request received." }),
            { status: 200, headers: { "Content-Type": "application/json" } }
          );
        }
        if (typeof body.dwellMs === "number" && body.dwellMs < 1200) {
          return new Response(
            JSON.stringify({ ok: false, error: "Submission rejected." }),
            { status: 400, headers: { "Content-Type": "application/json" } }
          );
        }

        // Optional Cloudflare Turnstile verification if TURNSTILE_SECRET is configured
        if (env.TURNSTILE_SECRET) {
          const token = String(body.turnstileToken || "").trim();
          const verifyResp = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
            method: "POST",
            headers: { "Content-Type": "application/x-www-form-urlencoded" },
            body: new URLSearchParams({
              secret: env.TURNSTILE_SECRET,
              response: token,
              remoteip: clientIp,
            }),
          });
          const verifyData = await verifyResp.json();
          if (!verifyData.success) {
            return new Response(
              JSON.stringify({ ok: false, error: "Human verification failed." }),
              { status: 403, headers: { "Content-Type": "application/json" } }
            );
          }
        }

        const name = String(body.name || "").trim();
        const email = String(body.email || "").trim();
        const track = String(body.track || "").trim();
        const city = String(body.city || "Flexible").trim();
        const contact = String(body.contact || "").trim();
        const notes = String(body.notes || "").trim();

        if (name.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || notes.length < 10) {
          return new Response(
            JSON.stringify({ ok: false, error: "Invalid name, email, or trip notes." }),
            { status: 400, headers: { "Content-Type": "application/json" } }
          );
        }

        // Fail loudly if WEBHOOK_URL is not configured — never silently drop leads
        if (!env.WEBHOOK_URL) {
          return new Response(
            JSON.stringify({ ok: false, error: "Lead delivery channel is not configured." }),
            { status: 503, headers: { "Content-Type": "application/json" } }
          );
        }

        const summary = [
          "【SinoCareRoute 新线索】",
          `姓名: ${name}`,
          `邮箱: ${email}`,
          `专科方向: ${track}`,
          `意向城市: ${city}`,
          `WhatsApp/Telegram: ${contact || "未填写"}`,
          `行程说明: ${notes}`,
          `来源 IP: ${clientIp}`,
        ].join("\n");

        const resp = await fetch(env.WEBHOOK_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            msg_type: "text",
            content: { text: summary },
            text: summary,
          }),
        });

        if (!resp.ok) {
          return new Response(
            JSON.stringify({ ok: false, error: "Webhook delivery failed." }),
            { status: 502, headers: { "Content-Type": "application/json" } }
          );
        }

        return new Response(
          JSON.stringify({ ok: true, message: "Request received." }),
          { status: 200, headers: { "Content-Type": "application/json" } }
        );
      } catch (_) {
        return new Response(
          JSON.stringify({ ok: false, error: "Could not process request." }),
          { status: 500, headers: { "Content-Type": "application/json" } }
        );
      }
    }

    return env.ASSETS.fetch(request);
  },
};
