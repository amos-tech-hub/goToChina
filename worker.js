/**
 * Cloudflare Worker entry point for SinoCareRoute
 * - Handles POST /api/lead -> forwards to Feishu / Slack / Webhook via env.WEBHOOK_URL
 * - Serves all static pages & assets from ./web via env.ASSETS
 */

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/api/lead" && request.method === "POST") {
      try {
        const body = await request.json();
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

        if (env.WEBHOOK_URL) {
          const summary = [
            "【SinoCareRoute 新线索】",
            `姓名: ${name}`,
            `邮箱: ${email}`,
            `专科方向: ${track}`,
            `意向城市: ${city}`,
            `WhatsApp/Telegram: ${contact || "未填写"}`,
            `行程说明: ${notes}`,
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
