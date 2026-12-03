import { LOCALES, TRACKS, HOSPITALS, ROUTE_TEMPLATES, FAQS } from "./data.js";

let currentLocale = "en";
let activeTrack = "all";
let activeCity = "all";
let searchQuery = "";

const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// ============================================================================
// 1. i18n Language Switcher (EN complete, RU & AR RTL preview scaffolding)
// ============================================================================
function getNestedValue(obj, path) {
  return path.split(".").reduce((acc, part) => (acc ? acc[part] : undefined), obj);
}

function applyLocale(code) {
  const dict = LOCALES[code] || LOCALES.en;
  currentLocale = dict.code;

  document.documentElement.lang = dict.code;
  document.documentElement.dir = dict.dir;

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const val = getNestedValue(dict, el.dataset.i18n);
    if (val) el.textContent = val;
  });

  // Update tagline word spans
  const taglineEl = document.getElementById("tagline-reveal");
  if (taglineEl && dict.tagline) {
    renderTaglineWords(taglineEl, dict.tagline);
  }

  // Update preview notice banner
  const noticeEl = document.getElementById("locale-notice");
  if (noticeEl) {
    if (dict.notice) {
      noticeEl.textContent = dict.notice;
      noticeEl.classList.add("is-visible");
    } else {
      noticeEl.textContent = "";
      noticeEl.classList.remove("is-visible");
    }
  }

  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.classList.toggle("is-active", btn.dataset.lang === currentLocale);
  });
}

// ============================================================================
// 2. Mobile Menu Toggle (B7 animated drawer & staggered link entrance)
// ============================================================================
function initMobileMenu() {
  const toggle = document.getElementById("menu-toggle");
  const menu = document.getElementById("mobile-menu");
  if (!toggle || !menu) return;

  const setOpen = (open) => {
    toggle.setAttribute("aria-expanded", String(open));
    menu.setAttribute("aria-hidden", String(!open));
    menu.inert = !open;
    menu.classList.toggle("is-open", open);
    document.body.style.overflow = open ? "hidden" : "";
  };

  toggle.addEventListener("click", () => {
    const isOpen = toggle.getAttribute("aria-expanded") === "true";
    setOpen(!isOpen);
  });

  menu.querySelectorAll(".mobile-nav-link").forEach((link) => {
    link.addEventListener("click", () => setOpen(false));
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
      setOpen(false);
    }
  });
}

// ============================================================================
// 3. Scroll Reveals (B7) & Mandatory Word by Word Tagline Reveal (B11)
// ============================================================================
function initScrollReveals() {
  const reveals = document.querySelectorAll(".reveal");
  if (prefersReducedMotion || !("IntersectionObserver" in window)) {
    reveals.forEach((el) => el.classList.add("is-visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.01, rootMargin: "0px 0px -10px 0px" }
  );

  reveals.forEach((el) => observer.observe(el));
}

function renderTaglineWords(container, text) {
  container.innerHTML = "";
  const words = text.trim().split(/\s+/);
  words.forEach((word, idx) => {
    const span = document.createElement("span");
    span.className = prefersReducedMotion ? "tagline-word is-lit" : "tagline-word";
    span.textContent = word;
    container.appendChild(span);
    if (idx < words.length - 1) {
      container.appendChild(document.createTextNode(" "));
    }
  });
  updateTaglineProgress();
}

let taglineRafPending = false;

function updateTaglineProgress() {
  const container = document.getElementById("tagline-reveal");
  if (!container) return;
  const words = container.querySelectorAll(".tagline-word");
  if (!words.length) return;

  if (prefersReducedMotion) {
    words.forEach((w) => w.classList.add("is-lit"));
    return;
  }

  const rect = container.getBoundingClientRect();
  const vh = window.innerHeight || 800;
  // Progress from 0 when section top enters 88% of viewport to 1 when reaching 32%
  const start = vh * 0.88;
  const end = vh * 0.32;
  const rawProgress = (start - rect.top) / (start - end);
  const clamped = Math.max(0, Math.min(1, rawProgress));
  const litCount = Math.floor(clamped * words.length);

  words.forEach((w, index) => {
    w.classList.toggle("is-lit", index < litCount);
  });
}

function initTaglineScroll() {
  const container = document.getElementById("tagline-reveal");
  if (!container) return;
  renderTaglineWords(container, LOCALES[currentLocale].tagline);

  if (prefersReducedMotion) return;

  window.addEventListener(
    "scroll",
    () => {
      if (taglineRafPending) return;
      taglineRafPending = true;
      window.requestAnimationFrame(() => {
        updateTaglineProgress();
        taglineRafPending = false;
      });
    },
    { passive: true }
  );
}

// ============================================================================
// 4. Interactive Hospital & Specialty Guide Explorer (B9: skeleton + empty state)
// ============================================================================
function renderTrackTabs() {
  const container = document.getElementById("track-tabs");
  if (!container) return;
  container.innerHTML = TRACKS.map(
    (t) => `
      <button
        type="button"
        role="tab"
        aria-selected="${t.id === activeTrack}"
        class="filter-tab button-sm ${t.id === activeTrack ? "is-active" : ""}"
        data-track="${t.id}"
      >
        ${t.label}
      </button>
    `
  ).join("");

  container.querySelectorAll(".filter-tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      activeTrack = btn.dataset.track;
      renderTrackTabs();
      renderHospitalsWithSkeleton();
    });
  });
}

function renderHospitalSkeletons() {
  const grid = document.getElementById("hospital-grid");
  if (!grid) return;
  grid.innerHTML = [1, 2, 3, 4]
    .map(
      () => `
      <div class="skeleton-card" aria-hidden="true">
        <div class="skeleton-bar" style="width:35%;"></div>
        <div class="skeleton-bar" style="width:75%;height:24px;"></div>
        <div class="skeleton-bar" style="width:100%;"></div>
        <div class="skeleton-bar" style="width:90%;"></div>
      </div>
    `
    )
    .join("");
}

function renderHospitalsWithSkeleton() {
  renderHospitalSkeletons();
  window.setTimeout(renderHospitals, prefersReducedMotion ? 0 : 180);
}

function renderHospitals() {
  const grid = document.getElementById("hospital-grid");
  if (!grid) return;

  const q = searchQuery.trim().toLowerCase();
  const filtered = HOSPITALS.filter((h) => {
    const matchTrack = activeTrack === "all" || h.track === activeTrack;
    const matchCity = activeCity === "all" || h.city === activeCity;
    const matchQuery =
      !q ||
      h.name.toLowerCase().includes(q) ||
      h.city.toLowerCase().includes(q) ||
      h.chineseName.toLowerCase().includes(q) ||
      h.bestFor.some((b) => b.toLowerCase().includes(q)) ||
      h.notes.toLowerCase().includes(q);
    return matchTrack && matchCity && matchQuery;
  });

  if (filtered.length === 0) {
    grid.innerHTML = `
      <div class="empty-state" style="grid-column: 1 / -1;">
        <h3 class="title-2">No hospitals match that filter yet</h3>
        <p class="body-6 text-secondary" style="max-width:460px;">
          Try clearing your search keyword or switching back to all cities. You can also submit a custom route request for specialized cases.
        </p>
        <button type="button" class="btn btn-secondary button-sm" id="reset-filters-btn">
          Reset directory filters
        </button>
      </div>
    `;
    const resetBtn = document.getElementById("reset-filters-btn");
    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        activeTrack = "all";
        activeCity = "all";
        searchQuery = "";
        document.getElementById("hospital-search").value = "";
        document.getElementById("city-filter").value = "all";
        renderTrackTabs();
        renderHospitals();
      });
    }
    return;
  }

  grid.innerHTML = filtered
    .map(
      (h) => `
      <article class="hospital-card">
        <div style="display:flex;flex-direction:column;gap:16px;">
          <figure class="hospital-media" style="margin:0;">
            <img src="${h.image}" alt="${h.imageAlt}" width="960" height="540" loading="lazy" decoding="async">
            <div class="media-badge-row">
              <span class="media-pill caption-3">${h.city}</span>
              <span class="media-pill caption-4 mono-data">${h.accreditation || "Grade 3A"}</span>
            </div>
          </figure>

          <div>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="caption-3 text-accent">${h.district}</span>
              <span class="caption-4 mono-data text-muted">${h.languages || "EN / CN"}</span>
            </div>
            <h3 class="title-2" style="margin-top:4px;">${h.name}</h3>
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:4px;">
              <p class="caption-2 text-muted">${h.chineseName}</p>
              <button
                type="button"
                class="btn btn-ghost button-xsm copy-taxi-btn"
                data-copy="${h.chineseName}"
                style="padding:4px 8px;min-height:28px;border:1px solid var(--border-default);"
              >
                Copy Chinese
              </button>
            </div>
            <p class="caption-5 text-muted" style="margin-top:4px;">${h.address}</p>
          </div>

          <div class="tag-list">
            ${h.bestFor.map((item) => `<span class="tag caption-4">${item}</span>`).join("")}
          </div>

          <div class="spec-list">
            <div class="spec-row">
              <span class="caption-4 spec-key">Self pay estimate</span>
              <span class="body-4 mono-data text-accent spec-val">${h.estimatedCost}</span>
            </div>
            <div class="spec-row">
              <span class="caption-4 spec-key">Typical stay</span>
              <span class="body-6 mono-data spec-val">${h.typicalStay}</span>
            </div>
            <div class="spec-row">
              <span class="caption-4 spec-key">Passport booking</span>
              <span class="body-6 spec-val">${h.passportBooking}</span>
            </div>
            <div class="spec-row">
              <span class="caption-4 spec-key">Payment &amp; billing</span>
              <span class="body-6 spec-val">${h.cardPayment}</span>
            </div>
          </div>

          <p class="body-6 text-secondary">${h.notes}</p>
        </div>

        <div style="display:flex;flex-direction:column;gap:12px;padding-top:8px;">
          <span class="caption-4 text-muted">${h.transitTip}</span>
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            <a href="${h.guideUrl}" class="btn btn-primary button-sm">
              Hospital dossier
            </a>
            <button
              type="button"
              class="btn btn-secondary button-sm use-in-planner-btn"
              data-track="${h.track}"
              data-city="${h.city}"
            >
              Plan ${h.city} trip
            </button>
          </div>
        </div>
      </article>
    `
    )
    .join("");

  grid.querySelectorAll(".copy-taxi-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const text = btn.dataset.copy;
      try {
        await navigator.clipboard.writeText(text);
        btn.textContent = "Copied for Didi";
        window.setTimeout(() => {
          btn.textContent = "Copy for taxi";
        }, 1800);
      } catch (_) {
        btn.textContent = text;
      }
    });
  });

  // Map 6 directory tracks to the 4 core route planner templates
  const trackToPlanner = {
    "dental-eye": "dental-eye-checkup",
    checkup: "dental-eye-checkup",
    "neuro-ortho": "grade3a-imd",
    "surgery-jci": "grade3a-imd",
    "tcm-boao": "tcm-rehab",
  };

  grid.querySelectorAll(".use-in-planner-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const mappedTrack = trackToPlanner[btn.dataset.track] || "grade3a-imd";
      const trackSelect = document.getElementById("planner-track");
      const leadTrack = document.getElementById("lead-track");
      const leadCity = document.getElementById("lead-city");
      if (trackSelect) trackSelect.value = mappedTrack;
      if (leadTrack) leadTrack.value = mappedTrack;
      if (leadCity) leadCity.value = btn.dataset.city;
      renderRoutePlan(mappedTrack, document.getElementById("planner-visa").value);
      document.getElementById("planner").scrollIntoView({ behavior: prefersReducedMotion ? "auto" : "smooth" });
    });
  });
}

// ============================================================================
// 5. Interactive Medical Trip Route Planner + Affiliate Essentials
// ============================================================================
function renderRoutePlan(trackId, visaType) {
  const output = document.getElementById("planner-output");
  const plan = ROUTE_TEMPLATES[trackId] || ROUTE_TEMPLATES["dental-eye-checkup"];
  if (!output || !plan) return;

  const visaNoteMap = {
    "240h": "240 hour visa free transit covers up to 10 days with a confirmed onward ticket to a third country or region (including Hong Kong or Macau).",
    "30d": "30 day unilateral visa free entry allows direct round trip stays for eligible passports without extra transit routing.",
    visa: "Apply for an L tourist visa or medical visit visa at least 3 weeks prior if your stay exceeds 30 days or requires multiple entries.",
  };

  output.innerHTML = `
    <div style="display:flex;flex-direction:column;gap:24px;">
      <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap;padding:16px;background:var(--bg-subtle);border:1px solid var(--border-default);border-radius:var(--r-lg);">
        <div style="display:flex;flex-direction:column;gap:4px;">
          <span class="caption-3 mono-data text-accent">RECOMMENDED ITINERARY</span>
          <h3 class="heading-5">${plan.title}</h3>
          <p class="body-6 text-secondary">${visaNoteMap[visaType]}</p>
        </div>
        <div style="display:flex;flex-direction:column;gap:4px;">
          <span class="caption-4 text-muted">Typical stay: <strong class="mono-data" style="color:var(--ink-primary);">${plan.durationLabel}</strong></span>
          <span class="caption-4 text-muted">Budget guide: <strong class="mono-data" style="color:var(--ink-primary);">${plan.budgetRange}</strong></span>
          <span class="caption-4 text-muted">Best cities: <strong style="color:var(--ink-primary);">${plan.bestCities.join(", ")}</strong></span>
        </div>
      </div>

      <div class="timeline-list">
        ${plan.days
          .map(
            (step) => `
          <article class="timeline-card">
            <span class="caption-3 mono-data text-accent">${step.day}</span>
            <h4 class="title-3">${step.focus}</h4>
            <p class="body-6 text-secondary">${step.detail}</p>
          </article>
        `
          )
          .join("")}
      </div>

      <div style="display:flex;flex-direction:column;gap:12px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
          <h4 class="title-2">Trip essentials near your hospital</h4>
          <span class="caption-4 text-muted">Verified travel partners (Affiliate links)</span>
        </div>

        <div class="affiliate-grid">
          ${plan.affiliates
            .map(
              (aff) => `
            <article class="affiliate-card">
              <div style="display:flex;flex-direction:column;gap:8px;">
                <span class="caption-3 text-accent">${aff.category}</span>
                <h5 class="title-3">${aff.title}</h5>
                <p class="body-6 text-secondary">${aff.detail}</p>
              </div>
              <a href="${aff.url}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">
                ${aff.cta}
              </a>
            </article>
          `
            )
            .join("")}
        </div>
      </div>

      <div style="display:flex;flex-direction:column;gap:12px;padding:16px;background:var(--bg-subtle);border:1px solid var(--border-default);border-radius:var(--r-lg);">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
          <h4 class="title-3">Show this bilingual phrase card at hospital reception</h4>
          <span class="caption-4 mono-data text-accent">OFFLINE READY</span>
        </div>
        <div class="grid-2" style="gap:12px;">
          <div style="background:var(--bg-base);border:1px solid var(--border-default);border-radius:var(--r-md);padding:12px;">
            <span class="caption-4 text-muted">International Department</span>
            <p class="body-4" style="margin-top:4px;">请问国际医疗部怎么走？</p>
            <p class="caption-5 text-secondary">Where is the International Medical Department?</p>
          </div>
          <div style="background:var(--bg-base);border:1px solid var(--border-default);border-radius:var(--r-md);padding:12px;">
            <span class="caption-4 text-muted">Passport registration</span>
            <p class="body-4" style="margin-top:4px;">我是外籍患者，请用护照建档挂号。</p>
            <p class="caption-5 text-secondary">I am an overseas visitor registering with my passport.</p>
          </div>
          <div style="background:var(--bg-base);border:1px solid var(--border-default);border-radius:var(--r-md);padding:12px;">
            <span class="caption-4 text-muted">Insurance receipts</span>
            <p class="body-4" style="margin-top:4px;">我需要盖章的英文费用明细和诊断证明报销。</p>
            <p class="caption-5 text-secondary">I need stamped itemized receipts and a medical summary.</p>
          </div>
          <div style="background:var(--bg-base);border:1px solid var(--border-default);border-radius:var(--r-md);padding:12px;">
            <span class="caption-4 text-muted">Foreign card cashier</span>
            <p class="body-4" style="margin-top:4px;">请问哪里可以刷 Visa 或 Mastercard 外卡？</p>
            <p class="caption-5 text-secondary">Which cashier counter accepts Visa or Mastercard?</p>
          </div>
        </div>
      </div>
    </div>
  `;
}

// ============================================================================
// 5B. Interactive China Medical Cost Savings Calculator
// ============================================================================
const CALC_DATA = {
  implant: {
    label: "Swiss Straumann dental implant and crown (Shenzhen)",
    chinaClinical: 1320,
    nights: 3,
    localTransit: 85,
    track: "dental-eye-checkup",
    city: "Shenzhen",
    homeCost: { us: 5400, au: 4900, uk: 4200, ca: 4600 },
  },
  smile: {
    label: "Bilateral Zeiss SMILE laser eye surgery (Guangzhou)",
    chinaClinical: 2750,
    nights: 4,
    localTransit: 110,
    track: "dental-eye-checkup",
    city: "Guangzhou",
    homeCost: { us: 6200, au: 5600, uk: 5100, ca: 5200 },
  },
  checkup: {
    label: "Executive full body checkup with CT and MRI (Shanghai)",
    chinaClinical: 820,
    nights: 3,
    localTransit: 95,
    track: "dental-eye-checkup",
    city: "Shanghai",
    homeCost: { us: 4500, au: 3200, uk: 3400, ca: 3600 },
  },
  imd: {
    label: "Grade 3A chief specialist workup and 3.0T MRI (Beijing PUMCH)",
    chinaClinical: 560,
    nights: 4,
    localTransit: 110,
    track: "grade3a-imd",
    city: "Beijing",
    homeCost: { us: 3800, au: 2600, uk: 2900, ca: 3100 },
  },
  tcm: {
    label: "7 day hospital grade TCM and acupuncture rehab (Beijing / Chengdu)",
    chinaClinical: 540,
    nights: 7,
    localTransit: 140,
    track: "tcm-rehab",
    city: "Chengdu",
    homeCost: { us: 2400, au: 1950, uk: 1850, ca: 2050 },
  },
};

function renderCalculator() {
  const output = document.getElementById("calc-output");
  const procEl = document.getElementById("calc-procedure");
  const countryEl = document.getElementById("calc-country");
  const hotelEl = document.getElementById("calc-hotel");
  const escortEl = document.getElementById("calc-escort");
  if (!output || !procEl || !countryEl || !hotelEl || !escortEl) return;

  const item = CALC_DATA[procEl.value] || CALC_DATA.implant;
  const country = countryEl.value;
  const hotelRate = hotelEl.value === "premium" ? 190 : 95;
  const escortCost = escortEl.value === "escort" ? 260 : 0;

  const hotelTotal = item.nights * hotelRate;
  const chinaTotal = item.chinaClinical + hotelTotal + item.localTransit + escortCost;
  const homeTotal = item.homeCost[country] || item.homeCost.us;
  const savings = Math.max(0, homeTotal - chinaTotal);
  const savingsPct = Math.round((savings / homeTotal) * 100);

  output.innerHTML = `
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;">
      <div class="card card-subtle" style="gap:8px;padding:20px;">
        <span class="caption-3 text-muted">CHINA TOTAL (EXCL. FLIGHTS)</span>
        <span class="heading-4 mono-data text-accent">$${chinaTotal.toLocaleString()}</span>
        <span class="caption-4 text-secondary">Clinical $${item.chinaClinical.toLocaleString()} + ${item.nights} nights hotel $${hotelTotal.toLocaleString()} + local $${item.localTransit}${escortCost ? ` + escort $${escortCost}` : ""}</span>
      </div>

      <div class="card card-subtle" style="gap:8px;padding:20px;">
        <span class="caption-3 text-muted">HOME COUNTRY SELF PAY</span>
        <span class="heading-4 mono-data">$${homeTotal.toLocaleString()}</span>
        <span class="caption-4 text-secondary">Typical 2026 private self pay benchmark before wait times.</span>
      </div>

      <div class="card" style="gap:8px;padding:20px;border-color:var(--accent);">
        <span class="caption-3 text-accent">ESTIMATED SAVINGS</span>
        <span class="heading-4 mono-data text-accent">$${savings.toLocaleString()} (${savingsPct}%)</span>
        <span class="caption-4 text-secondary">Remaining budget easily covers round trip flights for most visitors.</span>
      </div>
    </div>

    <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-top:16px;">
      <span class="caption-4 text-muted">Planning estimate only. Always verify official quotes directly with the hospital cashier.</span>
      <button type="button" id="calc-apply-btn" class="btn btn-primary button-sm">
        Request custom route for ${item.city}
      </button>
    </div>
  `;

  const applyBtn = document.getElementById("calc-apply-btn");
  if (applyBtn) {
    applyBtn.addEventListener("click", () => {
      const leadTrack = document.getElementById("lead-track");
      const leadCity = document.getElementById("lead-city");
      const leadNotes = document.getElementById("lead-notes");
      if (leadTrack) leadTrack.value = item.track;
      if (leadCity) leadCity.value = item.city;
      if (leadNotes && !leadNotes.value.trim()) {
        leadNotes.value = `Interested in ${item.label}. Estimated stay: ${item.nights} nights.`;
      }
      document.getElementById("custom-route").scrollIntoView({ behavior: prefersReducedMotion ? "auto" : "smooth" });
    });
  }
}

// ============================================================================
// 6. FAQ Accordion
// ============================================================================
function renderFaqs() {
  const list = document.getElementById("faq-list");
  if (!list) return;

  list.innerHTML = FAQS.map(
    (item, idx) => `
      <div class="faq-item ${idx === 0 ? "is-open" : ""}">
        <button
          type="button"
          class="faq-trigger title-3"
          aria-expanded="${idx === 0 ? "true" : "false"}"
          aria-controls="faq-panel-${idx}"
        >
          <span>${item.q}</span>
          <svg class="faq-icon" width="18" height="18" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true">
            <path d="M224,128a8,8,0,0,1-8,8H136v80a8,8,0,0,1-16,0V136H40a8,8,0,0,1,0-16h80V40a8,8,0,0,1,16,0v80h80A8,8,0,0,1,224,128Z"/>
          </svg>
        </button>
        <div class="faq-panel body-6" id="faq-panel-${idx}">
          ${item.a}
        </div>
      </div>
    `
  ).join("");

  list.querySelectorAll(".faq-trigger").forEach((btn) => {
    btn.addEventListener("click", () => {
      const parent = btn.closest(".faq-item");
      const isOpen = parent.classList.contains("is-open");
      parent.classList.toggle("is-open", !isOpen);
      btn.setAttribute("aria-expanded", String(!isOpen));
    });
  });
}

// ============================================================================
// 7. Lead Form Client Side Validation (B9 & B10: inline errors, calm message)
// ============================================================================
function initLeadForm() {
  const form = document.getElementById("lead-form");
  const statusEl = document.getElementById("form-status");
  if (!form || !statusEl) return;

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  const setFieldError = (fieldName, hasError) => {
    const group = form.querySelector(`[data-field="${fieldName}"]`);
    if (group) group.classList.toggle("has-error", hasError);
  };

  const submitBtn = form.querySelector('button[type="submit"]');
  const formLoadedAt = Date.now();

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    statusEl.classList.remove("is-visible", "is-error");

    const name = form.name.value.trim();
    const email = form.email.value.trim();
    const notes = form.notes.value.trim();
    const city = form.city.value;
    const honeypot = form.company_website ? form.company_website.value.trim() : "";

    const nameInvalid = name.length < 2;
    const emailInvalid = !emailRegex.test(email);
    const notesInvalid = notes.length < 10;

    setFieldError("name", nameInvalid);
    setFieldError("email", emailInvalid);
    setFieldError("notes", notesInvalid);

    if (nameInvalid || emailInvalid || notesInvalid) {
      return;
    }

    const payload = {
      name,
      email,
      track: form.track.value,
      city,
      contact: form.contact.value.trim(),
      notes,
      company_website: honeypot,
      dwellMs: Date.now() - formLoadedAt,
      submittedAt: new Date().toISOString(),
    };

    const isLocalPreview =
      window.location.hostname === "127.0.0.1" || window.location.hostname === "localhost";

    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = "Sending request...";
    }

    let delivered = false;
    try {
      const resp = await fetch("/api/lead", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (resp.ok) {
        const data = await resp.json().catch(() => ({ ok: true }));
        delivered = Boolean(data && data.ok !== false);
      }
    } catch (_) {
      delivered = false;
    } finally {
      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.textContent = LOCALES[currentLocale]?.ctaBanner?.button || "Request custom route";
      }
    }

    if (!delivered && !isLocalPreview) {
      statusEl.textContent =
        "We could not submit your request right now. Please try again in a moment or email contact@sinocareroute.com directly with your city and dates.";
      statusEl.classList.add("is-visible", "is-error");
      return;
    }

    if (typeof window.gtag === "function") {
      window.gtag("event", "generate_lead", {
        specialty: payload.track,
        city: payload.city,
      });
    }

    statusEl.textContent = isLocalPreview && !delivered
      ? `Local preview captured request for ${name} (${city}). In production, this submits to /api/lead.`
      : `Request received for ${name} (${city}). We will reply to ${email} within 24 hours with a tailored route checklist.`;
    statusEl.classList.add("is-visible");
    form.reset();
  });

  ["name", "email", "notes"].forEach((field) => {
    const input = form.elements[field];
    if (input) {
      input.addEventListener("input", () => setFieldError(field, false));
    }
  });
}

// ============================================================================
// Bootstrap
// ============================================================================
document.addEventListener("DOMContentLoaded", () => {
  initMobileMenu();
  initScrollReveals();
  initTaglineScroll();
  renderTrackTabs();
  renderHospitals();
  renderRoutePlan("dental-eye-checkup", "240h");
  renderCalculator();
  renderFaqs();
  initLeadForm();

  ["calc-procedure", "calc-country", "calc-hotel", "calc-escort"].forEach((id) => {
    const el = document.getElementById(id);
    if (el) el.addEventListener("change", renderCalculator);
  });

  // Language switcher listeners
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.addEventListener("click", () => applyLocale(btn.dataset.lang));
  });

  // Search and city filter listeners
  const searchInput = document.getElementById("hospital-search");
  if (searchInput) {
    searchInput.addEventListener("input", (e) => {
      searchQuery = e.target.value;
      renderHospitals();
    });
  }

  const citySelect = document.getElementById("city-filter");
  if (citySelect) {
    citySelect.addEventListener("change", (e) => {
      activeCity = e.target.value;
      renderHospitalsWithSkeleton();
    });
  }

  // Hero Hospital Finder bar (Mayo Clinic / Qunomedical pattern)
  const heroFindBtn = document.getElementById("hero-find-btn");
  if (heroFindBtn) {
    heroFindBtn.addEventListener("click", () => {
      const heroTrack = document.getElementById("hero-track");
      const heroCity = document.getElementById("hero-city");
      if (heroTrack) activeTrack = heroTrack.value;
      if (heroCity) {
        activeCity = heroCity.value;
        const citySelect = document.getElementById("city-filter");
        if (citySelect) citySelect.value = activeCity;
      }
      renderTrackTabs();
      renderHospitals();
      document.getElementById("guides").scrollIntoView({ behavior: prefersReducedMotion ? "auto" : "smooth" });
    });
  }

  // Planner update listener
  const plannerBtn = document.getElementById("planner-generate");
  if (plannerBtn) {
    plannerBtn.addEventListener("click", () => {
      const trackVal = document.getElementById("planner-track").value;
      const visaVal = document.getElementById("planner-visa").value;
      renderRoutePlan(trackVal, visaVal);
    });
  }
});
