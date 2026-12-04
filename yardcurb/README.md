# YardCurb — Outdoor Landscape & Exterior AI Visualizer

Structure-locked AI yard, patio, and house exterior visualizer with climate-zone plant & budget plans and one-time credit packs (no subscription traps).

## Stack
- **Frontend**: Static HTML + CSS + vanilla JS (`web/`), zero build step.
- **Programmatic SEO**: `build_seo_pages.py` generates 28 localized landing pages (16 EN + 4 DE + 4 FR + 4 JA), `sitemap.xml`, `robots.txt`, and `llms.txt`.
- **Backend**: Cloudflare Workers (`worker.js`) + D1 (`schema.sql`) + R2 (renders) + Turnstile (optional).
- **AI APIs**:
  - Image edit: `fal-ai/flux-pro/kontext` (~$0.04/render, preserves house roof/windows/driveway).
  - Plant & budget plan: `gemini-2.5-flash` (~$0.002/plan).
- **Payments**: One-time packs via Creem or Lemon Squeezy (MoR handles global VAT/sales tax).

## Local Preview (works without API keys in Demo Mode)
```bash
cd yardcurb
python3 build_seo_pages.py
npx wrangler dev
```
Or serve static files directly:
```bash
python3 -m http.server 8788 -d yardcurb/web
```

## Production Deploy Checklist (after buying your domain)
1. **Update domain** in two places:
   - `yardcurb/wrangler.jsonc` -> `vars.SITE_URL`
   - `yardcurb/build_seo_pages.py` -> `BASE_URL`, then re-run `python3 build_seo_pages.py`
2. **Create D1 & R2**:
   ```bash
   cd yardcurb
   npx wrangler d1 create yardcurb-db
   npx wrangler r2 bucket create yardcurb-media
   # Paste the database_id into wrangler.jsonc and uncomment d1_databases & r2_buckets
   npx wrangler d1 execute yardcurb-db --remote --file=./schema.sql
   ```
3. **Set secrets**:
   ```bash
   npx wrangler secret put SESSION_SECRET
   npx wrangler secret put FAL_KEY
   npx wrangler secret put GEMINI_API_KEY
   npx wrangler secret put CREEM_API_KEY            # or CHECKOUT_URL_HOMEOWNER / MAKEOVER / PRO
   npx wrangler secret put PAYMENT_WEBHOOK_SECRET
   ```
4. **Deploy**:
   ```bash
   npx wrangler deploy
   ```
5. Attach your custom domain in Cloudflare Dashboard -> Workers & Pages -> `yardcurb` -> Settings -> Domains & Routes.
