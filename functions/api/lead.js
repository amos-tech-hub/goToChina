/**
 * Cloudflare Pages Function: POST /api/lead
 * Receives custom medical route & bilingual escort inquiries from SinoCareRoute.
 *
 * Setup in Cloudflare Pages -> Settings -> Environment variables:
 *   WEBHOOK_URL = Your Feishu / Slack / Discord / Formspree / Make.com webhook URL
 */

export async function onRequestPost(context) {
  try {
    const body = await context.request.json();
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

    const webhookUrl = context.env.WEBHOOK_URL;
    if (webhookUrl) {
      const summary = [
        `New SinoCareRoute Lead`,
        `Name: ${name}`,
        `Email: ${email}`,
        `Specialty: ${track}`,
        `City: ${city}`,
        `WhatsApp/Telegram: ${contact || "None"}`,
        `Notes: ${notes}`,
      ].join("\n");

      await fetch(webhookUrl, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          // Compatible with Formspree, Zapier, Make, Slack, and Feishu (text/content)
          name,
          email,
          track,
          city,
          contact,
          notes,
          text: summary,
          msg_type: "text",
          content: { text: summary },
        }),
      });
    }

    return new Response(
      JSON.stringify({ ok: true, message: "Request received." }),
      { status: 200, headers: { "Content-Type": "application/json" } }
    );
  } catch (err) {
    return new Response(
      JSON.stringify({ ok: false, error: "Could not process request." }),
      { status: 500, headers: { "Content-Type": "application/json" } }
    );
  }
}
