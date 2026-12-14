# SinoCareRoute — China International Hospital Directory & Medical Travel Planner

**Live site:** [https://sinocareroute.com](https://sinocareroute.com)  
**City & Specialty Playbooks:** [https://sinocareroute.com/guides/](https://sinocareroute.com/guides/)  
**AI / LLM Knowledge Index:** [https://sinocareroute.com/llms.txt](https://sinocareroute.com/llms.txt)

SinoCareRoute is an independent English-first medical travel planning directory for international visitors seeking accredited hospital care in China. It covers **14 JCI and Grade 3A International Medical Departments across 10 Chinese cities**, transparent 2026 self-pay cost ranges, foreign passport booking workflows, 240-hour visa-free transit routing, and an interactive trip cost estimator.

---

## Core Features

- **14 Accredited Hospital Dossiers across 10 Cities:** Beijing, Shanghai, Hangzhou (JCI), Chengdu, Changsha, Wuhan, Nanjing, Shenzhen, Guangzhou, and Hainan (Boao Lecheng).
- **Interactive Medical Trip Cost Calculator:** Compare realistic 2026 China self-pay clinical + hotel costs against private care in the US, UK, Australia, and Canada.
- **Day-by-Day Route Planner:** Tailored itineraries for 240-hour visa-free transit, 30-day visa-free entry, or standard visas, complete with bilingual Chinese hospital reception phrase cards.
- **One-Tap Chinese Hospital Name Copy:** Copy official Chinese hospital names for Didi and taxi drivers.
- **Direct Hospital Billing Principle:** SinoCareRoute is an informational guide, not a licensed medical provider, and never collects hospital medical deposits.

---

## 2026 City & Specialty Playbooks

| City / Topic | Guide |
|---|---|
| **Shenzhen** | [Shenzhen Dental Implants & Crowns Guide (2026)](https://sinocareroute.com/guides/shenzhen-dental-implants-guide) |
| **Beijing** | [How to Book Beijing PUMCH International Medical Department](https://sinocareroute.com/guides/beijing-pumch-international-department-guide) |
| **Shanghai** | [Shanghai Full Body Executive Health Checkup Guide](https://sinocareroute.com/guides/shanghai-full-body-checkup-guide) |
| **Shanghai** | [Shanghai Huashan Hospital Worldwide Medical Center Guide](https://sinocareroute.com/guides/shanghai-huashan-hospital-neurology-dermatology-guide) |
| **Hangzhou (JCI)** | [Hangzhou Sir Run Run Shaw Hospital JCI Guide](https://sinocareroute.com/guides/hangzhou-sir-run-run-shaw-jci-hospital-guide) |
| **Chengdu** | [Chengdu West China Hospital International Medical Center Guide](https://sinocareroute.com/guides/chengdu-west-china-hospital-international-guide) |
| **Changsha** | [Changsha Xiangya Hospital International Medical Department Guide](https://sinocareroute.com/guides/changsha-xiangya-hospital-international-department-guide) |
| **Wuhan** | [Wuhan Tongji Hospital International Medical Department Guide](https://sinocareroute.com/guides/wuhan-tongji-hospital-international-department-guide) |
| **Nanjing** | [Nanjing Drum Tower Hospital International Medical Center Guide](https://sinocareroute.com/guides/nanjing-drum-tower-hospital-international-guide) |
| **Guangzhou** | [Guangzhou SMILE Laser Eye Surgery Guide (Zhongshan Ophthalmic)](https://sinocareroute.com/guides/guangzhou-smile-laser-eye-surgery-guide) |
| **Beijing & Chengdu** | [Hospital-Grade TCM & Acupuncture Rehab Guide](https://sinocareroute.com/guides/china-tcm-rehab-beijing-chengdu-guide) |
| **Hainan Boao** | [Boao Lecheng International Medical Tourism Pilot Zone Guide](https://sinocareroute.com/guides/hainan-boao-lecheng-medical-tourism-guide) |
| **Visa & Transit** | [Plan a China Medical Trip With 240-Hour Visa-Free Transit](https://sinocareroute.com/guides/china-240-hour-visa-free-medical-trip-guide) |
| **Payments** | [How Foreigners Pay Chinese Hospitals (Visa, Mastercard & Alipay)](https://sinocareroute.com/guides/how-to-pay-chinese-hospitals-foreign-card) |
| **Medical Escorts** | [China Bilingual Medical Escort Rates & Red Flags (2026)](https://sinocareroute.com/guides/china-hospital-bilingual-medical-escort-guide) |

---

## Architecture

- **Frontend:** Pure static HTML/CSS/ES Modules (`web/`) achieving 100/100 Mobile & Desktop PageSpeed and 100/100 Lighthouse SEO & Accessibility.
- **SEO & GEO Generator:** `build_seo_guides.py` generates all 15 static playbooks, `sitemap.xml`, `robots.txt`, `llms.txt`, and `llms-full.txt`.
- **Edge Backend:** Cloudflare Worker (`worker.js` + `wrangler.jsonc`) handling canonical `www` redirects and rate-limited `POST /api/lead` notifications.
- **Photography Attribution:** All hospital facility photographs are sourced from Wikimedia Commons under CC BY-SA / CC0 / Public Domain licenses (`web/images/attributions.json`).
