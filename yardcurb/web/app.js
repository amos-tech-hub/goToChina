/* ==========================================================================
   YardCurb Client App
   - Interactive Before/After comparison sliders
   - Tagline word-by-word scroll reveal + IntersectionObserver section reveals
   - Full-height mobile menu
   - YardCurb Studio (upload, chips, URL preset support, /api/generate, /api/reroll)
   - Email auth + one-time pack checkout (/api/auth/login, /api/checkout)
   ========================================================================== */

(function () {
  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const state = {
    area: "front-yard",
    style: "modern-native",
    paintPaletteId: "",
    elements: new Set(["pathway", "lighting"]),
    imageDataUrl: "/images/front-before.jpg",
    lastAfterUrl: "/images/front-after.jpg",
    lastPlan: null,
    lastPaintSpec: null,
    lastGenerationId: null,
    savedOptions: [],
    user: null,
    credits: 2,
    liveImageApi: false,
    turnstileSiteKey: "",
    turnstile: {
      login: { widgetId: null, token: "" },
      generate: { widgetId: null, token: "" },
    },
  };

  function renderTurnstileWidget(surface) {
    const key = state.turnstileSiteKey;
    const slot = state.turnstile[surface];
    const container = document.getElementById(`turnstile-${surface}`);
    if (!key || !slot || !container || !window.turnstile) return;
    if (slot.widgetId !== null) return;
    slot.widgetId = window.turnstile.render(container, {
      sitekey: key,
      action: surface,
      theme: "light",
      retry: "auto",
      callback: (token) => { slot.token = token; },
      "expired-callback": () => { slot.token = ""; },
      "error-callback": (code) => {
        slot.token = "";
        console.warn(`Turnstile (${surface}) error:`, code);
      },
    });
  }

  function resetTurnstileWidget(surface) {
    const slot = state.turnstile[surface];
    if (!slot) return;
    slot.token = "";
    if (slot.widgetId !== null && window.turnstile) {
      try { window.turnstile.reset(slot.widgetId); } catch {}
    }
  }

  function initTurnstileWhenReady() {
    if (!state.turnstileSiteKey) return;
    const tryRender = () => {
      if (window.turnstile && typeof window.turnstile.render === "function") {
        renderTurnstileWidget("generate");
        return true;
      }
      return false;
    };
    if (!tryRender()) {
      let attempts = 0;
      const timer = setInterval(() => {
        attempts += 1;
        if (tryRender() || attempts > 40) clearInterval(timer);
      }, 250);
    }
  }

  const LOCAL_PAINT_PALETTES = {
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
  };

  function trackEvent(eventName, params = {}) {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: eventName, ...params });
    if (typeof window.gtag === "function") {
      window.gtag("event", eventName, params);
    }
  }

  // ========================================================================
  // 1. Before / After Slider Controller
  // ========================================================================
  function initSliders() {
    document.querySelectorAll("[data-ba-slider]").forEach((slider) => {
      const range = slider.querySelector("[data-ba-range]");
      const beforeWrap = slider.querySelector("[data-ba-before]");
      const handle = slider.querySelector("[data-ba-handle]");
      if (!range || !beforeWrap || !handle) return;

      const update = (val) => {
        const pct = Math.max(0, Math.min(100, Number(val)));
        beforeWrap.style.clipPath = `inset(0 ${100 - pct}% 0 0)`;
        handle.style.left = `${pct}%`;
      };

      range.addEventListener("input", () => update(range.value));
      update(range.value);
    });

    // Hero 3-case real showcase switcher
    const heroGroup = document.querySelector("[data-hero-showcase]");
    if (heroGroup) {
      const beforeImg = document.getElementById("hero-before-img");
      const afterImg = document.getElementById("hero-after-img");
      const afterTag = document.getElementById("hero-after-tag");
      const metaEl = document.getElementById("hero-showcase-meta");
      heroGroup.querySelectorAll(".chip").forEach((btn) => {
        btn.addEventListener("click", () => {
          heroGroup.querySelectorAll(".chip").forEach((c) => c.classList.remove("is-active"));
          btn.classList.add("is-active");
          if (beforeImg && btn.dataset.before) beforeImg.src = btn.dataset.before;
          if (afterImg && btn.dataset.after) afterImg.src = btn.dataset.after;
          if (afterTag && btn.dataset.tag) afterTag.textContent = btn.dataset.tag;
          if (metaEl && btn.dataset.meta) metaEl.textContent = btn.dataset.meta;
        });
      });
    }
  }

  // ========================================================================
  // 2. Scroll Reveals & Mandatory Word-by-Word Tagline Reveal (B11)
  // ========================================================================
  function initReveals() {
    const sections = document.querySelectorAll(".reveal-section");
    if (prefersReducedMotion || !("IntersectionObserver" in window)) {
      sections.forEach((s) => s.classList.add("is-visible"));
    } else {
      const obs = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              obs.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.12 }
      );
      sections.forEach((s) => obs.observe(s));
    }

    const tagline = document.querySelector("[data-tagline-reveal]");
    if (!tagline) return;
    const rawText = tagline.textContent.trim();
    const words = rawText.split(/\s+/);
    tagline.textContent = "";
    const spans = words.map((w, idx) => {
      const span = document.createElement("span");
      span.className = "reveal-word";
      span.textContent = idx === words.length - 1 ? w : `${w} `;
      if (prefersReducedMotion) span.classList.add("is-lit");
      tagline.appendChild(span);
      return span;
    });

    if (prefersReducedMotion) return;

    let ticking = false;
    const updateWords = () => {
      ticking = false;
      const rect = tagline.getBoundingClientRect();
      const vh = window.innerHeight || 800;
      const start = vh * 0.85;
      const end = vh * 0.25;
      const progress = Math.max(0, Math.min(1, (start - rect.top) / (start - end + rect.height * 0.35)));
      const litCount = Math.floor(progress * spans.length);
      spans.forEach((sp, i) => {
        sp.classList.toggle("is-lit", i <= litCount);
      });
    };

    window.addEventListener(
      "scroll",
      () => {
        if (!ticking) {
          ticking = true;
          window.requestAnimationFrame(updateWords);
        }
      },
      { passive: true }
    );
    updateWords();
  }

  // ========================================================================
  // 3. Mobile Navigation
  // ========================================================================
  function initMobileMenu() {
    const toggle = document.getElementById("menu-toggle");
    const menu = document.getElementById("mobile-menu");
    if (!toggle || !menu) return;

    const setOpen = (open) => {
      toggle.setAttribute("aria-expanded", String(open));
      menu.classList.toggle("is-open", open);
      menu.setAttribute("aria-hidden", String(!open));
      document.body.style.overflow = open ? "hidden" : "";
    };

    toggle.addEventListener("click", () => {
      const isOpen = toggle.getAttribute("aria-expanded") === "true";
      setOpen(!isOpen);
    });

    menu.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => setOpen(false));
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") setOpen(false);
    });
  }

  // ========================================================================
  // 4. Plant & Budget Plan Renderer
  // ========================================================================
  const DEFAULT_PLAN = {
    hardinessZone: "USDA Zone 8a (South Central)",
    summary:
      "Tailored for USDA Zone 8a. Combines hardy ornamental grasses, low water perennials, and clean stone bed edging while leaving house windows and roof geometry untouched.",
    plants: [
      { name: "Karl Foerster Feather Reed Grass", role: "Vertical border structure", water: "Low", unitCost: "$20 each (qty 6)" },
      { name: "May Night Salvia", role: "Pollinator purple accent", water: "Low", unitCost: "$14 each (qty 8)" },
      { name: "Green Velvet Boxwood", role: "Year round evergreen edge", water: "Low", unitCost: "$24 each (qty 8)" },
      { name: "English Lavender", role: "Walkway border fragrance", water: "Very low", unitCost: "$15 each (qty 8)" },
    ],
    materials: [
      { item: "Curved stone bed edging and 4 cubic yards hardwood mulch", diyEstimate: "$340 to $560", proEstimate: "$1,150 to $1,900" },
      { item: "Natural flagstone walkway border and leveling sand", diyEstimate: "$780 to $1,350", proEstimate: "$2,800 to $4,900" },
      { item: "Low voltage brass LED pathway lights (8 fixtures)", diyEstimate: "$240 to $390", proEstimate: "$850 to $1,400" },
    ],
    totalDiyRange: "$1,360 to $2,400",
    totalProRange: "$4,800 to $8,600",
  };

  function renderPaintSpec(spec) {
    const panel = document.getElementById("paint-spec-panel");
    const grid = document.getElementById("paint-spec-grid");
    const heading = document.getElementById("paint-spec-heading");
    if (!panel || !grid) return;
    state.lastPaintSpec = spec || null;

    if (!spec) {
      panel.hidden = true;
      panel.style.display = "none";
      return;
    }

    if (heading) heading.textContent = `Official ${spec.brand} paint specification`;
    grid.textContent = "";
    [
      { role: "Body siding", data: spec.body },
      { role: "Trim & fascia", data: spec.trim },
      { role: "Front door", data: spec.door },
    ].forEach(({ role, data }) => {
      if (!data) return;
      const item = document.createElement("div");
      item.className = "paint-spec-item";
      const chip = document.createElement("span");
      chip.className = "paint-spec-chip";
      chip.style.backgroundColor = data.hex;
      const info = document.createElement("div");
      info.style.display = "flex";
      info.style.flexDirection = "column";
      const roleEl = document.createElement("span");
      roleEl.className = "caption-5 text-muted";
      roleEl.textContent = role;
      const nameEl = document.createElement("span");
      nameEl.className = "caption-3";
      nameEl.textContent = `${data.code} · ${data.name}`;
      const sheenEl = document.createElement("span");
      sheenEl.className = "caption-5 text-secondary";
      sheenEl.textContent = data.sheen;
      info.append(roleEl, nameEl, sheenEl);
      item.append(chip, info);
      grid.appendChild(item);
    });

    panel.hidden = false;
    panel.style.display = "flex";
  }

  function renderPlan(plan) {
    const p = plan || DEFAULT_PLAN;
    state.lastPlan = p;
    const zoneEl = document.getElementById("plan-zone");
    const summaryEl = document.getElementById("plan-summary");
    const diyEl = document.getElementById("plan-diy-total");
    const proEl = document.getElementById("plan-pro-total");
    const plantsEl = document.getElementById("plan-plants");
    const materialsEl = document.getElementById("plan-materials");

    if (zoneEl) zoneEl.textContent = p.hardinessZone.toUpperCase();
    if (summaryEl) summaryEl.textContent = p.summary;
    if (diyEl) diyEl.textContent = p.totalDiyRange;
    if (proEl) proEl.textContent = p.totalProRange;

    if (plantsEl) {
      plantsEl.textContent = "";
      (p.plants || []).forEach((item) => {
        const li = document.createElement("li");
        li.className = "plan-item";
        const name = document.createElement("span");
        name.className = "body-4";
        name.textContent = item.name;
        const meta = document.createElement("span");
        meta.className = "caption-4 text-secondary";
        meta.textContent = `${item.role} · Water: ${item.water} · ${item.unitCost}`;
        li.append(name, meta);
        plantsEl.appendChild(li);
      });
    }

    if (materialsEl) {
      materialsEl.textContent = "";
      (p.materials || []).forEach((item) => {
        const li = document.createElement("li");
        li.className = "plan-item";
        const name = document.createElement("span");
        name.className = "body-4";
        name.textContent = item.item;
        const meta = document.createElement("span");
        meta.className = "caption-4 mono-data text-secondary";
        meta.textContent = `DIY ${item.diyEstimate} · Pro ${item.proEstimate}`;
        li.append(name, meta);
        materialsEl.appendChild(li);
      });
    }
  }

  // ========================================================================
  // 5. Credits & Auth State
  // ========================================================================
  function updateAuthUI() {
    const pill = document.getElementById("nav-credit-pill");
    const authBtn = document.getElementById("nav-auth-btn");
    if (pill) {
      pill.textContent = state.credits === 1 ? "1 credit left" : `${state.credits} credits`;
    }
    if (authBtn) {
      authBtn.textContent = state.user && state.user.email ? state.user.email.split("@")[0] : "Sign in";
    }
  }

  async function syncSession() {
    try {
      const [cfgResp, meResp] = await Promise.all([fetch("/api/config"), fetch("/api/me")]);
      if (cfgResp.ok) {
        const cfg = await cfgResp.json();
        state.liveImageApi = Boolean(cfg.liveImageApi);
        state.turnstileSiteKey = String(cfg.turnstileSiteKey || "");
        initTurnstileWhenReady();
        const note = document.getElementById("studio-mode-note");
        if (note && !cfg.liveImageApi) {
          note.textContent = "Interactive preview mode active. Connect FAL_KEY in Cloudflare secrets for live custom photo edits.";
        }
      }
      if (meResp.ok) {
        const me = await meResp.json();
        if (me.user) {
          state.user = me.user;
          state.credits = Number(me.user.credits ?? 2);
        }
      }
    } catch {
      // Static file preview without Worker running
      const note = document.getElementById("studio-mode-note");
      if (note) {
        note.textContent = "Static preview mode. Run npx wrangler dev to test live Cloudflare Worker APIs.";
      }
    }
    updateAuthUI();
  }

  function initAuthModal() {
    const modal = document.getElementById("auth-modal");
    const openBtn = document.getElementById("nav-auth-btn");
    const closeBtn = document.getElementById("auth-close-btn");
    const form = document.getElementById("auth-form");
    const emailInput = document.getElementById("auth-email");
    const errorEl = document.getElementById("auth-error");
    if (!modal || !openBtn || !form) return;

    const setModal = (open) => {
      modal.classList.toggle("is-open", open);
      if (open) {
        window.requestAnimationFrame(() => {
          if (state.turnstile.login.widgetId === null) {
            renderTurnstileWidget("login");
          } else {
            resetTurnstileWidget("login");
          }
        });
        if (emailInput) emailInput.focus();
      }
    };

    openBtn.addEventListener("click", () => setModal(true));
    if (closeBtn) closeBtn.addEventListener("click", () => setModal(false));
    modal.addEventListener("click", (e) => {
      if (e.target === modal) setModal(false);
    });

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const email = (emailInput.value || "").trim().toLowerCase();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        errorEl.textContent = "Enter a valid email address.";
        errorEl.hidden = false;
        return;
      }
      if (state.turnstileSiteKey && !state.turnstile.login.token) {
        errorEl.textContent = "Complete the human verification check first.";
        errorEl.hidden = false;
        return;
      }
      errorEl.hidden = true;
      try {
        const resp = await fetch("/api/auth/login", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            email,
            "cf-turnstile-response": state.turnstile.login.token,
          }),
        });
        const data = await resp.json();
        if (!resp.ok || !data.ok) {
          errorEl.textContent = data.error || "Sign in failed. Try again.";
          errorEl.hidden = false;
          return;
        }
        state.user = data.user;
        state.credits = Number(data.user.credits ?? 2);
        trackEvent("sign_in", { method: "email" });
        updateAuthUI();
        setModal(false);
      } catch {
        // Static preview fallback
        state.user = { email };
        updateAuthUI();
        setModal(false);
      } finally {
        resetTurnstileWidget("login");
      }
    });
  }

  // ========================================================================
  // 6. Interactive Studio Controls & Generation Flow
  // ========================================================================
  function applyUrlPresets() {
    const params = new URLSearchParams(window.location.search);
    const area = params.get("area");
    const style = params.get("style");
    const elements = params.get("elements");

    if (area) {
      const btn = document.querySelector(`[data-chip-group="area"] [data-value="${area}"]`);
      if (btn) btn.click();
    }
    if (style) {
      const btn = document.querySelector(`[data-chip-group="style"] [data-value="${style}"]`);
      if (btn) btn.click();
    }
    if (elements) {
      document.querySelectorAll('[data-chip-multi="elements"] .chip').forEach((c) => {
        c.classList.remove("is-active");
      });
      state.elements.clear();
      elements.split(",").forEach((el) => {
        const btn = document.querySelector(`[data-chip-multi="elements"] [data-value="${el.trim()}"]`);
        if (btn) btn.click();
      });
    }
  }

  function showStudioAlert(message, type = "info") {
    const el = document.getElementById("studio-alert");
    if (!el) return;
    if (!message) {
      el.hidden = true;
      return;
    }
    el.textContent = message;
    el.className = `inline-alert body-5 ${type === "error" ? "is-error" : type === "success" ? "is-success" : ""}`;
    el.hidden = false;
  }

  function initStudio() {
    const uploadZone = document.getElementById("upload-zone");
    const photoInput = document.getElementById("photo-input");
    const uploadPreview = document.getElementById("upload-preview");
    const uploadLabel = document.getElementById("upload-label");
    const loadSampleBtn = document.getElementById("load-sample-btn");
    const generateBtn = document.getElementById("generate-btn");
    const rerollBtn = document.getElementById("reroll-btn");
    const printBtn = document.getElementById("print-plan-btn");
    const skeleton = document.getElementById("studio-skeleton");
    const resultWrap = document.getElementById("studio-result-wrap");
    const beforeImg = document.getElementById("studio-before-img");
    const afterImg = document.getElementById("studio-after-img");
    const downloadBtn = document.getElementById("download-btn");
    const afterTag = document.getElementById("studio-after-tag");
    const locationInput = document.getElementById("location-input");

    if (!generateBtn) return;

    // Single-select chips (area, style)
    document.querySelectorAll("[data-chip-group]").forEach((group) => {
      const key = group.dataset.chipGroup;
      group.querySelectorAll(".chip").forEach((chip) => {
        chip.addEventListener("click", () => {
          group.querySelectorAll(".chip").forEach((c) => c.classList.remove("is-active"));
          chip.classList.add("is-active");
          state[key] = chip.dataset.value;
        });
      });
    });

    // Official Paint Palette swatches (Sherwin-Williams & Benjamin Moore)
    document.querySelectorAll("[data-paint-group] .swatch-card").forEach((card) => {
      card.addEventListener("click", () => {
        document.querySelectorAll("[data-paint-group] .swatch-card").forEach((c) => c.classList.remove("is-active"));
        card.classList.add("is-active");
        state.paintPaletteId = card.dataset.paint || "";
        renderPaintSpec(state.paintPaletteId ? LOCAL_PAINT_PALETTES[state.paintPaletteId] : null);
      });
    });

    // Multi-select chips (elements)
    document.querySelectorAll("[data-chip-multi]").forEach((group) => {
      group.querySelectorAll(".chip").forEach((chip) => {
        chip.addEventListener("click", () => {
          const val = chip.dataset.value;
          if (state.elements.has(val)) {
            state.elements.delete(val);
            chip.classList.remove("is-active");
          } else {
            state.elements.add(val);
            chip.classList.add("is-active");
          }
        });
      });
    });

    // File upload handler
    const handleFile = (file) => {
      if (!file) return;
      if (!/^image\/(jpeg|png|webp)$/.test(file.type)) {
        showStudioAlert("Upload failed. Choose a JPG, PNG, or WebP photo.", "error");
        return;
      }
      if (file.size > 10 * 1024 * 1024) {
        showStudioAlert("Upload failed. The photo is over 10 MB.", "error");
        return;
      }
      const reader = new FileReader();
      reader.onload = () => {
        state.imageDataUrl = reader.result;
        if (uploadPreview) uploadPreview.src = state.imageDataUrl;
        if (beforeImg) beforeImg.src = state.imageDataUrl;
        if (uploadLabel) uploadLabel.textContent = `${file.name} ready`;
        showStudioAlert("");
      };
      reader.readAsDataURL(file);
    };

    if (uploadZone && photoInput) {
      uploadZone.addEventListener("click", () => photoInput.click());
      uploadZone.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          photoInput.click();
        }
      });
      uploadZone.addEventListener("dragover", (e) => {
        e.preventDefault();
        uploadZone.classList.add("is-dragover");
      });
      uploadZone.addEventListener("dragleave", () => uploadZone.classList.remove("is-dragover"));
      uploadZone.addEventListener("drop", (e) => {
        e.preventDefault();
        uploadZone.classList.remove("is-dragover");
        handleFile(e.dataTransfer?.files?.[0]);
      });
      photoInput.addEventListener("change", () => handleFile(photoInput.files?.[0]));
    }

    if (loadSampleBtn) {
      loadSampleBtn.addEventListener("click", () => {
        state.imageDataUrl = "/images/front-before.jpg";
        if (uploadPreview) uploadPreview.src = "/images/front-before.jpg";
        if (beforeImg) beforeImg.src = "/images/front-before.jpg";
        if (uploadLabel) uploadLabel.textContent = "Sample front yard loaded";
        showStudioAlert("");
      });
    }

    // Generate button
    generateBtn.addEventListener("click", async () => {
      if (state.turnstileSiteKey && !state.turnstile.generate.token) {
        showStudioAlert("Complete the human verification check above before generating.", "error");
        return;
      }
      showStudioAlert("");
      generateBtn.disabled = true;
      generateBtn.textContent = "Locking architecture and rendering...";
      if (skeleton) skeleton.style.display = "flex";
      if (resultWrap) resultWrap.style.display = "none";

      try {
        const resp = await fetch("/api/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            imageDataUrl: state.imageDataUrl,
            area: state.area,
            style: state.style,
            paintPaletteId: state.paintPaletteId,
            elements: Array.from(state.elements),
            location: locationInput ? locationInput.value.trim() : "",
            "cf-turnstile-response": state.turnstile.generate.token,
          }),
        });
        const data = await resp.json();

        if (!resp.ok || !data.ok) {
          if (data.code === "AUTH_REQUIRED") {
            document.getElementById("auth-modal")?.classList.add("is-open");
          }
          showStudioAlert(data.error || "Render failed. Your credit was not charged.", "error");
        } else {
          state.lastGenerationId = data.generationId;
          state.lastAfterUrl = data.afterUrl;
          state.credits = Number(data.creditsRemaining ?? state.credits);
          updateAuthUI();

          if (beforeImg) beforeImg.src = state.imageDataUrl;
          if (afterImg) afterImg.src = data.afterUrl;
          if (downloadBtn) downloadBtn.href = data.afterUrl;
          if (afterTag) afterTag.textContent = `After · ${state.style.replace(/-/g, " ")}`;
          if (rerollBtn) rerollBtn.hidden = !data.rerollAvailable;
          renderPlan(data.plan);
          renderPaintSpec(data.paintSpec || (state.paintPaletteId ? LOCAL_PAINT_PALETTES[state.paintPaletteId] : null));
          trackEvent("generate_redesign", { area: state.area, style: state.style, paint: state.paintPaletteId || "none", mode: data.mode });

          const modeMsg =
            data.mode === "live"
              ? "Render complete. Inspect the slider and climate plant sheet below."
              : "Preview render complete in demo mode. Connect FAL_KEY to edit custom uploads live.";
          showStudioAlert(modeMsg, "success");
        }
      } catch {
        // Graceful offline static preview fallback
        renderPlan(DEFAULT_PLAN);
        showStudioAlert("Preview updated locally. Run npx wrangler dev for live API generation.", "success");
      } finally {
        resetTurnstileWidget("generate");
        if (skeleton) skeleton.style.display = "none";
        if (resultWrap) resultWrap.style.display = "flex";
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate redesign and plant list";
      }
    });

    // Free structure reroll
    if (rerollBtn) {
      rerollBtn.addEventListener("click", async () => {
        if (!state.lastGenerationId) return;
        rerollBtn.disabled = true;
        rerollBtn.textContent = "Rerolling free...";
        try {
          const resp = await fetch("/api/reroll", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              generationId: state.lastGenerationId,
              imageDataUrl: state.imageDataUrl,
              area: state.area,
              style: state.style,
              elements: Array.from(state.elements),
            }),
          });
          const data = await resp.json();
          if (resp.ok && data.ok) {
            if (afterImg) afterImg.src = data.afterUrl;
            if (downloadBtn) downloadBtn.href = data.afterUrl;
            rerollBtn.hidden = true;
            trackEvent("free_reroll", { area: state.area, style: state.style });
            showStudioAlert(data.message || "Free reroll complete. No credit was charged.", "success");
          } else {
            showStudioAlert(data.error || "Could not reroll right now.", "error");
          }
        } catch {
          showStudioAlert("Reroll requires the Cloudflare Worker backend.", "error");
        } finally {
          rerollBtn.disabled = false;
          rerollBtn.textContent = "Free structure reroll";
        }
      });
    }

    if (printBtn) {
      printBtn.addEventListener("click", () => {
        const pb = document.getElementById("print-before-img");
        const pa = document.getElementById("print-after-img");
        const pt = document.getElementById("print-brief-title");
        const pm = document.getElementById("print-brief-meta");
        if (pb) pb.src = state.imageDataUrl;
        if (pa) pa.src = state.lastAfterUrl || "/images/front-after.jpg";
        if (pt) pt.textContent = `${state.area.replace(/-/g, " ").toUpperCase()} · ${state.style.replace(/-/g, " ")} Proposal`;
        if (pm) {
          const loc = locationInput ? locationInput.value.trim() : "";
          pm.textContent = `${loc ? loc + " · " : ""}${new Date().toLocaleDateString()} · yardcurb.app`;
        }
        trackEvent("export_hoa_pdf", { area: state.area, style: state.style, paint: state.paintPaletteId || "none" });
        window.print();
      });
    }

    // Multi-Option Compare & Vote Board
    const saveVoteBtn = document.getElementById("save-vote-btn");
    const createShareBtn = document.getElementById("create-share-btn");
    const voteStrip = document.getElementById("vote-board-strip");
    const voteEmpty = document.getElementById("vote-board-empty");
    const shareBox = document.getElementById("share-link-box");
    const shareAnchor = document.getElementById("share-link-anchor");
    const copyShareBtn = document.getElementById("copy-share-btn");

    function renderVoteBoard() {
      if (!voteStrip || !createShareBtn) return;
      voteStrip.textContent = "";
      if (voteEmpty) voteEmpty.hidden = state.savedOptions.length > 0;
      createShareBtn.disabled = state.savedOptions.length < 2;
      createShareBtn.textContent =
        state.savedOptions.length >= 2
          ? `Create vote link (${state.savedOptions.length} options)`
          : `Create vote link (save ${2 - state.savedOptions.length} more)`;

      state.savedOptions.forEach((opt, idx) => {
        const card = document.createElement("div");
        card.className = "vote-thumb-card";
        const top = document.createElement("div");
        top.style.display = "flex";
        top.style.justifyContent = "space-between";
        top.style.alignItems = "center";
        const tag = document.createElement("span");
        tag.className = "caption-3 mono-data text-accent";
        tag.textContent = `OPTION ${String.fromCharCode(65 + idx)}`;
        const rm = document.createElement("button");
        rm.type = "button";
        rm.className = "btn btn-secondary button-xsm";
        rm.textContent = "Remove";
        rm.addEventListener("click", () => {
          state.savedOptions.splice(idx, 1);
          renderVoteBoard();
        });
        top.append(tag, rm);

        const img = document.createElement("img");
        img.src = opt.afterUrl;
        img.alt = opt.label;
        const lbl = document.createElement("span");
        lbl.className = "caption-3";
        lbl.textContent = opt.label;
        const sub = document.createElement("span");
        sub.className = "caption-5 text-secondary";
        sub.textContent = opt.paintLabel || opt.diyRange || opt.hardinessZone;

        card.append(top, img, lbl, sub);
        voteStrip.appendChild(card);
      });
    }

    if (saveVoteBtn) {
      saveVoteBtn.addEventListener("click", () => {
        if (state.savedOptions.length >= 4) {
          showStudioAlert("Vote board holds up to 4 options. Remove one to add another.", "error");
          return;
        }
        const plan = state.lastPlan || DEFAULT_PLAN;
        const paint = state.lastPaintSpec;
        const label = paint
          ? `${state.style.replace(/-/g, " ")} (${paint.label})`
          : `${state.area.replace(/-/g, " ")} · ${state.style.replace(/-/g, " ")}`;
        state.savedOptions.push({
          label,
          area: state.area,
          style: state.style,
          afterUrl: state.lastAfterUrl || "/images/front-after.jpg",
          diyRange: plan.totalDiyRange || "",
          proRange: plan.totalProRange || "",
          hardinessZone: plan.hardinessZone || "",
          paintLabel: paint ? `${paint.brand}: ${paint.body.code} + ${paint.trim.code}` : "",
          paintBody: paint ? paint.body : null,
          paintTrim: paint ? paint.trim : null,
        });
        renderVoteBoard();
        showStudioAlert(`Saved as Option ${String.fromCharCode(64 + state.savedOptions.length)} on your vote board.`, "success");
      });
    }

    if (createShareBtn) {
      createShareBtn.addEventListener("click", async () => {
        if (state.savedOptions.length < 2) return;
        createShareBtn.disabled = true;
        createShareBtn.textContent = "Creating vote link...";
        try {
          const resp = await fetch("/api/share", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              title: "Which outdoor design should we pick?",
              location: locationInput ? locationInput.value.trim() : "",
              options: state.savedOptions,
            }),
          });
          const data = await resp.json();
          if (resp.ok && data.ok && data.shareUrl) {
            if (shareAnchor) {
              shareAnchor.href = data.shareUrl;
              shareAnchor.textContent = data.shareUrl;
            }
            if (shareBox) {
              shareBox.hidden = false;
              shareBox.style.display = "flex";
            }
            trackEvent("create_vote_board", { option_count: state.savedOptions.length });
          } else {
            showStudioAlert(data.error || "Could not create vote link.", "error");
          }
        } catch {
          showStudioAlert("Share link requires the Cloudflare Worker backend.", "error");
        } finally {
          renderVoteBoard();
        }
      });
    }

    if (copyShareBtn && shareAnchor) {
      copyShareBtn.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(shareAnchor.href);
          copyShareBtn.textContent = "Copied";
          setTimeout(() => { copyShareBtn.textContent = "Copy link"; }, 1800);
        } catch {
          copyShareBtn.textContent = "Select URL";
        }
      });
    }

    // Checkout buttons
    const pricingAlert = document.getElementById("pricing-alert");
    document.querySelectorAll(".checkout-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const packId = btn.dataset.pack;
        trackEvent("begin_checkout", { pack_id: packId });
        btn.disabled = true;
        try {
          const resp = await fetch("/api/checkout", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ packId, email: state.user?.email || "" }),
          });
          const data = await resp.json();
          if (resp.ok && data.checkoutUrl) {
            window.location.href = data.checkoutUrl;
            return;
          }
          if (pricingAlert) {
            pricingAlert.textContent = data.error || "Checkout is ready once payment secrets are added.";
            pricingAlert.className = "inline-alert body-5";
            pricingAlert.hidden = false;
          }
        } catch {
          if (pricingAlert) {
            pricingAlert.textContent = "Checkout endpoint is ready in worker.js. Configure Creem or Lemon Squeezy secrets after deploying.";
            pricingAlert.className = "inline-alert body-5";
            pricingAlert.hidden = false;
          }
        } finally {
          btn.disabled = false;
        }
      });
    });
  }

  // Bootstrap
  document.addEventListener("DOMContentLoaded", () => {
    initSliders();
    initReveals();
    initMobileMenu();
    initAuthModal();
    initStudio();
    renderPlan(DEFAULT_PLAN);
    applyUrlPresets();
    syncSession();
  });
})();
