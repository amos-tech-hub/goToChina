/**
 * YardCurb Cloudflare Worker
 *
 * Routes:
 *   GET  /api/config           -> Mode info (live vs demo), credit packs, Turnstile site key
 *   POST /api/auth/login       -> Email sign-in with 2 free credits + signed HttpOnly session cookie
 *   POST /api/auth/logout      -> Clear session cookie
 *   GET  /api/me               -> Current user email, credits, recent generations
 *   POST /api/generate         -> Structure-locked FLUX Kontext edit + Gemini climate plant/budget plan
 *   POST /api/reroll           -> 1 free reroll per generation when structure glitches
 *   POST /api/checkout         -> One-time credit pack checkout (Creem / Lemon Squeezy)
 *   POST /api/webhook/payment  -> Verified webhook that idempotently adds credits in D1
 *   GET  /api/media/:key       -> Serves generated images stored in R2
 *   *                          -> Static assets from ./web via env.ASSETS
 */

const PACKS = {
  homeowner: {
    id: "homeowner",
    name: "Homeowner pack",
    credits: 15,
    priceUsd: 9,
    amountCents: 900,
    perImage: "$0.60",
  },
  makeover: {
    id: "makeover",
    name: "Full outdoor pack",
    credits: 45,
    priceUsd: 19,
    amountCents: 1900,
    perImage: "$0.42",
  },
  pro: {
    id: "pro",
    name: "Pro contractor pack",
    credits: 150,
    priceUsd: 49,
    amountCents: 4900,
    perImage: "$0.33",
  },
};

const AREA_PROMPTS = {
  "front-yard": "front yard landscaping, lawn, walkway, and garden beds",
  "backyard": "backyard lawn, patio living space, seating area, and perimeter plantings",
  "exterior": "house exterior siding paint, trim color, shutters, garage door finish, and foundation shrubs",
  "patio": "outdoor patio, deck flooring, pergola structure, seating furniture, and planter borders",
};

const STYLE_PROMPTS = {
  "modern-native": "modern low maintenance native garden with curved stone edging, ornamental grasses, evergreen shrubs, and clean mulch beds",
  "xeriscape": "water wise xeriscape landscaping with decomposed granite paths, architectural boulders, agave, lavender, rosemary, and drought tolerant native perennials",
  "modern-farmhouse": "crisp modern farmhouse curb appeal with warm off white siding, matte charcoal window trim, natural cedar wood accents, and neat boxwood plus white hydrangea beds",
  "cottage-garden": "lush layered cottage garden with flagstone stepping stones, perennial flower borders, climbing roses, and soft warm pathway lights",
  "japanese-zen": "serene Japanese zen garden with raked gravel, sculpted Japanese maple, moss mounds, natural stepping stones, and bamboo screening",
  "mediterranean": "sunlit Mediterranean courtyard with terracotta planters, olive or cypress trees, gravel terrace, limestone pavers, and lavender borders",
};

const ELEMENT_PROMPTS = {
  "fire-pit": "a built in circular natural stone fire pit with four wood Adirondack chairs",
  "pergola": "a natural cedar wood pergola shading the patio seating zone",
  "pathway": "a curved natural flagstone walkway with dark stone border edging",
  "lighting": "subtle warm brass low voltage pathway lights and uplighting on key trees",
  "native-plants": "region appropriate low maintenance native perennial shrubs and ornamental grasses",
  "dark-trim": "fresh matte charcoal exterior trim and natural cedar front porch accents",
};

const PAINT_PALETTES = {
  "sw-alabaster-iron": {
    id: "sw-alabaster-iron",
    brand: "Sherwin-Williams",
    label: "Alabaster + Iron Ore",
    body: { code: "SW 7008", name: "Alabaster", hex: "#EDEAE0", sheen: "Exterior Satin" },
    trim: { code: "SW 7069", name: "Iron Ore", hex: "#434341", sheen: "Exterior Semi Gloss" },
    door: { code: "Natural Cedar", name: "Warm Cedar Stain", hex: "#9E6B43", sheen: "UV Spar Urethane" },
  },
  "sw-urbane-pure": {
    id: "sw-urbane-pure",
    brand: "Sherwin-Williams",
    label: "Urbane Bronze + Pure White",
    body: { code: "SW 7048", name: "Urbane Bronze", hex: "#54504A", sheen: "Exterior Satin" },
    trim: { code: "SW 7005", name: "Pure White", hex: "#EDECE6", sheen: "Exterior Semi Gloss" },
    door: { code: "SW 7005", name: "Pure White", hex: "#EDECE6", sheen: "Exterior Semi Gloss" },
  },
  "sw-agreeable-tricorn": {
    id: "sw-agreeable-tricorn",
    brand: "Sherwin-Williams",
    label: "Agreeable Gray + Tricorn Black",
    body: { code: "SW 7029", name: "Agreeable Gray", hex: "#D1CBC1", sheen: "Exterior Satin" },
    trim: { code: "SW 6258", name: "Tricorn Black", hex: "#2F2F30", sheen: "Exterior Semi Gloss" },
    door: { code: "SW 6258", name: "Tricorn Black", hex: "#2F2F30", sheen: "Exterior Semi Gloss" },
  },
  "sw-clary-alabaster": {
    id: "sw-clary-alabaster",
    brand: "Sherwin-Williams",
    label: "Clary Sage + Alabaster",
    body: { code: "SW 6178", name: "Clary Sage", hex: "#A8AC97", sheen: "Exterior Satin" },
    trim: { code: "SW 7008", name: "Alabaster", hex: "#EDEAE0", sheen: "Exterior Semi Gloss" },
    door: { code: "SW 7048", name: "Urbane Bronze", hex: "#54504A", sheen: "Exterior Semi Gloss" },
  },
  "bm-whitedove-halenavy": {
    id: "bm-whitedove-halenavy",
    brand: "Benjamin Moore",
    label: "White Dove + Hale Navy",
    body: { code: "OC-17", name: "White Dove", hex: "#F0EDE5", sheen: "Aura Exterior Low Lustre" },
    trim: { code: "HC-154", name: "Hale Navy", hex: "#3D4652", sheen: "Aura Exterior Soft Gloss" },
    door: { code: "HC-154", name: "Hale Navy", hex: "#3D4652", sheen: "Aura Exterior Soft Gloss" },
  },
  "bm-revere-wroughtiron": {
    id: "bm-revere-wroughtiron",
    brand: "Benjamin Moore",
    label: "Revere Pewter + Wrought Iron",
    body: { code: "HC-172", name: "Revere Pewter", hex: "#CBC6BA", sheen: "Aura Exterior Low Lustre" },
    trim: { code: "2124-10", name: "Wrought Iron", hex: "#44474A", sheen: "Aura Exterior Soft Gloss" },
    door: { code: "Natural Cedar", name: "Warm Cedar Stain", hex: "#9E6B43", sheen: "UV Spar Urethane" },
  },
};

const LOCAL_SHARE_STORE = new Map();

const DISPOSABLE_EMAIL_DOMAINS = new Set([
  "mailinator.com", "guerrillamail.com", "guerrillamail.net", "10minutemail.com",
  "tempmail.com", "temp-mail.org", "yopmail.com", "sharklasers.com", "trashmail.com",
  "dispostable.com", "getnada.com", "mohmal.com", "throwawaymail.com", "maildrop.cc",
  "fakeinbox.com", "mintemail.com", "emailondeck.com", "burnermail.io", "mailnesia.com",
]);

function normalizeEmail(raw) {
  const email = String(raw || "").trim().toLowerCase();
  const at = email.indexOf("@");
  if (at <= 0) return email;
  let local = email.slice(0, at);
  const domain = email.slice(at + 1);
  // Strip +alias tags (e.g. user+1@gmail.com -> user@gmail.com) and Gmail dots to block free-credit farming
  const plusIdx = local.indexOf("+");
  if (plusIdx > 0) local = local.slice(0, plusIdx);
  if (domain === "gmail.com" || domain === "googlemail.com") {
    local = local.replace(/\./g, "");
    return `${local}@gmail.com`;
  }
  return `${local}@${domain}`;
}

function isDisposableEmail(email) {
  const domain = email.split("@")[1] || "";
  return DISPOSABLE_EMAIL_DOMAINS.has(domain);
}

async function sha256Hex(str) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(str));
  return Array.from(new Uint8Array(buf), (b) => b.toString(16).padStart(2, "0")).join("").slice(0, 24);
}

function isAllowedOrigin(request, url) {
  const origin = request.headers.get("Origin");
  if (!origin) return true; // Non-browser / direct API client
  try {
    const o = new URL(origin);
    return (
      o.origin === url.origin ||
      o.hostname === "yardcurb.app" ||
      o.hostname === "www.yardcurb.app" ||
      o.hostname.endsWith(".workers.dev") ||
      o.hostname === "127.0.0.1" ||
      o.hostname === "localhost"
    );
  } catch {
    return false;
  }
}

async function checkRateLimit(env, key, limit, windowSec) {
  if (!env.DB) return { allowed: true, count: 1 };
  const now = Math.floor(Date.now() / 1000);
  const row = await env.DB.prepare("SELECT count, window_start FROM rate_limits WHERE key = ?")
    .bind(key)
    .first();

  if (!row || now - Number(row.window_start) >= windowSec) {
    await env.DB.prepare(
      "INSERT INTO rate_limits (key, count, window_start) VALUES (?, 1, ?) ON CONFLICT(key) DO UPDATE SET count = 1, window_start = ?"
    )
      .bind(key, now, now)
      .run();
    return { allowed: true, count: 1 };
  }

  const next = Number(row.count) + 1;
  if (next > limit) {
    return { allowed: false, count: row.count, retryAfter: Math.max(1, windowSec - (now - Number(row.window_start))) };
  }
  await env.DB.prepare("UPDATE rate_limits SET count = count + 1 WHERE key = ?")
    .bind(key)
    .run();
  return { allowed: true, count: next };
}

const DEMO_AFTER_BY_AREA = {
  "front-yard": "/images/front-after.jpg",
  "backyard": "/images/backyard-after.jpg",
  "exterior": "/images/exterior-after.jpg",
  "patio": "/images/backyard-after.jpg",
};

function json(data, status = 200, extraHeaders = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
      ...extraHeaders,
    },
  });
}

function getCookie(request, name) {
  const cookieHeader = request.headers.get("Cookie") || "";
  const parts = cookieHeader.split(";").map((p) => p.trim());
  for (const part of parts) {
    const idx = part.indexOf("=");
    if (idx > 0 && part.slice(0, idx) === name) {
      return decodeURIComponent(part.slice(idx + 1));
    }
  }
  return null;
}

async function hmacSign(secret, payloadStr) {
  const enc = new TextEncoder();
  const key = await crypto.subtle.importKey(
    "raw",
    enc.encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const sigBuf = await crypto.subtle.sign("HMAC", key, enc.encode(payloadStr));
  const bytes = new Uint8Array(sigBuf);
  return Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
}

async function verifyStandardWebhook(secret, rawBody, headers) {
  const whId = headers.get("webhook-id") || "";
  const whTs = headers.get("webhook-timestamp") || "";
  const whSig = headers.get("webhook-signature") || "";
  if (!whId || !whTs || !whSig || !secret) return false;

  const cleanSecret = secret.startsWith("whsec_") ? secret.slice(6) : secret;
  const keyBytes = Uint8Array.from(atob(cleanSecret), (c) => c.charCodeAt(0));
  const key = await crypto.subtle.importKey(
    "raw",
    keyBytes,
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const signedPayload = `${whId}.${whTs}.${rawBody}`;
  const sigBuf = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(signedPayload));
  const expectedB64 = btoa(String.fromCharCode(...new Uint8Array(sigBuf)));

  const candidates = whSig.split(/\s+/);
  return candidates.some((part) => {
    const [, sigVal] = part.split(",");
    return sigVal === expectedB64;
  });
}

async function encodeSession(env, sessionObj) {
  const secret = env.SESSION_SECRET || "yardcurb-local-dev-secret-change-in-prod";
  const payload = btoa(JSON.stringify(sessionObj));
  const sig = await hmacSign(secret, payload);
  return `${payload}.${sig}`;
}

async function decodeSession(env, token) {
  if (!token || !token.includes(".")) return null;
  const [payload, sig] = token.split(".");
  const secret = env.SESSION_SECRET || "yardcurb-local-dev-secret-change-in-prod";
  const expected = await hmacSign(secret, payload);
  if (sig !== expected) return null;
  try {
    return JSON.parse(atob(payload));
  } catch {
    return null;
  }
}

function buildSessionCookie(token, request) {
  const isHttps = new URL(request.url).protocol === "https:";
  const attrs = [
    `yc_session=${encodeURIComponent(token)}`,
    "Path=/",
    "HttpOnly",
    "SameSite=Lax",
    "Max-Age=2592000",
  ];
  if (isHttps) attrs.push("Secure");
  return attrs.join("; ");
}

function clearSessionCookie() {
  return "yc_session=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0";
}

function buildStructureLockPrompt({ area, style, elements, customNotes, paintPaletteId }) {
  const areaText = AREA_PROMPTS[area] || AREA_PROMPTS["front-yard"];
  const styleText = STYLE_PROMPTS[style] || STYLE_PROMPTS["modern-native"];
  const elemList = (Array.isArray(elements) ? elements : [])
    .map((e) => ELEMENT_PROMPTS[e])
    .filter(Boolean);
  const palette = paintPaletteId ? PAINT_PALETTES[paintPaletteId] : null;

  const parts = [
    "Strictly preserve the exact house architecture, roofline, window positions, doors, fence boundaries, driveway geometry, neighboring structures, and camera angle.",
    `Modify only the ${areaText}.`,
    `Redesign into a ${styleText}.`,
  ];
  if (palette) {
    parts.push(
      `Paint the exterior body siding in ${palette.brand} ${palette.body.code} ${palette.body.name} (${palette.body.hex}), window trim and fascia in ${palette.trim.code} ${palette.trim.name} (${palette.trim.hex}), and front door accent in ${palette.door.name} (${palette.door.hex}).`
    );
  }
  if (elemList.length > 0) {
    parts.push(`Include ${elemList.join(", ")}.`);
  }
  if (customNotes && customNotes.trim()) {
    parts.push(`Additional homeowner preference: ${customNotes.trim().slice(0, 240)}.`);
  }
  parts.push(
    "Photorealistic architectural real estate photography, natural daytime sunlight, realistic shadows and proportions, zero structural distortion."
  );
  return parts.join(" ");
}

function inferHardinessZone(locationInput) {
  const raw = String(locationInput || "").trim();
  const zipMatch = raw.match(/\b(\d{5})\b/);
  if (zipMatch) {
    const prefix = parseInt(zipMatch[1].slice(0, 1), 10);
    const map = {
      0: "USDA Zone 6a (Northeast)",
      1: "USDA Zone 6b (Mid Atlantic)",
      2: "USDA Zone 7b (Southeast)",
      3: "USDA Zone 8b (Deep South)",
      4: "USDA Zone 6a (Midwest)",
      5: "USDA Zone 5a (Upper Midwest)",
      6: "USDA Zone 6a (Central Plains)",
      7: "USDA Zone 8a (South Central)",
      8: "USDA Zone 7a (Mountain West)",
      9: "USDA Zone 9b (West Coast)",
    };
    return map[prefix] || "USDA Zone 7a";
  }
  const lower = raw.toLowerCase();
  if (/tokyo|osaka|kyoto|日本|東京/.test(lower)) return "Japan Zone 9a (Temperate Humid)";
  if (/berlin|munich|hamburg|deutschland|germany/.test(lower)) return "EU Zone 7b (Central Europe)";
  if (/paris|lyon|france/.test(lower)) return "EU Zone 8a (Western Europe)";
  if (/london|uk|manchester/.test(lower)) return "UK Zone 8b (Maritime)";
  if (/sydney|melbourne|australia/.test(lower)) return "AU Zone 10a (Temperate)";
  if (/phoenix|tucson|las vegas|austin|dallas|texas|arizona/.test(lower)) return "USDA Zone 9a (Arid Warm)";
  if (/seattle|portland|oregon|washington/.test(lower)) return "USDA Zone 8b (Pacific Northwest)";
  if (/chicago|minneapolis|boston|denver|michigan/.test(lower)) return "USDA Zone 5b (Cold Winter)";
  return raw ? `Local climate (${raw.slice(0, 32)})` : "USDA Zone 7a (Temperate)";
}

function buildFallbackPlan({ area, style, elements, locationInput }) {
  const zone = inferHardinessZone(locationInput);
  const isArid = style === "xeriscape" || /9a|9b|arid/i.test(zone);
  const isExterior = area === "exterior";

  const plants = isArid
    ? [
        { name: "Russian Sage (Perovskia atriplicifolia)", role: "Mid border color", water: "Very low", unitCost: "$18 each (qty 6)" },
        { name: "Blue Fescue (Festuca glauca)", role: "Front edge accent", water: "Low", unitCost: "$12 each (qty 10)" },
        { name: "English Lavender (Lavandula angustifolia)", role: "Walkway fragrance", water: "Low", unitCost: "$15 each (qty 8)" },
        { name: "Dwarf Olive or Desert Spoon", role: "Focal specimen", water: "Very low", unitCost: "$65 each (qty 2)" },
      ]
    : [
        { name: "Karl Foerster Feather Reed Grass", role: "Vertical structure", water: "Low", unitCost: "$20 each (qty 6)" },
        { name: "Little Lime Hydrangea", role: "Foundation blooms", water: "Moderate", unitCost: "$34 each (qty 4)" },
        { name: "Green Velvet Boxwood", role: "Year round evergreen border", water: "Low", unitCost: "$24 each (qty 8)" },
        { name: "May Night Salvia", role: "Pollinator color accent", water: "Low", unitCost: "$14 each (qty 8)" },
      ];

  const materials = isExterior
    ? [
        { item: "Exterior acrylic satin paint (2 coats, body + trim)", diyEstimate: "$420 to $680", proEstimate: "$3,400 to $5,800" },
        { item: "Natural cedar porch post wraps and carriage sconces", diyEstimate: "$380 to $620", proEstimate: "$1,100 to $1,850" },
        { item: "Foundation mulch, steel edging, and starter shrubs", diyEstimate: "$450 to $750", proEstimate: "$1,350 to $2,200" },
      ]
    : [
        { item: "Natural flagstone pavers and polymeric sand base", diyEstimate: "$780 to $1,350", proEstimate: "$2,800 to $4,900" },
        { item: "Curved stone bed edging and 4 cubic yards hardwood mulch", diyEstimate: "$340 to $560", proEstimate: "$1,150 to $1,900" },
        { item: "Low voltage brass LED pathway light kit (8 fixtures)", diyEstimate: "$240 to $390", proEstimate: "$850 to $1,400" },
      ];

  if (Array.isArray(elements) && elements.includes("fire-pit")) {
    materials.push({
      item: "Circular stone fire pit kit and gravel base",
      diyEstimate: "$650 to $1,100",
      proEstimate: "$2,200 to $3,800",
    });
  }
  if (Array.isArray(elements) && elements.includes("pergola")) {
    materials.push({
      item: "10x12 cedar pergola kit with concrete footings",
      diyEstimate: "$1,600 to $2,400",
      proEstimate: "$4,200 to $6,800",
    });
  }

  return {
    hardinessZone: zone,
    summary: `Tailored for ${zone}. Prioritizes hardy perennial structure and clean border lines that keep the existing house geometry untouched.`,
    plants,
    materials,
    totalDiyRange: isExterior ? "$1,250 to $2,050" : "$1,360 to $2,850",
    totalProRange: isExterior ? "$5,850 to $9,850" : "$4,800 to $9,600",
    maintenanceHoursPerMonth: isArid ? "1.5 hours" : "2.5 hours",
  };
}

async function generatePlanWithGemini(env, { afterImageUrl, area, style, elements, locationInput }) {
  const zone = inferHardinessZone(locationInput);
  if (!env.GEMINI_API_KEY) {
    return buildFallbackPlan({ area, style, elements, locationInput });
  }

  const model = env.GEMINI_MODEL || "gemini-3.5-flash-lite";
  const endpoint = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(env.GEMINI_API_KEY)}`;

  const prompt = [
    "You are a licensed landscape estimator and horticulturist.",
    `Analyze this redesigned ${area} concept in ${style} style for climate ${zone}.`,
    `Requested elements: ${(elements || []).join(", ") || "standard border landscaping"}.`,
    "Return ONLY valid JSON (no markdown fences) with this exact shape:",
    '{"hardinessZone":"string","summary":"2 concise sentences","plants":[{"name":"string","role":"string","water":"Low|Moderate|Very low","unitCost":"string"}],"materials":[{"item":"string","diyEstimate":"string","proEstimate":"string"}],"totalDiyRange":"string","totalProRange":"string","maintenanceHoursPerMonth":"string"}',
    "Provide 4 realistic climate-matched plants and 3 to 4 realistic material line items.",
  ].join("\n");

  try {
    const resp = await fetch(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        contents: [{ parts: [{ text: prompt }] }],
        generationConfig: {
          temperature: 0.3,
          responseMimeType: "application/json",
        },
      }),
    });
    if (!resp.ok) throw new Error("Gemini API non-200");
    const data = await resp.json();
    const rawText = data?.candidates?.[0]?.content?.parts?.[0]?.text || "";
    const parsed = JSON.parse(rawText);
    if (parsed && Array.isArray(parsed.plants) && Array.isArray(parsed.materials)) {
      return parsed;
    }
  } catch {
    // Fall back to deterministic climate plan
  }
  return buildFallbackPlan({ area, style, elements, locationInput });
}

function getCreemBaseUrl(env) {
  const key = String(env.CREEM_API_KEY || "");
  if (env.CREEM_ENVIRONMENT === "test_mode" || key.startsWith("creem_test_")) {
    return "https://test-api.creem.io/v1";
  }
  return "https://api.creem.io/v1";
}

/**
 * Creem Content Moderation API (mandatory for Gen-AI platforms on Creem MoR).
 * Screens every generation & image-to-image reroll prompt before calling fal.ai.
 * Returns { allowed: boolean, moderationId: string | null, decision: string }.
 */
async function screenPromptWithCreem(env, { prompt, externalId }) {
  if (!env.CREEM_API_KEY) {
    return { allowed: true, moderationId: null, decision: "skipped_no_key" };
  }
  const baseUrl = getCreemBaseUrl(env);
  const resp = await fetch(`${baseUrl}/moderation/prompt`, {
    method: "POST",
    headers: {
      "x-api-key": env.CREEM_API_KEY,
      "Content-Type": "application/json",
    },
    signal: AbortSignal.timeout(10_000),
    body: JSON.stringify({
      prompt,
      external_id: externalId || undefined,
    }),
  });
  if (!resp.ok) {
    const errText = await resp.text().catch(() => "");
    throw new Error(`Creem moderation error ${resp.status}: ${errText.slice(0, 140)}`);
  }
  const data = await resp.json();
  const decision = String(data?.decision || "").toLowerCase();
  return {
    allowed: decision === "allow",
    moderationId: data?.id || null,
    decision,
  };
}

/**
 * Debits 1 AI generation credit from the user's Creem Customer Credits wallet,
 * linking the required moderation_id for Creem Gen-AI audit compliance.
 */
async function debitCreemCreditAccount(env, { creditAccountId, moderationId, amount = "1" }) {
  if (!env.CREEM_API_KEY || !creditAccountId || !moderationId) {
    return { debited: false };
  }
  const baseUrl = getCreemBaseUrl(env);
  const resp = await fetch(`${baseUrl}/customer-credits/accounts/${encodeURIComponent(creditAccountId)}/debit`, {
    method: "POST",
    headers: {
      "x-api-key": env.CREEM_API_KEY,
      "Content-Type": "application/json",
    },
    signal: AbortSignal.timeout(10_000),
    body: JSON.stringify({
      amount: String(amount),
      moderation_id: moderationId,
    }),
  });
  if (!resp.ok) {
    const errText = await resp.text().catch(() => "");
    throw new Error(`Creem credit debit error ${resp.status}: ${errText.slice(0, 140)}`);
  }
  return { debited: true, data: await resp.json().catch(() => ({})) };
}

async function generateImageWithFal(env, { imageDataUrl, prompt }) {
  const model = env.FAL_MODEL || "fal-ai/flux-pro/kontext";
  const resp = await fetch(`https://fal.run/${model}`, {
    method: "POST",
    headers: {
      Authorization: `Key ${env.FAL_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      prompt,
      image_url: imageDataUrl,
      guidance_scale: 3.5,
      num_images: 1,
      output_format: "jpeg",
      safety_tolerance: "2",
    }),
  });

  if (!resp.ok) {
    const errText = await resp.text().catch(() => "");
    throw new Error(`fal.ai error ${resp.status}: ${errText.slice(0, 200)}`);
  }

  const data = await resp.json();
  const url = data?.images?.[0]?.url;
  if (!url) throw new Error("fal.ai returned no image URL");
  return url;
}

async function verifyTurnstile(env, token, ip, expectedAction) {
  if (!env.TURNSTILE_SECRET_KEY) return true;
  const expectedHostnames = new Set(
    String(env.TURNSTILE_HOSTNAMES || "")
      .split(",")
      .map((h) => h.trim().toLowerCase())
      .filter(Boolean)
  );
  if (
    typeof token !== "string" ||
    token.length === 0 ||
    token.length > 2048 ||
    expectedHostnames.size === 0
  ) {
    return false;
  }

  let result;
  try {
    const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      signal: AbortSignal.timeout(10_000),
      body: new URLSearchParams({
        secret: env.TURNSTILE_SECRET_KEY,
        response: token,
        remoteip: ip || "",
      }),
    });
    if (!r.ok) return false;
    result = await r.json();
  } catch {
    return false;
  }

  return Boolean(
    result &&
      result.success === true &&
      result.action === expectedAction &&
      expectedHostnames.has(String(result.hostname || "").toLowerCase())
  );
}

async function getOrCreateUser(env, email, ipHash = "") {
  const freeCredits = parseInt(env.FREE_CREDITS || "2", 10);
  if (!env.DB) {
    return { id: `demo_${email}`, email, credits: freeCredits, mode: "demo", isNew: false };
  }
  const existing = await env.DB.prepare("SELECT id, email, credits FROM users WHERE email = ?")
    .bind(email)
    .first();
  if (existing) return { ...existing, isNew: false };

  // Cap new free-credit accounts per IP (max 2 new accounts per 24h)
  if (ipHash) {
    const signupCap = await checkRateLimit(env, `signup_ip:${ipHash}`, 2, 86400);
    if (!signupCap.allowed) {
      throw Object.assign(new Error("Too many new accounts from this network today. Sign in with your existing email."), { status: 429 });
    }
  }

  const id = crypto.randomUUID();
  await env.DB.prepare("INSERT INTO users (id, email, credits) VALUES (?, ?, ?)")
    .bind(id, email, freeCredits)
    .run();
  return { id, email, credits: freeCredits, isNew: true };
}

export default {
  async fetch(request, rawEnv) {
    const env = {
      ...rawEnv,
      DB: rawEnv.DB || rawEnv.yardcurb_db,
      MEDIA: rawEnv.MEDIA || rawEnv.yardcurb_media,
    };
    const url = new URL(request.url);
    // Consolidate www.yardcurb.app -> https://yardcurb.app with a permanent 301 redirect
    if (url.hostname === "www.yardcurb.app") {
      url.hostname = "yardcurb.app";
      return Response.redirect(url.toString(), 301);
    }
    const { pathname } = url;

    // 1. Public runtime config
    if (pathname === "/api/config" && request.method === "GET") {
      return json({
        siteName: env.SITE_NAME || "YardCurb",
        siteUrl: env.SITE_URL || url.origin,
        liveImageApi: Boolean(env.FAL_KEY),
        livePlanApi: Boolean(env.GEMINI_API_KEY),
        livePayments: Boolean(env.CREEM_API_KEY || env.CHECKOUT_URL_HOMEOWNER || env.DODO_PAYMENTS_API_KEY),
        creemModerationActive: Boolean(env.CREEM_API_KEY),
        hasDatabase: Boolean(env.DB),
        turnstileSiteKey: env.TURNSTILE_SITE_KEY || "",
        freeCredits: parseInt(env.FREE_CREDITS || "2", 10),
        packs: Object.values(PACKS),
        paintPalettes: Object.values(PAINT_PALETTES),
      });
    }

    // 2. Email sign-in (lightweight passwordless session + anti-farming guards)
    if (pathname === "/api/auth/login" && request.method === "POST") {
      try {
        if (!isAllowedOrigin(request, url)) {
          return json({ ok: false, error: "Forbidden origin." }, 403);
        }
        const body = await request.json();
        const email = normalizeEmail(body.email);
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
          return json({ ok: false, error: "Enter a valid email address." }, 400);
        }
        if (isDisposableEmail(email)) {
          return json({ ok: false, error: "Temporary disposable emails are not supported. Use a regular email address." }, 400);
        }

        const ip = request.headers.get("CF-Connecting-IP") || "unknown";
        const turnstileToken = String(body["cf-turnstile-response"] || body.turnstileToken || "");
        const humanOk = await verifyTurnstile(env, turnstileToken, ip, "login");
        if (!humanOk) {
          return json({ ok: false, error: "Human verification failed. Complete the Turnstile check and try again." }, 403);
        }

        const ipHash = await sha256Hex(ip);
        const loginBurst = await checkRateLimit(env, `login_ip:${ipHash}`, 15, 600);
        if (!loginBurst.allowed) {
          return json({ ok: false, error: "Too many sign in attempts. Wait a few minutes and try again." }, 429);
        }

        const user = await getOrCreateUser(env, email, ipHash);
        const token = await encodeSession(env, {
          uid: user.id,
          email: user.email,
          credits: user.credits,
        });
        return json(
          { ok: true, user: { id: user.id, email: user.email, credits: user.credits } },
          200,
          { "Set-Cookie": buildSessionCookie(token, request) }
        );
      } catch (err) {
        const status = err?.status || 500;
        return json({ ok: false, error: err?.message || "Could not sign in right now." }, status);
      }
    }

    // 3. Sign out
    if (pathname === "/api/auth/logout" && request.method === "POST") {
      return json({ ok: true }, 200, { "Set-Cookie": clearSessionCookie() });
    }

    // 4. Current user & recent generations
    if (pathname === "/api/me" && request.method === "GET") {
      const session = await decodeSession(env, getCookie(request, "yc_session"));
      if (!session) {
        return json({ ok: true, user: null, generations: [] });
      }
      if (env.DB) {
        const dbUser = await env.DB.prepare("SELECT id, email, credits FROM users WHERE id = ?")
          .bind(session.uid)
          .first();
        if (!dbUser) return json({ ok: true, user: null, generations: [] });
        const gens = await env.DB.prepare(
          "SELECT id, area, style, hardiness_zone, after_url, reroll_used, created_at FROM generations WHERE user_id = ? ORDER BY created_at DESC LIMIT 12"
        )
          .bind(dbUser.id)
          .all();
        return json({ ok: true, user: dbUser, generations: gens.results || [] });
      }
      return json({
        ok: true,
        user: { id: session.uid, email: session.email, credits: session.credits },
        generations: [],
      });
    }

    // 5. Generate yard / exterior redesign + climate plant & budget plan (5-layer anti-abuse protected)
    if (pathname === "/api/generate" && request.method === "POST") {
      let deductedUserId = null;
      try {
        if (!isAllowedOrigin(request, url)) {
          return json({ ok: false, error: "Forbidden origin." }, 403);
        }
        const body = await request.json();
        const imageDataUrl = String(body.imageDataUrl || "");
        const area = String(body.area || "front-yard");
        const style = String(body.style || "modern-native");
        const elements = Array.isArray(body.elements) ? body.elements.slice(0, 6) : [];
        const locationInput = String(body.location || "").trim();
        const customNotes = String(body.notes || "").trim();
        const paintPaletteId = String(body.paintPaletteId || "").trim();
        const turnstileToken = String(body["cf-turnstile-response"] || body.turnstileToken || "");

        if (!imageDataUrl.startsWith("data:image/") && !imageDataUrl.startsWith("/images/")) {
          return json({ ok: false, error: "Upload a JPG or PNG photo first." }, 400);
        }
        if (imageDataUrl.length > 14_000_000) {
          return json({ ok: false, error: "Photo is too large. Keep uploads under 10 MB." }, 400);
        }

        const ip = request.headers.get("CF-Connecting-IP") || "unknown";
        const ipHash = await sha256Hex(ip);
        const humanOk = await verifyTurnstile(env, turnstileToken, ip, "generate");
        if (!humanOk) {
          return json({ ok: false, error: "Human verification failed. Complete the Turnstile check and try again." }, 403);
        }

        // Per-IP burst protection (max 6 renders per 10 min)
        const burstCheck = await checkRateLimit(env, `gen_burst:${ipHash}`, 6, 600);
        if (!burstCheck.allowed) {
          return json({ ok: false, error: "Slow down a moment. Too many renders in 10 minutes." }, 429);
        }

        let session = await decodeSession(env, getCookie(request, "yc_session"));
        let currentCredits = session ? Number(session.credits) : parseInt(env.FREE_CREDITS || "2", 10);

        if (env.DB) {
          if (!session) {
            return json({ ok: false, code: "AUTH_REQUIRED", error: "Sign in with your email to claim 2 free renders." }, 401);
          }

          // Check whether user has any paid order; free-only IPs are capped at 4 renders/day
          const hasPaid = await env.DB.prepare("SELECT id FROM orders WHERE user_id = ? LIMIT 1")
            .bind(session.uid)
            .first();
          const dailyIpLimit = hasPaid ? 40 : 4;
          const ipDailyCheck = await checkRateLimit(env, `gen_day:${ipHash}`, dailyIpLimit, 86400);
          if (!ipDailyCheck.allowed) {
            return json(
              { ok: false, error: hasPaid ? "Daily safety limit reached for this network." : "Daily free render limit reached for this network. Buy a one time pack to continue." },
              429
            );
          }

          // Global daily FAL/Gemini cost circuit breaker
          const today = new Date().toISOString().slice(0, 10);
          const globalCap = parseInt(env.DAILY_GLOBAL_RENDER_CAP || "150", 10);
          const globalCheck = await checkRateLimit(env, `global_renders:${today}`, globalCap, 86400);
          if (!globalCheck.allowed) {
            return json({ ok: false, error: "Daily rendering capacity reached. Please try again tomorrow." }, 503);
          }

          // Atomic credit deduction BEFORE calling paid FAL/Gemini APIs (blocks concurrent double-spend)
          const deduct = await env.DB.prepare(
            "UPDATE users SET credits = credits - 1, updated_at = datetime('now') WHERE id = ? AND credits >= 1"
          )
            .bind(session.uid)
            .run();
          if (!deduct?.meta?.changes) {
            return json({ ok: false, code: "NO_CREDITS", error: "You have 0 credits left. Pick a one time pack to continue." }, 402);
          }
          deductedUserId = session.uid;
          const updatedUser = await env.DB.prepare("SELECT credits FROM users WHERE id = ?")
            .bind(session.uid)
            .first();
          currentCredits = Number(updatedUser?.credits ?? 0) + 1;
        } else if (currentCredits < 1) {
          return json({ ok: false, code: "NO_CREDITS", error: "You used both free preview credits. Choose a one time pack below." }, 402);
        }

        const prompt = buildStructureLockPrompt({ area, style, elements, customNotes, paintPaletteId });
        const paintSpec = paintPaletteId && PAINT_PALETTES[paintPaletteId] ? PAINT_PALETTES[paintPaletteId] : null;
        const generationId = crypto.randomUUID();

        // Mandatory Creem Content Moderation screening before any image generation
        const moderation = await screenPromptWithCreem(env, { prompt, externalId: generationId });
        if (!moderation.allowed) {
          if (deductedUserId && env.DB) {
            await env.DB.prepare("UPDATE users SET credits = credits + 1, updated_at = datetime('now') WHERE id = ?")
              .bind(deductedUserId)
              .run();
            deductedUserId = null;
          }
          return json({ ok: false, error: "Request did not pass content safety moderation. Your credit was not deducted." }, 400);
        }

        // If user has a Creem Customer Credits generation wallet, debit 1 credit with moderation_id
        if (env.DB && session && moderation.moderationId) {
          const uWallet = await env.DB.prepare("SELECT creem_credit_account_id FROM users WHERE id = ?")
            .bind(session.uid)
            .first()
            .catch(() => null);
          if (uWallet?.creem_credit_account_id) {
            await debitCreemCreditAccount(env, {
              creditAccountId: uWallet.creem_credit_account_id,
              moderationId: moderation.moderationId,
              amount: "1",
            });
          }
        }

        let afterUrl = DEMO_AFTER_BY_AREA[area] || "/images/front-after.jpg";
        let mode = "demo";

        if (env.FAL_KEY && imageDataUrl.startsWith("data:image/")) {
          const falOutputUrl = await generateImageWithFal(env, { imageDataUrl, prompt });
          afterUrl = falOutputUrl;
          mode = "live";

          if (env.MEDIA) {
            try {
              const imgResp = await fetch(falOutputUrl);
              if (imgResp.ok) {
                const afterKey = `renders/${generationId}.jpg`;
                await env.MEDIA.put(afterKey, await imgResp.arrayBuffer(), {
                  httpMetadata: { contentType: "image/jpeg" },
                });
                afterUrl = `/api/media/${afterKey}`;
              }
            } catch {
              // Keep direct fal.ai URL if R2 copy fails
            }
          }
        }

        const plan = await generatePlanWithGemini(env, {
          afterImageUrl: afterUrl,
          area,
          style,
          elements,
          locationInput,
        });

        const newCredits = Math.max(0, currentCredits - 1);
        const extraHeaders = {};

        if (env.DB && session) {
          await env.DB.prepare(
            "INSERT INTO generations (id, user_id, area, style, elements_json, location_input, hardiness_zone, prompt_used, after_url, plan_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
          )
            .bind(
              generationId,
              session.uid,
              area,
              style,
              JSON.stringify(elements),
              locationInput,
              plan.hardinessZone,
              prompt,
              afterUrl,
              JSON.stringify(plan)
            )
            .run();
        } else {
          const nextSession = {
            uid: session?.uid || `guest_${crypto.randomUUID().slice(0, 8)}`,
            email: session?.email || "",
            credits: newCredits,
          };
          const token = await encodeSession(env, nextSession);
          extraHeaders["Set-Cookie"] = buildSessionCookie(token, request);
        }

        return json(
          {
            ok: true,
            mode,
            generationId,
            afterUrl,
            prompt,
            plan,
            paintSpec,
            creditsRemaining: newCredits,
            rerollAvailable: true,
          },
          200,
          extraHeaders
        );
      } catch (err) {
        // Refund the atomically deducted credit if upstream FAL/Gemini failed
        if (deductedUserId && env.DB) {
          try {
            await env.DB.prepare("UPDATE users SET credits = credits + 1, updated_at = datetime('now') WHERE id = ?")
              .bind(deductedUserId)
              .run();
          } catch {}
        }
        return json(
          { ok: false, error: `Render failed. Your credit was not deducted. (${err.message || "Upstream error"})` },
          502
        );
      }
    }

    // 6. Free reroll if structure glitched (auth + ownership + atomic lock + rate limit)
    if (pathname === "/api/reroll" && request.method === "POST") {
      try {
        if (!isAllowedOrigin(request, url)) {
          return json({ ok: false, error: "Forbidden origin." }, 403);
        }
        const body = await request.json();
        const generationId = String(body.generationId || "");
        const imageDataUrl = String(body.imageDataUrl || "");
        const area = String(body.area || "front-yard");
        const style = String(body.style || "modern-native");
        const elements = Array.isArray(body.elements) ? body.elements.slice(0, 6) : [];
        const customNotes = String(body.notes || "").trim();

        if (!generationId) {
          return json({ ok: false, error: "Missing generation reference." }, 400);
        }

        const ipHash = await sha256Hex(request.headers.get("CF-Connecting-IP") || "unknown");
        const burstCheck = await checkRateLimit(env, `reroll_burst:${ipHash}`, 4, 600);
        if (!burstCheck.allowed) {
          return json({ ok: false, error: "Too many reroll requests. Wait a few minutes." }, 429);
        }

        if (env.DB) {
          const session = await decodeSession(env, getCookie(request, "yc_session"));
          if (!session) {
            return json({ ok: false, error: "Sign in required to reroll your render." }, 401);
          }
          // Atomic single-use lock scoped to owner user_id
          const lock = await env.DB.prepare(
            "UPDATE generations SET reroll_used = 1 WHERE id = ? AND user_id = ? AND reroll_used = 0"
          )
            .bind(generationId, session.uid)
            .run();
          if (!lock?.meta?.changes) {
            return json({ ok: false, error: "Free reroll is unavailable or already used for this render." }, 409);
          }
        }

        const prompt =
          buildStructureLockPrompt({ area, style, elements, customNotes }) +
          " Extra emphasis on keeping roof edges, windows, and fence geometry 100% locked.";

        // Mandatory Creem Content Moderation screening on reroll (image-to-image) endpoint as well
        const moderation = await screenPromptWithCreem(env, { prompt, externalId: `${generationId}_reroll` });
        if (!moderation.allowed) {
          return json({ ok: false, error: "Reroll did not pass content safety moderation." }, 400);
        }

        let afterUrl = DEMO_AFTER_BY_AREA[area] || "/images/front-after.jpg";
        if (env.FAL_KEY && imageDataUrl.startsWith("data:image/")) {
          afterUrl = await generateImageWithFal(env, { imageDataUrl, prompt });
        }

        return json({
          ok: true,
          generationId,
          afterUrl,
          rerollAvailable: false,
          message: "Free reroll complete. No credit was charged.",
        });
      } catch (err) {
        return json({ ok: false, error: `Reroll failed: ${err.message || "Try again."}` }, 502);
      }
    }

    // 7. One-time credit pack checkout (Creem / Lemon Squeezy)
    if (pathname === "/api/checkout" && request.method === "POST") {
      try {
        const body = await request.json();
        const pack = PACKS[body.packId];
        if (!pack) {
          return json({ ok: false, error: "Select a valid credit pack." }, 400);
        }

        const session = await decodeSession(env, getCookie(request, "yc_session"));
        const email = session?.email || String(body.email || "").trim().toLowerCase();

        // Option A (Primary): Creem API checkout creation (supports test_mode & live_mode)
        if (env.CREEM_API_KEY && env[`CREEM_PRODUCT_${pack.id.toUpperCase()}`]) {
          const baseUrl = getCreemBaseUrl(env);
          const resp = await fetch(`${baseUrl}/checkouts`, {
            method: "POST",
            headers: {
              "x-api-key": env.CREEM_API_KEY,
              "Content-Type": "application/json",
            },
            body: JSON.stringify({
              product_id: env[`CREEM_PRODUCT_${pack.id.toUpperCase()}`],
              request_id: `${session?.uid || "guest"}_${pack.id}_${Date.now()}`,
              success_url: `${env.SITE_URL || url.origin}/?payment=success&pack=${pack.id}`,
              customer: email ? { email } : undefined,
              metadata: { user_id: session?.uid || "", email, pack_id: pack.id },
            }),
          });
          if (resp.ok) {
            const data = await resp.json();
            if (data.checkout_url) {
              return json({ ok: true, checkoutUrl: data.checkout_url });
            }
          }
          const errText = await resp.text().catch(() => "");
          return json({ ok: false, error: `Creem checkout error (${resp.status}): ${errText.slice(0, 140)}` }, 502);
        }

        // Option B: Pre-configured direct checkout URLs in env
        const directUrlMap = {
          homeowner: env.CHECKOUT_URL_HOMEOWNER,
          makeover: env.CHECKOUT_URL_MAKEOVER,
          pro: env.CHECKOUT_URL_PRO,
        };
        if (directUrlMap[pack.id]) {
          const checkoutUrl = new URL(directUrlMap[pack.id]);
          if (email) checkoutUrl.searchParams.set("checkout[email]", email);
          if (session?.uid) checkoutUrl.searchParams.set("checkout[custom][user_id]", session.uid);
          checkoutUrl.searchParams.set("checkout[custom][pack_id]", pack.id);
          return json({ ok: true, checkoutUrl: checkoutUrl.toString() });
        }

        return json({
          ok: false,
          code: "CHECKOUT_NOT_CONFIGURED",
          error: "Payment checkout is ready to connect. Set CREEM_API_KEY + CREEM_PRODUCT_* in Cloudflare secrets.",
        }, 503);
      } catch {
        return json({ ok: false, error: "Could not start checkout." }, 500);
      }
    }

    // 8. Payment webhook (Dodo Standard Webhooks + Creem / Lemon Squeezy -> D1 credit top-up)
    if (pathname === "/api/webhook/payment" && request.method === "POST") {
      try {
        const rawBody = await request.text();
        const isDodo = Boolean(request.headers.get("webhook-signature"));

        if (isDodo) {
          const dodoSecret = env.DODO_PAYMENTS_WEBHOOK_KEY || env.PAYMENT_WEBHOOK_SECRET || "";
          if (!dodoSecret) return json({ ok: false, error: "Dodo webhook key not configured." }, 503);
          const valid = await verifyStandardWebhook(dodoSecret, rawBody, request.headers);
          if (!valid) return json({ ok: false, error: "Invalid Dodo webhook signature." }, 401);

          const event = JSON.parse(rawBody);
          if (event?.type && event.type !== "payment.succeeded") {
            return json({ ok: true, ignored: event.type });
          }
          const data = event?.data || {};
          const meta = data.metadata || {};
          const email = String(meta.email || data.customer?.email || "").trim().toLowerCase();
          const packId = meta.pack_id || "homeowner";
          const pack = PACKS[packId] || PACKS.homeowner;
          const providerOrderId = String(
            request.headers.get("webhook-id") || data.payment_id || crypto.randomUUID()
          );

          if (env.DB && email) {
            const user = await getOrCreateUser(env, email);
            const already = await env.DB.prepare(
              "SELECT id FROM orders WHERE provider_order_id = ?"
            )
              .bind(providerOrderId)
              .first();
            if (!already) {
              await env.DB.prepare(
                "INSERT INTO orders (id, provider, provider_order_id, user_id, pack_id, credits_added, amount_cents) VALUES (?, ?, ?, ?, ?, ?, ?)"
              )
                .bind(crypto.randomUUID(), "dodo", providerOrderId, user.id, pack.id, pack.credits, pack.amountCents)
                .run();
              await env.DB.prepare(
                "UPDATE users SET credits = credits + ?, updated_at = datetime('now') WHERE id = ?"
              )
                .bind(pack.credits, user.id)
                .run();
            }
          }
          return json({ ok: true, provider: "dodo" });
        }

        const webhookSecret = env.PAYMENT_WEBHOOK_SECRET || "";
        if (!webhookSecret) {
          return json({ ok: false, error: "Webhook secret not configured." }, 503);
        }

        const sigHeader =
          request.headers.get("creem-signature") ||
          request.headers.get("x-signature") ||
          "";
        const expected = await hmacSign(webhookSecret, rawBody);
        if (!sigHeader || sigHeader !== expected) {
          return json({ ok: false, error: "Invalid webhook signature." }, 401);
        }

        const event = JSON.parse(rawBody);
        const meta = event?.object?.metadata || event?.meta?.custom_data || {};
        const email = (
          meta.email ||
          event?.object?.customer?.email ||
          event?.data?.attributes?.user_email ||
          ""
        )
          .trim()
          .toLowerCase();
        const packId = meta.pack_id || "homeowner";
        const pack = PACKS[packId] || PACKS.homeowner;
        const providerOrderId = String(
          event?.object?.id || event?.data?.id || crypto.randomUUID()
        );

        if (env.DB && email) {
          const user = await getOrCreateUser(env, email);
          const already = await env.DB.prepare(
            "SELECT id FROM orders WHERE provider_order_id = ?"
          )
            .bind(providerOrderId)
            .first();
          if (!already) {
            await env.DB.prepare(
              "INSERT INTO orders (id, provider, provider_order_id, user_id, pack_id, credits_added, amount_cents) VALUES (?, ?, ?, ?, ?, ?, ?)"
            )
              .bind(
                crypto.randomUUID(),
                request.headers.get("creem-signature") ? "creem" : "lemonsqueezy",
                providerOrderId,
                user.id,
                pack.id,
                pack.credits,
                pack.amountCents
              )
              .run();
            await env.DB.prepare(
              "UPDATE users SET credits = credits + ?, updated_at = datetime('now') WHERE id = ?"
            )
              .bind(pack.credits, user.id)
              .run();
          }
        }
        return json({ ok: true });
      } catch {
        return json({ ok: false, error: "Webhook processing error." }, 400);
      }
    }

    // 9. R2 media serving
    if (pathname.startsWith("/api/media/") && request.method === "GET") {
      if (!env.MEDIA) return new Response("Not found", { status: 404 });
      const key = pathname.slice("/api/media/".length);
      const obj = await env.MEDIA.get(key);
      if (!obj) return new Response("Not found", { status: 404 });
      const headers = new Headers();
      obj.writeHttpMetadata(headers);
      headers.set("Cache-Control", "public, max-age=31536000, immutable");
      return new Response(obj.body, { headers });
    }

    // 10. Multi-option Share & Vote Board API
    if (pathname === "/api/share" && request.method === "POST") {
      try {
        const body = await request.json();
        const title = String(body.title || "Outdoor redesign comparison").trim().slice(0, 120);
        const location = String(body.location || "").trim().slice(0, 80);
        const rawOptions = Array.isArray(body.options) ? body.options.slice(0, 4) : [];
        if (rawOptions.length < 2) {
          return json({ ok: false, error: "Save at least 2 options before creating a vote link." }, 400);
        }

        const options = rawOptions.map((o, idx) => ({
          key: String.fromCharCode(65 + idx),
          label: String(o.label || `Option ${String.fromCharCode(65 + idx)}`).slice(0, 80),
          area: String(o.area || "front-yard"),
          style: String(o.style || "modern-native"),
          afterUrl: String(o.afterUrl || "/images/front-after.jpg"),
          diyRange: String(o.diyRange || ""),
          proRange: String(o.proRange || ""),
          hardinessZone: String(o.hardinessZone || ""),
          paintLabel: String(o.paintLabel || ""),
          paintBody: o.paintBody || null,
          paintTrim: o.paintTrim || null,
        }));

        const votes = {};
        options.forEach((o) => { votes[o.key] = 0; });

        const shareId = crypto.randomUUID().replace(/-/g, "").slice(0, 10);
        if (env.DB) {
          await env.DB.prepare(
            "INSERT INTO share_boards (id, title, location_input, options_json, votes_json) VALUES (?, ?, ?, ?, ?)"
          )
            .bind(shareId, title, location, JSON.stringify(options), JSON.stringify(votes))
            .run();
        } else {
          LOCAL_SHARE_STORE.set(shareId, { id: shareId, title, location, options, votes });
        }

        const shareUrl = `${url.origin}/share/${shareId}`;
        return json({ ok: true, shareId, shareUrl, options, votes });
      } catch {
        return json({ ok: false, error: "Could not create share board." }, 500);
      }
    }

    const voteMatch = pathname.match(/^\/api\/share\/([a-zA-Z0-9_-]{4,32})\/vote$/);
    if (voteMatch && request.method === "POST") {
      const shareId = voteMatch[1];
      try {
        const body = await request.json();
        const choice = String(body.choice || "").toUpperCase();
        let board = null;
        if (env.DB) {
          const row = await env.DB.prepare("SELECT * FROM share_boards WHERE id = ?").bind(shareId).first();
          if (row) {
            board = {
              id: row.id,
              title: row.title,
              location: row.location_input || "",
              options: JSON.parse(row.options_json || "[]"),
              votes: JSON.parse(row.votes_json || "{}"),
            };
          }
        } else {
          board = LOCAL_SHARE_STORE.get(shareId) || null;
        }
        if (!board) return json({ ok: false, error: "Vote board not found." }, 404);
        if (!(choice in board.votes)) return json({ ok: false, error: "Invalid option." }, 400);

        board.votes[choice] = Number(board.votes[choice] || 0) + 1;
        if (env.DB) {
          await env.DB.prepare("UPDATE share_boards SET votes_json = ? WHERE id = ?")
            .bind(JSON.stringify(board.votes), shareId)
            .run();
        } else {
          LOCAL_SHARE_STORE.set(shareId, board);
        }
        return json({ ok: true, votes: board.votes });
      } catch {
        return json({ ok: false, error: "Could not record vote." }, 500);
      }
    }

    const sharePageMatch = pathname.match(/^\/share\/([a-zA-Z0-9_-]{4,32})$/);
    if (sharePageMatch && request.method === "GET") {
      const shareId = sharePageMatch[1];
      let board = null;
      if (env.DB) {
        const row = await env.DB.prepare("SELECT * FROM share_boards WHERE id = ?").bind(shareId).first();
        if (row) {
          board = {
            id: row.id,
            title: row.title,
            location: row.location_input || "",
            options: JSON.parse(row.options_json || "[]"),
            votes: JSON.parse(row.votes_json || "{}"),
          };
        }
      } else {
        board = LOCAL_SHARE_STORE.get(shareId) || null;
      }
      if (!board) {
        return new Response("Share board not found or expired.", { status: 404 });
      }
      return new Response(renderShareBoardHtml(board), {
        status: 200,
        headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" },
      });
    }

    // 11. Static assets fallback
    return env.ASSETS.fetch(request);
  },
};

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderShareBoardHtml(board) {
  const totalVotes = Object.values(board.votes || {}).reduce((a, b) => a + Number(b || 0), 0);
  const cards = board.options
    .map((opt) => {
      const count = Number(board.votes[opt.key] || 0);
      const pct = totalVotes > 0 ? Math.round((count / totalVotes) * 100) : 0;
      const paintRow = opt.paintLabel
        ? `<div class="caption-4" style="display:flex;align-items:center;gap:8px;margin-top:4px;">
             ${opt.paintBody ? `<span style="width:14px;height:14px;border-radius:4px;border:1px solid #CECBC2;background:${escapeHtml(opt.paintBody.hex)};display:inline-block;"></span>` : ""}
             ${opt.paintTrim ? `<span style="width:14px;height:14px;border-radius:4px;border:1px solid #CECBC2;background:${escapeHtml(opt.paintTrim.hex)};display:inline-block;"></span>` : ""}
             <span>${escapeHtml(opt.paintLabel)}</span>
           </div>`
        : "";
      return `
        <article class="card" data-option="${escapeHtml(opt.key)}">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span class="caption-3 mono-data text-accent">OPTION ${escapeHtml(opt.key)}</span>
            <span class="caption-3 mono-data" data-vote-count="${escapeHtml(opt.key)}">${count} votes (${pct}%)</span>
          </div>
          <img src="${escapeHtml(opt.afterUrl)}" alt="Option ${escapeHtml(opt.key)}" style="width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:var(--r-lg);border:1px solid var(--border-default);">
          <div>
            <h2 class="heading-6">${escapeHtml(opt.label)}</h2>
            <p class="caption-2 text-secondary">${escapeHtml(opt.hardinessZone || "")}${opt.diyRange ? ` · DIY ${escapeHtml(opt.diyRange)}` : ""}</p>
            ${paintRow}
          </div>
          <button type="button" class="btn btn-primary button-md vote-btn" data-choice="${escapeHtml(opt.key)}" style="margin-top:auto;">Vote for Option ${escapeHtml(opt.key)}</button>
        </article>`;
    })
    .join("");

  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${escapeHtml(board.title)} | YardCurb Vote Board</title>
  <meta name="robots" content="noindex, nofollow">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css?v=2">
</head>
<body>
  <main class="container section">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:var(--s-200);margin-bottom:var(--s-400);">
      <div>
        <span class="caption-3 mono-data text-accent">YARDCURB COMPARE AND VOTE</span>
        <h1 class="heading-3">${escapeHtml(board.title)}</h1>
        ${board.location ? `<p class="body-6 text-secondary">Location: ${escapeHtml(board.location)} · Pick your favorite concept below. No login needed.</p>` : `<p class="body-6 text-secondary">Pick your favorite concept below. No login needed.</p>`}
      </div>
      <a href="/#studio" class="btn btn-secondary button-sm">Create your own board</a>
    </div>

    <div id="vote-status" class="inline-alert is-success body-5" style="margin-bottom:var(--s-300);" hidden></div>

    <div class="grid-${board.options.length === 2 ? "2" : "3"}">
      ${cards}
    </div>

    <div class="card" style="margin-top:var(--s-600);align-items:center;text-align:center;">
      <p class="body-5 text-secondary">Want to test paint colors or yard makeovers on your own house without a subscription?</p>
      <a href="/#studio" class="btn btn-primary button-md">Try 2 free renders on YardCurb</a>
    </div>
  </main>

  <script>
    const shareId = ${JSON.stringify(board.id)};
    const statusEl = document.getElementById("vote-status");
    const votedKey = "yc_voted_" + shareId;

    function updateCounts(votes) {
      const total = Object.values(votes).reduce((a, b) => a + Number(b || 0), 0);
      Object.entries(votes).forEach(([k, v]) => {
        const el = document.querySelector('[data-vote-count="' + k + '"]');
        if (el) {
          const pct = total > 0 ? Math.round((Number(v) / total) * 100) : 0;
          el.textContent = v + " votes (" + pct + "%)";
        }
      });
    }

    document.querySelectorAll(".vote-btn").forEach((btn) => {
      if (localStorage.getItem(votedKey)) btn.disabled = true;
      btn.addEventListener("click", async () => {
        const choice = btn.dataset.choice;
        document.querySelectorAll(".vote-btn").forEach((b) => (b.disabled = true));
        try {
          const resp = await fetch("/api/share/" + shareId + "/vote", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ choice }),
          });
          const data = await resp.json();
          if (resp.ok && data.ok) {
            localStorage.setItem(votedKey, choice);
            updateCounts(data.votes);
            statusEl.textContent = "Vote recorded for Option " + choice + ". Thanks for weighing in.";
            statusEl.hidden = false;
          }
        } catch {
          statusEl.textContent = "Could not save vote right now. Try refreshing.";
          statusEl.className = "inline-alert is-error body-5";
          statusEl.hidden = false;
        }
      });
    });
  </script>
</body>
</html>`;
}
