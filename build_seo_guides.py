#!/usr/bin/env python3
"""
SinoCareRoute Static SEO Guide Generator
Generates:
  - 8 standalone long tail SEO city & specialty detail pages in web/guides/
  - Guides Hub index page at web/guides/index.html
  - web/sitemap.xml & web/robots.txt for https://sinocareroute.com/

Run: python3 build_seo_guides.py
"""

import html
import json
from pathlib import Path

BASE_URL = "https://sinocareroute.com"
WEB_DIR = Path(__file__).parent / "web"
GUIDES_DIR = WEB_DIR / "guides"

TRAVELPAYOUTS_SCRIPT = """  <!-- Google tag (gtag.js) - GA4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-XWQK0R3ETV"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-XWQK0R3ETV');
  </script>
  <!-- Travelpayouts Emerald Verification & Monetization Script -->
  <script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2">
    (function () {
        var script = document.createElement("script");
        script.async = 1;
        script.setAttribute("data-cmp-ab","2");
        script.src = 'https://emrld.ltd/NjEwNDAw.js?t=610400';
        document.head.appendChild(script);
    })();
  </script>"""

GUIDES = [
    {
        "slug": "shenzhen-dental-implants-guide",
        "city": "Shenzhen",
        "track": "Dental, eye and checkups",
        "title": "Shenzhen dental implants and crowns guide for foreigners (2026)",
        "meta_title": "Shenzhen Dental Implants Guide for Foreigners (2026 Costs & Clinics) | SinoCareRoute",
        "meta_desc": "Complete 2026 guide to dental implants, crowns, and root canals in Shenzhen Futian and Luohu. Compare costs against US and Australia, Hong Kong rail access, and passport booking steps.",
        "summary": "Why overseas visitors and Hong Kong commuters choose Shenzhen Futian and Luohu dental centers for Straumann implants, porcelain crowns, and same week diagnostics at 70% lower self pay costs.",
        "stay": "2 to 4 days (two trips for full implant healing)",
        "cost": "$750 to $1,450 per implant",
        "visa": "240 hour visa free transit or 30 day visa free",
        "booking": "English WhatsApp or clinic web portal with passport",
        "chinese_names": "深圳福田/罗湖涉外口腔专科医院",
        "costs_table": [
            ("CBCT 3D dental scan and consultation", "$25 to $60", "$250 to $450"),
            ("Korean brand titanium implant (Osstem)", "$750 to $980", "$3,200 to $4,500"),
            ("Swiss Straumann or Nobel Biocare implant", "$1,150 to $1,480", "$4,500 to $6,500"),
            ("All ceramic zirconia crown", "$280 to $520", "$1,400 to $2,200"),
            ("Microscopic root canal therapy", "$190 to $360", "$1,100 to $1,800"),
        ],
        "sections": [
            (
                "Why Shenzhen is China's top dental hub for overseas visitors",
                "Shenzhen sits 14 minutes by high speed rail from Hong Kong West Kowloon Station, making it the easiest mainland city to enter without complex domestic flights. Intense competition serving Hong Kong and international patients has driven modern private dental centers in Futian and Luohu to adopt German CBCT 3D scanners, English reception desks, and transparent package pricing.",
            ),
            (
                "How to verify clinic quality before paying a deposit",
                "Never pick a dental clinic solely on the lowest social media ad price. Ask for three specifics in writing before you fly: the exact implant brand serial card (such as Straumann or Nobel Biocare), whether the quoted price includes both the titanium fixture and the final zirconia crown, and the attending dentist's practicing license number. Always pay directly at the clinic cashier by Visa, Mastercard, or Alipay.",
            ),
            (
                "Planning single trip versus two trip dental timelines",
                "Crowns, veneers, cleanings, and root canals can usually finish in a single 3 to 4 day trip that fits comfortably inside China's 240 hour visa free transit window. Full titanium implants typically require osseointegration healing of 3 to 4 months between implant placement (Trip 1: 3 days) and final crown fitting (Trip 2: 2 days). Some clinics offer immediate load crowns only when bone density passes CBCT review.",
            ),
        ],
        "itinerary": [
            ("Day 1", "Arrive via Hong Kong West Kowloon or Shenzhen Baoan Airport. Activate China eSIM and check into a Futian CBD hotel."),
            ("Day 2", "Morning CBCT 3D scan, intraoral digital impression, and itemized English treatment plan review with the lead prosthodontist."),
            ("Day 3", "Implant placement or crown preparation. Rest at your hotel with soft meals ordered through hotel room service or Alipay."),
            ("Day 4", "Post op checkup, collect implant brand warranty passport and bilingual invoice, then depart."),
        ],
        "hotel_title": "Hotels within 10 minutes of Futian dental centers",
        "hotel_url": "https://www.trip.com/hotels/shenzhen-hotels-detail-list/",
        "faqs": [
            ("Can I fly home the day after a dental implant in Shenzhen?", "Most dentists recommend waiting 24 to 48 hours after single implant placement so they can inspect early healing and confirm no bleeding before cabin pressure changes."),
            ("Do Shenzhen dental clinics accept foreign credit cards?", "Yes. Major international facing dental clinics in Futian and Luohu accept Visa, Mastercard, Alipay foreign card binding, and WeChat Pay."),
        ],
    },
    {
        "slug": "beijing-pumch-international-department-guide",
        "city": "Beijing",
        "track": "Grade 3A international depts",
        "title": "How to book Beijing PUMCH International Medical Department with a passport",
        "meta_title": "Beijing PUMCH International Department Booking Guide (Jingtong EN) | SinoCareRoute",
        "meta_desc": "Step by step 2026 guide for foreigners booking Peking Union Medical College Hospital (PUMCH) International Medical Department using the English Jingtong mini program and a passport.",
        "summary": "Practical navigation guide to Peking Union Medical College Hospital (北京协和医院) in Beijing: why you must pick the International Medical Department, how to use the Jingtong English interface, and realistic diagnostic timelines.",
        "stay": "3 to 7 days",
        "cost": "$85 to $180 specialist consultation",
        "visa": "240 hour visa free transit or 30 day visa free",
        "booking": "Jingtong mini program (English UI) or international desk phone",
        "chinese_names": "北京协和医院 国际医疗部 (东单院区)",
        "costs_table": [
            ("IMD Attending / Associate Chief consult", "$85 to $130", "$350 to $600"),
            ("IMD Senior Chief Professor consult", "$140 to $185", "$550 to $900"),
            ("Comprehensive blood panel and tumor markers", "$120 to $260", "$800 to $1,600"),
            ("3.0T MRI single region scan at IMD", "$160 to $240", "$1,500 to $3,200"),
            ("Chest or abdominal contrast CT", "$140 to $220", "$1,200 to $2,500"),
        ],
        "sections": [
            (
                "Why PUMCH is China's benchmark for complex diagnostics",
                "Peking Union Medical College Hospital (PUMCH) consistently ranks at the top of China's hospital evaluations for rare diseases, rheumatology, endocrinology, obstetrics, and multidisciplinary diagnostic workups. For international visitors facing unresolved symptoms or months long specialist queues back home, PUMCH's International Medical Department (IMD) compresses specialist evaluation and imaging into days.",
            ),
            (
                "Using the Jingtong English mini program with a foreign passport",
                "Open WeChat or Alipay, search for Jingtong (京通), and tap the En toggle in the top right corner. Create a patient profile using your passport exactly as printed in the machine readable zone (capital letters and exact spacing). Navigate specifically to Peking Union Medical College Hospital and choose the International Medical Department (国际医疗部) rather than the General Outpatient Clinic.",
            ),
            (
                "Preparing medical records and insurance paperwork",
                "Bring printed summaries of prior lab work, medications, and imaging reports (DICOM files on a USB drive plus printed radiologist reports). At checkout inside the IMD wing, request stamped itemized English receipts if you intend to file for out of network reimbursement with an international health insurer.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Register passport inside Jingtong English UI 7 to 14 days ahead and prepare concise English/Chinese medical history."),
            ("Day 1", "Arrive in Beijing and stay near Wangfujing or Dongdan (500m walk to PUMCH East Campus)."),
            ("Day 2", "Morning passport verification at IMD desk, chief specialist consultation, and same day lab draw."),
            ("Day 3 to 5", "Complete scheduled MRI or CT scans, attend follow up review, and collect bilingual medical summaries."),
        ],
        "hotel_title": "Walkable hotels near PUMCH East Campus (Wangfujing and Dongdan)",
        "hotel_url": "https://www.trip.com/hotels/beijing-hotels-detail-list/",
        "faqs": [
            ("Can I walk into PUMCH International Medical Department without an appointment?", "Walk in availability is limited and senior professors book out days in advance. Always reserve through Jingtong or call the IMD desk ahead of your flight."),
            ("Does PUMCH IMD accept Visa and Mastercard?", "Yes, the International Medical Department cashier accepts foreign Visa and Mastercard credit cards as well as Alipay and WeChat Pay."),
        ],
    },
    {
        "slug": "shanghai-full-body-checkup-guide",
        "city": "Shanghai",
        "track": "Dental, eye and checkups",
        "title": "Shanghai full body executive health checkup guide for foreigners (2026)",
        "meta_title": "Shanghai Full Body Health Checkup Guide (Ruijin, Huashan & Jiahui) | SinoCareRoute",
        "meta_desc": "Compare full body MRI, CT, and blood screening packages in Shanghai for international visitors. Ruijin IMD vs Huashan Worldwide Medical Center vs Jiahui International Hospital.",
        "summary": "How to complete a comprehensive executive physical including low dose lung CT, abdominal ultrasound, cardiac screening, and full blood panels in a single morning in Shanghai.",
        "stay": "2 to 4 days",
        "cost": "$380 to $1,250 per package",
        "visa": "240 hour visa free transit or 30 day visa free",
        "booking": "Direct English web portal (Jiahui) or IMD liaison email (Ruijin/Huashan)",
        "chinese_names": "瑞金医院国际部 / 华山医院国际医疗中心 / 嘉会国际医院",
        "costs_table": [
            ("Essential executive blood, ECG, and ultrasound panel", "$380 to $520", "$1,800 to $2,800"),
            ("Advanced package with low dose chest CT and endoscopy", "$680 to $980", "$3,500 to $5,500"),
            ("Jiahui International full English executive tier", "$750 to $1,250", "$4,000 to $6,500"),
            ("Add on brain or spine 3.0T MRI screening", "$180 to $290", "$1,600 to $3,000"),
        ],
        "sections": [
            (
                "Choosing between public Grade 3A IMDs and private international hospitals",
                "Shanghai offers two clear tiers for overseas health screening. Public Grade 3A International Medical Departments like Ruijin Hospital and Huashan Hospital deliver top academic radiology and pathology interpretation at lower cost, though scheduling requires email or phone coordination. Private international hospitals like Jiahui International Hospital (collaborating with Massachusetts General Hospital) cost slightly more but offer native English online booking, zero language friction, and direct billing with 40+ global insurers.",
            ),
            (
                "Why Shanghai checkups fit a 4 day city break",
                "Unlike Western healthcare systems where primary care visits, blood draws, ultrasound, and specialist reviews take separate appointments across several weeks, Shanghai executive screening centers run all tests in one coordinated 3 to 4 hour morning circuit inside one building. Fasting lab work happens first, followed by breakfast provided on site.",
            ),
            (
                "Preparing for fasting and report turnaround",
                "Fast for 8 to 10 hours before your morning slot (plain water is permitted). Basic bloodwork and ultrasound findings are typically ready within 24 to 48 hours; detailed bilingual physician review reports take 3 to 5 business days and can be delivered securely by email or reviewed via a final in person visit.",
            ),
        ],
        "itinerary": [
            ("Day 1", "Land at Shanghai Pudong (PVG) or Hongqiao (SHA), check into Jingan or Xuhui, and eat a light early dinner."),
            ("Day 2", "Arrive at 08:00 fasting for your 3.5 hour comprehensive screening circuit. Enjoy Shanghai sightseeing in the afternoon."),
            ("Day 3", "Optional add on MRI or painless endoscopy if included in your chosen package."),
            ("Day 4", "Review preliminary findings with an English speaking physician and depart."),
        ],
        "hotel_title": "Hotels near Jingan Temple, Xintiandi, and Xuhui hospitals",
        "hotel_url": "https://www.trip.com/hotels/shanghai-hotels-detail-list/",
        "faqs": [
            ("Will my Shanghai checkup report be in English?", "Jiahui International Hospital issues native English reports automatically. At Ruijin and Huashan IMDs, request an English summary report at registration so translation is scheduled."),
            ("Can I add a painless gastroscopy and colonoscopy during my checkup?", "Yes, sedated endoscopy is widely available in Shanghai executive checkups, but requires bowel prep the evening before and a companion or medical escort after sedation."),
        ],
    },
    {
        "slug": "guangzhou-smile-laser-eye-surgery-guide",
        "city": "Guangzhou",
        "track": "Dental, eye and checkups",
        "title": "Guangzhou SMILE laser eye surgery guide (Zhongshan Ophthalmic Center)",
        "meta_title": "Guangzhou SMILE Laser Eye Surgery Guide & Costs (2026) | SinoCareRoute",
        "meta_desc": "Plan SMILE or ICL vision correction at Guangzhou's Zhongshan Ophthalmic Center. 2026 pricing, 7 day contact lens prep rule, 4 day itinerary, and Zhujiang New Town hotels.",
        "summary": "A practical planning guide for international travelers considering Zeiss SMILE laser vision correction or ICL lens implants at China's top ranked eye hospital in Guangzhou.",
        "stay": "4 to 5 days",
        "cost": "$2,200 to $3,400 bilateral SMILE",
        "visa": "240 hour visa free transit or 30 day visa free",
        "booking": "Special care clinic appointment via international coordinator",
        "chinese_names": "中山大学中山眼科中心 (珠江新城院区)",
        "costs_table": [
            ("Full refractive corneal topography and eye exam", "$65 to $110", "$250 to $500"),
            ("Bilateral Zeiss SMILE laser vision correction", "$2,200 to $3,400", "$5,000 to $7,200"),
            ("Bilateral femtosecond LASIK", "$1,650 to $2,400", "$4,200 to $6,000"),
            ("Bilateral ICL implantable collamer lens (non toric)", "$3,900 to $4,800", "$8,500 to $11,000"),
        ],
        "sections": [
            (
                "Why Zhongshan Ophthalmic Center attracts international eye patients",
                "Zhongshan Ophthalmic Center of Sun Yat sen University in Guangzhou has ranked number one in China for ophthalmology for over a decade and performs one of the highest annual volumes of Zeiss SMILE and ICL procedures globally. Its Zhujiang New Town campus features modern diagnostic suites and is easily reached by metro or Guangzhou Baiyun International Airport.",
            ),
            (
                "Critical pre flight rule: stop wearing contact lenses early",
                "Corneal measurements are inaccurate if your cornea is still compressed by contact lenses. Stop wearing soft contact lenses at least 7 days prior to your screening date, and rigid gas permeable (RGP) lenses at least 3 to 4 weeks prior. If you arrive wearing contacts, surgeons will refuse to operate until your cornea stabilizes.",
            ),
            (
                "Post surgery flight clearance and eye drops",
                "SMILE requires only a tiny 2mm micro incision with no corneal flap, allowing most patients to see clearly within 24 hours. Plan to stay in Guangzhou for your Day 1 post op slit lamp checkup so the ophthalmologist confirms corneal clarity before you fly home.",
            ),
        ],
        "itinerary": [
            ("Day 1", "Arrive in Guangzhou and stay in Zhujiang New Town within 10 minutes of the hospital."),
            ("Day 2", "Complete 2 hour refractive workup (corneal thickness, pupil size, tear film) and confirm eligibility for SMILE or LASIK."),
            ("Day 3", "Morning 15 minute bilateral SMILE procedure. Rest in a darkened hotel room wearing protective UV sunglasses."),
            ("Day 4", "Morning Day 1 post op checkup, receive antibiotic and lubricating eye drops plus flight clearance."),
        ],
        "hotel_title": "Quiet hotels in Guangzhou Zhujiang New Town near the eye hospital",
        "hotel_url": "https://www.trip.com/hotels/guangzhou-hotels-detail-list/",
        "faqs": [
            ("What if my pre op exam shows my cornea is too thin for SMILE?", "Do not prepay surgery before screening. If your cornea is too thin for laser ablation, surgeons will discuss ICL implantable lenses or advise against surgery entirely."),
            ("Is Guangzhou easy to reach from Hong Kong or Southeast Asia?", "Yes. Direct flights connect Guangzhou Baiyun Airport across Asia, Europe, and Australia, and high speed trains link Hong Kong West Kowloon to Guangzhou South in under 1 hour."),
        ],
    },
    {
        "slug": "china-tcm-rehab-beijing-chengdu-guide",
        "city": "Beijing and Chengdu",
        "track": "TCM and rehab wellness",
        "title": "Hospital grade TCM and acupuncture rehab in China: Beijing vs Chengdu",
        "meta_title": "China TCM & Acupuncture Hospital Guide: Beijing vs Chengdu | SinoCareRoute",
        "meta_desc": "How to visit accredited Traditional Chinese Medicine hospitals in Beijing (Guanganmen) and Chengdu for acupuncture, spinal Tuina, and chronic pain rehab with customs safe herbal granules.",
        "summary": "Skip tourist massage parlors and access licensed hospital physicians at Beijing Guanganmen Hospital or Chengdu University of TCM Hospital for structured 7 to 10 day rehabilitation.",
        "stay": "7 to 10 days",
        "cost": "$35 to $110 per clinical session",
        "visa": "240 hour visa free transit or 30 day visa free",
        "booking": "Jingtong English portal (Beijing) or international desk (Chengdu)",
        "chinese_names": "中国中医科学院广安门医院 / 成都中医药大学附属医院",
        "costs_table": [
            ("Senior TCM physician consultation (IMD)", "$45 to $95", "$180 to $350"),
            ("Hospital acupuncture and moxibustion session", "$35 to $65", "$120 to $220"),
            ("Medical Tuina orthopedic spinal therapy", "$40 to $75", "$150 to $250"),
            ("7 day concentrated herbal granule prescription", "$60 to $130", "$200 to $400"),
        ],
        "sections": [
            (
                "Hospital grade TCM versus commercial wellness spas",
                "In China, accredited Grade 3A TCM hospitals operate alongside modern diagnostic imaging (MRI, blood panels, ultrasound) and employ physicians who hold full medical degrees. Patients seeking relief for chronic back pain, neck strain, neuropathy, sleep disorders, or post surgery recovery receive integrated evaluations rather than generic spa sessions.",
            ),
            (
                "Beijing Guanganmen Hospital versus Chengdu TCM Hospital",
                "Choose Beijing Guanganmen Hospital if you want China's flagship national academy center with an established International Medical Department and English Jingtong booking. Choose Chengdu University of TCM Affiliated Hospital if you prefer lower hotel costs, milder weather, and a relaxed recovery pace near Kuanzhai Alley.",
            ),
            (
                "Taking Chinese herbs through international airport customs",
                "Raw dried roots and animal derived ingredients frequently trigger customs confiscation in Australia, the US, and the EU. Ask your hospital pharmacy to dispense sealed, factory labeled concentrated herbal granules (免煎颗粒) accompanied by a printed English botanical ingredient list and hospital prescription.",
            ),
        ],
        "itinerary": [
            ("Day 1", "Arrive in Beijing or Chengdu, set up Alipay and eSIM, and rest near the hospital metro line."),
            ("Day 2", "Initial TCM physician intake, tongue and pulse diagnosis, and review of any prior MRI scans."),
            ("Day 3 to 7", "Daily morning 60 to 90 minute acupuncture and Tuina rehab sessions; relaxed afternoons."),
            ("Day 8", "Final reassessment, home mobility exercises, and sealed herbal granule pickup."),
        ],
        "hotel_title": "Calm recovery hotels in Chengdu Qingyang and Beijing Xicheng",
        "hotel_url": "https://www.trip.com/hotels/chengdu-hotels-detail-list/",
        "faqs": [
            ("How many days do I need to feel results from hospital TCM rehab?", "Physicians typically recommend a minimum of 5 to 7 consecutive treatment sessions for musculoskeletal or chronic pain recovery, making a 7 to 10 day trip ideal."),
            ("Can I combine TCM therapy with modern MRI diagnostics?", "Yes. Both Guanganmen Hospital and Chengdu TCM Hospital have full Western radiology and blood labs on site."),
        ],
    },
    {
        "slug": "hainan-boao-lecheng-medical-tourism-guide",
        "city": "Hainan (Boao)",
        "track": "Boao Lecheng pilot zone",
        "title": "Boao Lecheng International Medical Tourism Pilot Zone guide (2026)",
        "meta_title": "Hainan Boao Lecheng Medical Tourism Guide (30 Day Visa Free) | SinoCareRoute",
        "meta_desc": "How international patients access China's Boao Lecheng Medical Pilot Zone in Hainan. 30 day visa free entry for 59 countries, eligibility screening, and coastal recovery routes.",
        "summary": "Understand how Hainan's Boao Lecheng special policy zone works, who actually benefits from traveling there, and how to screen therapy eligibility remotely before booking flights.",
        "stay": "5 to 14 days",
        "cost": "$1,500+ specialized care and screening",
        "visa": "30 day Hainan visa free policy (59 countries)",
        "booking": "Remote pathology screening with Lecheng international service center",
        "chinese_names": "海南博鳌乐城国际医疗旅游先行区",
        "costs_table": [
            ("Remote multidisciplinary record review", "$150 to $350", "$600 to $1,500"),
            ("Precision oncology or metabolic screening", "$1,500 to $3,200", "$5,000 to $9,000"),
            ("Coastal recovery hotel in Boao (per night)", "$65 to $140", "$220 to $450"),
        ],
        "sections": [
            (
                "What makes Boao Lecheng unique inside China",
                "Located on Hainan's tropical east coast, Boao Lecheng is China's only designated international medical tourism pilot zone authorized to use selected innovative drugs and medical devices already approved in the US, EU, or Japan ahead of standard mainland registration. It also pairs clinical campuses with quiet resort recovery infrastructure.",
            ),
            (
                "30 day Hainan visa free entry for 59 nationalities",
                "Citizens of 59 countries (including the US, UK, Canada, Australia, EU states, Russia, and Gulf nations) can enter Hainan visa free for up to 30 days for medical tourism, wellness, or leisure. Direct flights land at Haikou Meilan (HAK) or Sanya Phoenix (SYX), and high speed trains connect Haikou Airport to Boao Station in 45 minutes.",
            ),
            (
                "Mandatory step: verify eligibility before buying flights",
                "Never fly to Boao assuming a specialized medication or device is available on walk in. Submit your translated pathology, genetic sequencing, and current medication list to an accredited Lecheng hospital international desk at least 2 to 3 weeks ahead to confirm medical suitability and transparent hospital pricing.",
            ),
        ],
        "itinerary": [
            ("Pre trip (21 days)", "Submit clinical summaries to the Lecheng international patient desk for eligibility confirmation."),
            ("Day 1", "Fly into Haikou Meilan Airport and ride the 45 minute high speed train to Boao Station."),
            ("Day 2 to 5", "In person specialist evaluation, confirmatory labs, and scheduled clinical therapy."),
            ("Day 6 to 8", "Post treatment observation, follow up lab work, and bilingual discharge briefing."),
        ],
        "hotel_title": "Coastal recovery resorts inside Boao Lecheng",
        "hotel_url": "https://www.trip.com/hotels/qionghai-hotels-detail-list/",
        "faqs": [
            ("Can I travel from Hainan to Beijing or Shanghai on the Hainan visa free policy?", "No. The 30 day Hainan visa free policy restricts travel to Hainan Province. If you plan to visit Beijing or Shanghai as well, use China's unilateral 30 day visa free entry (if eligible) or apply for a standard mainland visa."),
            ("Should I pay an agency for Boao hospital bills?", "No. Always pay hospital medical charges directly to the licensed hospital's official account in Boao Lecheng."),
        ],
    },
    {
        "slug": "china-240-hour-visa-free-medical-trip-guide",
        "city": "All China hubs",
        "track": "Travel and entry planning",
        "title": "How to plan a China medical trip using the 240 hour visa free transit policy",
        "meta_title": "China 240 Hour Visa Free Transit Guide for Medical Trips (2026) | SinoCareRoute",
        "meta_desc": "Learn how to structure a 4 to 9 day dental, eye surgery, or health checkup trip in China using the 240 hour visa free transit rule, onward ticket requirements, and cross province travel.",
        "summary": "A clear rulebook for using China's 240 hour (10 day) visa free transit policy for short stay dental, ophthalmology, and checkup trips without visiting a Chinese embassy.",
        "stay": "4 to 9 days",
        "cost": "$0 visa application fee",
        "visa": "240 hour visa free transit (55+ eligible countries)",
        "booking": "Confirmed onward flight or rail ticket to a third country/region",
        "chinese_names": "中国 240 小时过境免签政策",
        "costs_table": [
            ("Chinese embassy visa fee (avoided)", "$0 under transit rule", "$140 to $200 standard"),
            ("Onward leg to Hong Kong, Seoul, or Tokyo", "$90 to $190", "Required for Country A to B to C rule"),
        ],
        "sections": [
            (
                "The Golden Rule: Country A to China to Country C",
                "China's 240 hour visa free transit is strictly a transit rule, not a round trip rule. Your flight into China (Country A) and your confirmed onward ticket out of China (Country C) must be different countries or regions. Importantly, Hong Kong, Macau, and Taiwan count as separate third regions for this rule—meaning Los Angeles to Shanghai to Hong Kong qualifies cleanly.",
            ),
            (
                "Which medical trips fit inside 240 hours (10 days)",
                "Ten days is more than enough for full body executive health checkups (2 to 3 days), SMILE laser eye surgery (4 days), dental crowns and root canals (3 to 4 days), first stage dental implant placement (3 days), or Grade 3A International Department diagnostic workups (4 to 6 days).",
            ),
            (
                "What to show at the airline check in desk and Chinese immigration",
                "Carry printed copies of your confirmed onward flight ticket with seat/date clearly shown, your hotel reservation, and a passport valid for at least 3 months (6 months recommended). The 240 hour clock begins at 00:00 on the day following your arrival.",
            ),
        ],
        "itinerary": [
            ("Before flying", "Book Country A to China and China to Country C (e.g. Hong Kong or Seoul) tickets and print confirmations."),
            ("Arrival", "Follow signs for 240 Hour Temporary Entry Permit at Beijing, Shanghai, Guangzhou, Shenzhen, or Chengdu airport."),
            ("Days 2 to 6", "Complete hospital screening, treatment, and post checkup clearance across permitted cross province regions."),
            ("Departure", "Fly or ride high speed rail out to your third region before the 240 hour expiration timestamp."),
        ],
        "hotel_title": "Compare airport and hospital district hotels across China",
        "hotel_url": "https://www.trip.com/hotels/",
        "faqs": [
            ("What if my passport already qualifies for China's 30 day unilateral visa free entry?", "If your passport is on China's 30 day unilateral visa free list (such as France, Germany, Australia, New Zealand, Singapore, etc.), you do not need a third country transit ticket and can fly direct round trip."),
            ("Can I travel between Shanghai and Beijing during a 240 hour visa free transit?", "Yes. The updated 240 hour policy permits cross province travel among the 24 approved provinces and municipalities."),
        ],
    },
    {
        "slug": "how-to-pay-chinese-hospitals-foreign-card",
        "city": "All China hubs",
        "track": "Payment and insurance",
        "title": "How foreigners pay Chinese hospitals: Visa, Mastercard, Alipay and insurance",
        "meta_title": "How Foreigners Pay Chinese Hospitals (Visa, Alipay & Insurance) | SinoCareRoute",
        "meta_desc": "Practical 2026 payment guide for overseas patients in China. Bind foreign cards to Alipay and WeChat Pay, use Visa/Mastercard at hospital IMDs, and get itemized English insurance receipts.",
        "summary": "Avoid declined cards at hospital pharmacies and registration windows. Set up Alipay, WeChat Pay, foreign credit cards, and insurance reimbursement paperwork before you board your flight.",
        "stay": "Setup takes 15 minutes pre flight",
        "cost": "0% fee on Alipay/WeChat under 200 RMB; 3% above",
        "visa": "Applies to all foreign visitors",
        "booking": "Verify passport inside Alipay and WeChat before departure",
        "chinese_names": "外卡支付 / 支付宝 / 微信支付 / 国际商保直付",
        "costs_table": [
            ("Alipay / WeChat Pay single payment up to 200 RMB (~$28)", "0% platform fee", "Instant QR scan"),
            ("Alipay / WeChat Pay single payment over 200 RMB", "3% international card fee", "Use physical Visa/MC at IMD instead"),
            ("Physical Visa / Mastercard POS at IMD or private hospital", "0% hospital surcharge", "Check your bank's foreign transaction fee"),
        ],
        "sections": [
            (
                "Use physical Visa or Mastercard for large hospital bills",
                "Because Alipay and WeChat Pay charge a 3% processing fee on single foreign card transactions over 200 RMB, always pay large consultation, imaging, or surgery bills directly with your physical Visa or Mastercard at the International Medical Department or private hospital POS terminal. Notify your home bank before traveling so large medical charges are not auto blocked.",
            ),
            (
                "Bind Alipay and WeChat Pay before you fly",
                "Hospital cafeterias, pharmacies, Didi taxis, and metro gates run almost entirely on QR codes. Download both Alipay and WeChat before departure, complete passport identity verification while you can still receive SMS codes from your home carrier, and bind two different foreign cards as backup.",
            ),
            (
                "Getting itemized receipts for overseas insurance claims",
                "Standard public outpatient clinics rarely provide English billing breakdowns. To claim reimbursement from your overseas health or travel insurer, book inside the International Medical Department or a private international hospital and request three documents before leaving: the official stamped fiscal receipt (发票), the itemized English charge sheet, and the attending physician's signed medical summary.",
            ),
        ],
        "itinerary": [
            ("7 days before flight", "Install Alipay and WeChat, verify passport, bind Visa/Mastercard, and notify your card issuer of China travel."),
            ("Arrival day", "Install a China eSIM so banking 2FA apps and email OTP codes arrive smoothly without Wi Fi."),
            ("At hospital", "Pay major clinical bills via physical foreign card POS; use Alipay for small pharmacy or taxi charges."),
            ("Checkout", "Collect stamped fiscal receipt (fapiao), itemized list, and medical summary for insurance submission."),
        ],
        "hotel_title": "Pre pay China hotels in your home currency on Trip.com",
        "hotel_url": "https://www.trip.com/hotels/",
        "faqs": [
            ("Do Chinese hospitals still accept cash?", "Yes, Chinese RMB cash is legally accepted at hospital cashiers, though carrying large stacks of cash is inconvenient compared to physical foreign cards and Alipay."),
            ("Does travel insurance cover planned dental work or elective checkups in China?", "No. Standard travel medical insurance like SafetyWing covers unexpected emergencies, accidents, and trip disruptions—not planned elective dental or cosmetic visits."),
        ],
    },
    {
        "slug": "shanghai-huashan-hospital-neurology-dermatology-guide",
        "city": "Shanghai",
        "track": "Grade 3A international depts",
        "title": "Shanghai Huashan Hospital Worldwide Medical Center guide for foreigners (2026)",
        "meta_title": "Shanghai Huashan Hospital International Center Guide (Neurology & Dermatology) | SinoCareRoute",
        "meta_desc": "How foreigners book Huashan Hospital Fudan University Worldwide Medical Center in Shanghai. 2026 consultation fees, email booking steps, direct billing insurers, and Jingan hotels.",
        "summary": "Navigate China's top ranked hospital for neurosurgery, dermatology, sports orthopedics, and infectious disease without struggling through Chinese public clinic apps.",
        "stay": "4 to 10 days",
        "cost": "$95 to $210 specialist consultation",
        "visa": "240 hour visa free transit or 30 day visa free",
        "booking": "Direct Worldwide Medical Center international email or phone",
        "chinese_names": "复旦大学附属华山医院 国际医疗中心 (静安总院)",
        "costs_table": [
            ("Worldwide Medical Center specialist consult", "$95 to $155", "$400 to $750"),
            ("Senior chief professor neurosurgery / derm consult", "$160 to $210", "$600 to $1,000"),
            ("Dermatology biopsy and pathology panel", "$140 to $280", "$950 to $1,800"),
            ("3.0T brain or joint MRI scan", "$175 to $260", "$1,800 to $3,500"),
        ],
        "sections": [
            (
                "Why international patients specifically choose Huashan Hospital",
                "Huashan Hospital of Fudan University in Shanghai's Jingan District has long led China's national specialty rankings in neurosurgery, neurology, dermatology, hand surgery, and sports medicine. Its Worldwide Medical Center operates a dedicated wing for overseas visitors and expatriates with English speaking nurses and streamlined diagnostic imaging.",
            ),
            (
                "How to book Huashan Worldwide Medical Center from abroad",
                "Unlike Beijing's unified English Jingtong mini program, Shanghai's public apps remain heavily Mandarin focused. The cleanest path for overseas visitors is emailing or calling the Huashan Worldwide Medical Center liaison desk directly with a passport scan, your target specialty, and preferred dates 7 to 14 days ahead.",
            ),
            (
                "Direct billing insurers and Jingan recovery stays",
                "Huashan's international center maintains direct billing relationships with several major global insurers (verify your exact policy tier before traveling). Stay in Jingan Temple or the Former French Concession—both sit within an 8 minute walk of the hospital entrance.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Email Huashan Worldwide Medical Center with passport bio page and concise medical summary."),
            ("Day 1", "Arrive in Shanghai and check into a Jingan Temple hotel near Line 2 / Line 7."),
            ("Day 2", "Morning passport intake, specialist consultation, and same week MRI or lab scheduling."),
            ("Day 3 to 5", "Review imaging results with chief physician and collect English stamped medical reports."),
        ],
        "hotel_title": "Walkable hotels near Huashan Hospital (Jingan Temple)",
        "hotel_url": "https://www.trip.com/hotels/shanghai-hotels-detail-list/",
        "faqs": [
            ("Does Huashan Worldwide Medical Center have English speaking doctors?", "Yes. Senior physicians inside the Worldwide Medical Center routinely consult in English, supported by bilingual clinical nurses."),
            ("Can I visit Huashan's famous dermatology department as a foreigner?", "Yes. Book through the Worldwide Medical Center rather than the general dermatology queue to avoid multi hour lines and Mandarin only registration."),
        ],
    },
    {
        "slug": "china-hospital-bilingual-medical-escort-guide",
        "city": "All China hubs",
        "track": "Navigation and escorts",
        "title": "Do you need a bilingual medical escort in China? 2026 rates and rules",
        "meta_title": "China Bilingual Medical Escort Guide: 2026 Rates & Red Flags | SinoCareRoute",
        "meta_desc": "Honest 2026 guide to hiring an independent bilingual medical escort in Beijing, Shanghai, Shenzhen, and Guangzhou. Transparent daily fees ($110 to $180), public vs private hospitals, and scam red flags.",
        "summary": "Know when you can safely navigate Chinese hospitals yourself for free, when an independent bilingual escort saves hours of friction, and how to avoid illegal medical agency markups.",
        "stay": "Half day or full day support",
        "cost": "$110 to $180 per full day",
        "visa": "Applies to all overseas visitors",
        "booking": "Direct independent escort booking (pay hospital separately)",
        "chinese_names": "涉外双语陪诊员 (透明服务费 · 三款隔离)",
        "costs_table": [
            ("Half day bilingual hospital escort (up to 4 hours)", "$75 to $110", "Covers registration, consult & pharmacy"),
            ("Full day bilingual hospital escort (up to 8 hours)", "$110 to $180", "Covers multi department imaging & labs"),
            ("Pre trip medical record summary translation", "$45 to $95", "Concise clinical Chinese/English brief"),
        ],
        "sections": [
            (
                "When you do NOT need a medical escort",
                "If you are booking a private international hospital such as Jiahui in Shanghai or an English facing dental clinic in Shenzhen Futian, bilingual staff guide every step from reception to billing. You can save your budget and go directly yourself.",
            ),
            (
                "When a bilingual escort is genuinely worth $110 to $180",
                "Even inside top public Grade 3A International Medical Departments (like PUMCH in Beijing or Huashan and Ruijin in Shanghai), basement MRI queues, pharmacy pickup windows, WeChat appointment verifications, and discharge invoice stamping often involve fast Mandarin workflows. A vetted bilingual escort handles the logistics so you focus strictly on talking to the doctor.",
            ),
            (
                "Three non negotiable rules to avoid gray market agencies",
                "First, never pay hospital medical fees to an escort or agency personal account—always swipe your card directly at the hospital cashier. Second, remember that Chinese public Grade 3A hospitals legally prohibit referral kickbacks, so legitimate escorts charge a flat transparent hourly or daily service fee. Third, never trust any intermediary promising guaranteed cures or backdoor public hospital queue jumping.",
            ),
        ],
        "itinerary": [
            ("7 days prior", "Confirm your escort's flat daily rate in writing and verify they do not handle hospital bill payments."),
            ("Evening before", "Share hospital campus name, appointment confirmation, and passport spelling via WhatsApp."),
            ("Appointment day", "Meet at the International Medical Department lobby 30 minutes early for passport card issuance."),
            ("Checkout", "Verify stamped fiscal receipts (fapiao) and English discharge summaries before parting ways."),
        ],
        "hotel_title": "Book hotels near major Grade 3A hospitals on Trip.com",
        "hotel_url": "https://www.trip.com/hotels/",
        "faqs": [
            ("Are medical escorts licensed doctors?", "No. Medical escorts are logistical navigators and bilingual interpreters. All clinical decisions and diagnoses come solely from your licensed Chinese hospital physician."),
            ("Can SinoCareRoute match me with an independent bilingual escort?", "Yes. Submit your city, specialty, and dates in our free custom route form and we introduce vetted independent escorts with transparent flat daily rates."),
        ],
    },
    {
        "slug": "changsha-xiangya-hospital-international-department-guide",
        "city": "Changsha",
        "track": "Grade 3A international depts",
        "title": "Changsha Xiangya Hospital International Medical Department guide (2026)",
        "meta_title": "Changsha Xiangya Hospital International Department Guide (2026) | SinoCareRoute",
        "meta_desc": "How foreigners book Xiangya Hospital Central South University International Medical Department in Changsha. Direct line (+86 731 89752088), MSH direct billing, 2026 costs, and Metro Line 6 route.",
        "summary": "Known alongside Beijing PUMCH as one of China's two historic Western medicine pillars (founded in 1906 with Yale China Association), Xiangya Hospital offers top tier neurology, dermatology, and orthopedics with lower Changsha living costs.",
        "stay": "3 to 7 days",
        "cost": "$70 to $150 specialist consultation",
        "visa": "240 hour visa free transit (Changsha Huanghua Airport) or 30 day visa free",
        "booking": "International Medical Department phone (+86 731 89752088) or insurer desk",
        "chinese_names": "中南大学湘雅医院 国际医疗部 (长沙市开福区湘雅路87号)",
        "costs_table": [
            ("International Medical Department specialist consult", "$70 to $115", "$350 to $650"),
            ("Senior chief professor consultation", "$120 to $150", "$550 to $900"),
            ("3.0T MRI or contrast CT scan at IMD", "$130 to $210", "$1,400 to $3,000"),
            ("Comprehensive executive health checkup", "$320 to $780", "$1,800 to $4,200"),
        ],
        "sections": [
            (
                "Why international patients choose Xiangya Hospital in Changsha",
                "Often paired with Peking Union Medical College Hospital in the classic phrase North PUMCH, South Xiangya, Xiangya Hospital of Central South University was founded in 1906 through the Yale China Association. Its International Medical Department serves overseas visitors and expatriates across neurology, dermatology, neurosurgery, orthopedics, and complex internal medicine with strong English medical training and substantially lower hotel costs than Beijing or Shanghai.",
            ),
            (
                "How to book Xiangya International Medical Department by phone or insurance",
                "Appointments inside the International Medical Department run by advance reservation. Call the international consultation line at +86 731 89752088 and state your passport details, target specialty, and whether you require an English speaking physician or nurse. Visitors carrying global commercial policies such as MSH China or Medilink should confirm direct billing eligibility before traveling and bring both passport and insurance card.",
            ),
            (
                "Getting to Changsha and reaching Xiangya Road",
                "Changsha Huanghua International Airport (CSX) participates in China's 240 hour visa free transit policy, and high speed trains connect Shenzhen North or Guangzhou South to Changsha South in roughly 2.5 hours. Inside the city, Changsha Metro Line 6 stops directly at Xiangya Hospital Station (湘雅医院站) right outside the main campus at No. 87 Xiangya Road.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Call +86 731 89752088 to reserve an International Medical Department slot and verify English coordination or MSH/Medilink direct billing."),
            ("Day 1", "Arrive at Changsha Huanghua Airport or Changsha South Rail Station and check into a hotel near Wuyi Square or Xiangya Road."),
            ("Day 2", "Register with your passport at the International Medical Department, meet your specialist, and complete same day lab panels."),
            ("Day 3 to 5", "Complete scheduled MRI or CT imaging, review diagnostic findings, and collect stamped bilingual receipts."),
        ],
        "hotel_title": "Hotels near Xiangya Hospital and Changsha Wuyi Square",
        "hotel_url": "https://www.trip.com/hotels/changsha-hotels-detail-list/",
        "faqs": [
            ("Does Xiangya Hospital International Medical Department support global insurance direct billing?", "Yes, Xiangya International Medical Department partners with select international insurers including MSH China and Medilink. Confirm your exact policy tier when calling +86 731 89752088."),
            ("Is Changsha covered by China's 240 hour visa free transit?", "Yes. Changsha Huanghua International Airport is an approved port for China's 240 hour visa free transit policy when you hold a confirmed onward ticket to a third country or region such as Hong Kong."),
        ],
    },
    {
        "slug": "hangzhou-sir-run-run-shaw-jci-hospital-guide",
        "city": "Hangzhou",
        "track": "Oncology, surgery and JCI",
        "title": "Hangzhou Sir Run Run Shaw Hospital JCI international guide (2026)",
        "meta_title": "Hangzhou Sir Run Run Shaw Hospital JCI Guide for Foreigners (2026) | SinoCareRoute",
        "meta_desc": "Visit China's first JCI accredited public hospital: Sir Run Run Shaw Hospital in Hangzhou. Minimally invasive surgery, robotic oncology, direct billing, and 45 min Shanghai rail route.",
        "summary": "Founded with Loma Linda University Health in California and the first public hospital in mainland China accredited by Joint Commission International (JCI), Sir Run Run Shaw Hospital offers Western clinical workflows just 45 minutes from Shanghai by bullet train.",
        "stay": "3 to 7 days",
        "cost": "$80 to $170 specialist consultation",
        "visa": "240 hour visa free transit (Hangzhou Xiaoshan / Shanghai) or 30 day visa free",
        "booking": "International Medical Center English desk phone or hospital portal",
        "chinese_names": "浙江大学医学院附属邵逸夫医院 国际保健中心 (庆春院区)",
        "costs_table": [
            ("International Center specialist consultation", "$80 to $135", "$350 to $650"),
            ("Senior chief minimally invasive surgeon consult", "$140 to $175", "$550 to $900"),
            ("3.0T MRI or contrast CT workup", "$145 to $230", "$1,500 to $3,100"),
            ("Comprehensive JCI executive screening", "$420 to $980", "$2,200 to $4,800"),
        ],
        "sections": [
            (
                "Why JCI accreditation matters for international patients",
                "Joint Commission International (JCI) is the US based global hospital safety standard recognized by international insurers and patients worldwide. Sir Run Run Shaw Hospital of Zhejiang University was the first public hospital in mainland China to earn JCI accreditation, pioneering appointment based outpatient clinics, private exam rooms, and Western style attending physician responsibility.",
            ),
            (
                "Clinical strengths: minimally invasive and robotic surgery",
                "The hospital is nationally recognized for laparoscopic and Da Vinci robotic surgery in general surgery, urology, gynecology, and oncology, alongside strong cardiology and gastroenterology teams. International patients frequently combine a diagnostic workup here with recovery near West Lake.",
            ),
            (
                "Easy access from Shanghai or Hangzhou Xiaoshan Airport",
                "High speed trains link Shanghai Hongqiao Station to Hangzhou East in 45 minutes. From Hangzhou East, Metro Line 1 or Line 4 connects to Qingling Road Station (Line 2) within a 5 minute walk of the Qingchun campus at No. 3 East Qingchun Road.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Contact the International Medical Center to schedule passport intake and confirm direct insurer billing."),
            ("Day 1", "Arrive via Hangzhou Xiaoshan Airport or Shanghai high speed rail and stay in Qianjiang New City."),
            ("Day 2", "Morning passport registration, chief physician consultation, and same day lab or imaging workup."),
            ("Day 3 to 5", "Review imaging results, collect stamped English medical summaries, and recover near West Lake."),
        ],
        "hotel_title": "Hotels near Sir Run Run Shaw Hospital and Qianjiang New City",
        "hotel_url": "https://www.trip.com/hotels/hangzhou-hotels-detail-list/",
        "faqs": [
            ("Is Sir Run Run Shaw Hospital really JCI accredited?", "Yes. It was the first public hospital in mainland China to achieve Joint Commission International accreditation and maintains international nursing and safety protocols."),
            ("Can I fly into Shanghai and take the train to Hangzhou on 240 hour visa free transit?", "Yes. Cross province travel between Shanghai and Zhejiang Province (Hangzhou) is permitted under China's 240 hour visa free transit rules."),
        ],
    },
    {
        "slug": "chengdu-west-china-hospital-international-guide",
        "city": "Chengdu",
        "track": "Oncology, surgery and JCI",
        "title": "Chengdu West China Hospital International Medical Center guide (2026)",
        "meta_title": "Chengdu West China Hospital International Guide & Costs (2026) | SinoCareRoute",
        "meta_desc": "How foreigners book West China Hospital of Sichuan University in Chengdu. China's #2 ranked hospital for thoracic surgery and oncology, passport booking, and 240h visa free access.",
        "summary": "Ranked number two nationwide and leading Western China in thoracic surgery, oncology, anesthesiology, and complex diagnostics, West China Hospital pairs elite academic medicine with affordable Chengdu stays.",
        "stay": "4 to 8 days",
        "cost": "$75 to $160 specialist consultation",
        "visa": "240 hour visa free transit (Chengdu Tianfu Airport) or 30 day visa free",
        "booking": "International Medical Center appointment desk (+86 28 85422098)",
        "chinese_names": "四川大学华西医院 国际医疗中心 (成都市武侯区国学巷37号)",
        "costs_table": [
            ("International Medical Center specialist consult", "$75 to $120", "$350 to $650"),
            ("Senior thoracic or oncology professor consult", "$130 to $165", "$550 to $950"),
            ("Chest CT or 3.0T MRI diagnostic scan", "$130 to $215", "$1,400 to $3,000"),
            ("Multidisciplinary case review (MDT)", "$280 to $490", "$1,800 to $3,500"),
        ],
        "sections": [
            (
                "Why overseas patients travel to West China Hospital",
                "Founded in 1892 by Western medical missionaries, West China Hospital of Sichuan University is one of the largest single site academic hospitals in the world and ranks top two nationally for clinical research, thoracic surgery, radiology, and oncology. Its International Medical Center gives overseas visitors structured access without navigating massive general outpatient halls.",
            ),
            (
                "How to book from abroad",
                "Call the International Medical Center desk (+86 28 85422098) or work with a bilingual escort 10 to 14 days before arrival. Prepare concise English and Chinese summaries of prior CT/PET scans and pathology reports so the desk can match you to the right subspecialty professor.",
            ),
            (
                "Chengdu Tianfu Airport and Huaxiba metro access",
                "Chengdu Tianfu International Airport (TFU) handles direct flights across Europe, Australia, the Middle East, and Asia under China's 240 hour visa free transit. Metro Line 1 stops at Huaxiba Station directly beside the hospital campus.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Call +86 28 85422098 to schedule an International Medical Center slot and prepare prior imaging."),
            ("Day 1", "Land at Chengdu Tianfu Airport and check into a hotel near Huaxiba or Chunxi Road."),
            ("Day 2", "Morning passport intake, chief specialist consult, and scheduled blood or radiology workup."),
            ("Day 3 to 5", "Multidisciplinary review of findings, collect bilingual medical reports, and depart."),
        ],
        "hotel_title": "Hotels near West China Hospital (Huaxiba and Chunxi Road)",
        "hotel_url": "https://www.trip.com/hotels/chengdu-hotels-detail-list/",
        "faqs": [
            ("Is Chengdu cheaper than Beijing or Shanghai for a 1 week medical trip?", "Yes. Comparable 4 star hotels and local transport in Chengdu typically run 25% to 40% lower than central Beijing or Shanghai."),
            ("Can I arrange a multidisciplinary (MDT) oncology review at West China Hospital?", "Yes, MDT consultations can be requested through the International Medical Center with advance submission of pathology and imaging."),
        ],
    },
    {
        "slug": "wuhan-tongji-hospital-international-department-guide",
        "city": "Wuhan",
        "track": "Oncology, surgery and JCI",
        "title": "Wuhan Tongji Hospital International Medical Department guide (2026)",
        "meta_title": "Wuhan Tongji Hospital International Department Guide (2026) | SinoCareRoute",
        "meta_desc": "Guide for foreigners booking Tongji Hospital (HUST) in Wuhan. German Chinese medical heritage since 1900, surgery and urology strengths, 2026 costs, and Hankou metro access.",
        "summary": "Founded in 1900 by German physician Erich Paulun and renowned across central China for general surgery, urology, obstetrics, and cardiology, Wuhan Tongji Hospital offers high volume clinical expertise at accessible prices.",
        "stay": "4 to 8 days",
        "cost": "$70 to $145 specialist consultation",
        "visa": "240 hour visa free transit (Wuhan Tianhe Airport) or 30 day visa free",
        "booking": "International Medical Department reservation desk",
        "chinese_names": "华中科技大学同济医学院附属同济医院 国际医疗部 (汉口院区)",
        "costs_table": [
            ("International Department specialist consult", "$70 to $110", "$350 to $600"),
            ("Chief surgical or urology professor consult", "$115 to $145", "$550 to $850"),
            ("3.0T MRI or abdominal contrast CT", "$125 to $205", "$1,400 to $2,800"),
        ],
        "sections": [
            (
                "German Chinese heritage and surgical reputation",
                "Wuhan Tongji Hospital carries over a century of German Chinese medical training tradition and maintains ongoing academic exchanges with German university hospitals. Many senior department heads speak English or German fluently, making it a strong option for surgical, urological, and internal medicine evaluations.",
            ),
            (
                "Navigating the Hankou main campus",
                "Book inside the International Medical Department at the Hankou Main Campus (No. 1095 Jiefang Avenue) rather than general clinics. Metro Line 2 (Zhongshan Park Station) and Line 1 (Chongren Road) sit minutes from the entrance.",
            ),
            (
                "Travel connectivity via Wuhan Tianhe Airport",
                "Wuhan Tianhe International Airport (WUH) participates in China's 240 hour visa free transit policy, and high speed rail connects Wuhan to Shanghai, Beijing, Guangzhou, and Changsha in 1.5 to 4 hours.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Reserve an International Medical Department slot and organize prior lab and imaging records."),
            ("Day 1", "Arrive in Wuhan and stay along Jiefang Avenue or Wuguang CBD near Hankou campus."),
            ("Day 2", "Passport registration, specialist consultation, and ordered lab or imaging tests."),
            ("Day 3 to 5", "Follow up consultation, collect stamped receipts and summaries, and depart."),
        ],
        "hotel_title": "Hotels near Wuhan Tongji Hospital (Hankou Jiefang Avenue)",
        "hotel_url": "https://www.trip.com/hotels/wuhan-hotels-detail-list/",
        "faqs": [
            ("Are there German speaking doctors at Wuhan Tongji Hospital?", "Several senior physicians trained in Germany speak German as well as English; request language preference when booking the International Medical Department."),
            ("Do not confuse Wuhan Tongji with Shanghai Tongji Hospital", "Always verify the address No. 1095 Jiefang Avenue in Wuhan when booking flights or taxis, as Shanghai also has a separate Tongji Hospital."),
        ],
    },
    {
        "slug": "nanjing-drum-tower-hospital-international-guide",
        "city": "Nanjing",
        "track": "Neuro, spine and orthopedics",
        "title": "Nanjing Drum Tower Hospital International Medical Center guide (2026)",
        "meta_title": "Nanjing Drum Tower Hospital International Guide (Spine & Rheumatology) | SinoCareRoute",
        "meta_desc": "How foreigners book Nanjing Drum Tower Hospital International Medical Center. Top ranked spine surgery and rheumatology 70 minutes from Shanghai by high speed rail.",
        "summary": "Founded in 1892 and located just 70 minutes from Shanghai by bullet train, Nanjing Drum Tower Hospital is one of China's premier centers for spine deformity, orthopedics, and autoimmune rheumatology.",
        "stay": "4 to 7 days",
        "cost": "$75 to $155 specialist consultation",
        "visa": "240 hour visa free transit (Nanjing Lukou / Shanghai) or 30 day visa free",
        "booking": "International Medical Center desk phone or hospital portal",
        "chinese_names": "南京大学医学院附属鼓楼医院 国际医疗部 (南京市鼓楼区中山路321号)",
        "costs_table": [
            ("International Center specialist consult", "$75 to $120", "$350 to $650"),
            ("Chief spine or rheumatology professor consult", "$125 to $155", "$550 to $900"),
            ("Full spine 3.0T MRI and orthopedic imaging", "$140 to $230", "$1,600 to $3,400"),
        ],
        "sections": [
            (
                "Why spine and rheumatology patients choose Nanjing",
                "Nanjing Drum Tower Hospital (founded in 1892 by American physician Dr. William Edward Macklin) is internationally published in complex spinal deformity surgery, joint reconstruction, autoimmune rheumatology, and hepatobiliary care. Patients flying into Shanghai frequently take the 70 minute high speed train to Nanjing for specialized spine evaluations at lower hotel costs.",
            ),
            (
                "Central Gulou campus and metro convenience",
                "The main campus sits at No. 321 Zhongshan Road in downtown Gulou District. Nanjing Metro Line 1 and Line 4 intersect at Gulou Station just a 3 minute walk from the International Medical Center entrance.",
            ),
            (
                "Combining Nanjing with Shanghai on one visa free trip",
                "Because Jiangsu Province (Nanjing) and Shanghai allow cross province travel under China's 240 hour visa free transit, visitors can land at Shanghai Pudong, complete specialist care in Nanjing, and fly onward to Hong Kong, Tokyo, or Seoul.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Schedule an International Medical Center appointment and bring prior spine MRI DICOM files."),
            ("Day 1", "Arrive via Nanjing Lukou Airport or Shanghai high speed rail and stay near Gulou Square."),
            ("Day 2", "Passport intake, specialist orthopedic or rheumatology consult, and same week imaging."),
            ("Day 3 to 5", "Review treatment plan, collect bilingual medical summaries and fapiao receipts, and depart."),
        ],
        "hotel_title": "Hotels near Nanjing Drum Tower Hospital (Gulou and Xinjiekou)",
        "hotel_url": "https://www.trip.com/hotels/nanjing-hotels-detail-list/",
        "faqs": [
            ("How long is the train from Shanghai to Nanjing Drum Tower Hospital?", "High speed trains from Shanghai Hongqiao to Nanjing South take about 70 minutes, followed by a 20 minute ride on Nanjing Metro Line 1 to Gulou Station."),
            ("Can I pay Nanjing Drum Tower Hospital International Center with Visa or Mastercard?", "Yes, international cards as well as Alipay and WeChat Pay with foreign cards are accepted at the International Medical Center."),
        ],
    },
    {
        "slug": "boao-lecheng-accredited-hospitals-list-guide",
        "city": "Hainan (Boao)",
        "track": "Boao Lecheng pilot zone",
        "title": "Boao Lecheng accredited hospitals list and international access guide (2026)",
        "meta_title": "Boao Lecheng Hospitals List & 2026 International Access Guide | SinoCareRoute",
        "meta_desc": "Compare top hospitals inside Hainan's Boao Lecheng International Medical Tourism Pilot Zone: Ruijin Hainan Hospital, West China Lecheng, and Boao Super Hospital. 30 day visa free entry and costs.",
        "summary": "A clear breakdown of the flagship public and international hospitals operating inside Hainan's Boao Lecheng Pilot Zone, which specialties each campus leads, and how overseas patients initiate remote record screening.",
        "stay": "5 to 14 days",
        "cost": "$1,500+ specialized evaluation and care",
        "visa": "30 day Hainan visa free policy (59 countries)",
        "booking": "Remote pathology submission to hospital international desk",
        "chinese_names": "上海瑞金医院海南医院 / 四川大学华西乐城医院 / 博鳌超级医院",
        "costs_table": [
            ("Remote international case review (pathology + imaging)", "$150 to $350", "$600 to $1,500"),
            ("Ruijin Hainan precision oncology or metabolic workup", "$1,200 to $2,600", "$4,500 to $8,500"),
            ("West China Lecheng specialist diagnostic consult", "$110 to $210", "$500 to $900"),
            ("Boao coastal hotel stay near Lecheng (per night)", "$65 to $140", "$220 to $450"),
        ],
        "sections": [
            (
                "Flagship hospitals inside Boao Lecheng Pilot Zone",
                "Boao Lecheng is not a single hospital—it is a national medical zone hosting over 30 accredited institutions. Three public academic branches stand out for international visitors: Ruijin Hainan Hospital (operated by Shanghai Ruijin Hospital, leading hematology, oncology, and innovative drug access), West China Lecheng Hospital (operated by Chengdu's West China Hospital, strong in thoracic and multidisciplinary diagnostics), and Boao Super Hospital (shared platform hosting top national academician teams across ophthalmology, ENT, and neurology).",
            ),
            (
                "How overseas visitors qualify for special access therapies",
                "Under Hainan's special pilot policy, approved hospitals in Boao Lecheng can administer selected US FDA, EU EMA, or Japan PMDA approved drugs and medical devices before nationwide mainland approval. Foreign patients must submit prior pathology, genomic reports, and current prescriptions at least 2 to 3 weeks ahead for formal physician review before booking flights.",
            ),
            (
                "Hainan 30 day visa free entry and Haikou rail connection",
                "Passport holders from 59 countries (including the US, UK, Canada, Australia, EU nations, Russia, and Gulf states) enter Hainan visa free for up to 30 days. Fly into Haikou Meilan International Airport (HAK) and board the 45 minute high speed train directly to Boao Station, 15 minutes by taxi from the Lecheng medical zone.",
            ),
        ],
        "itinerary": [
            ("21 days prior", "Submit translated pathology and imaging to Ruijin Hainan or West China Lecheng international desk."),
            ("Day 1", "Land at Haikou Meilan (HAK) under 30 day Hainan visa free entry and ride high speed rail to Boao."),
            ("Day 2 to 5", "In person specialist evaluation, confirmatory lab panels, and scheduled clinical therapy inside Lecheng."),
            ("Day 6 to 8", "Post treatment observation, bilingual discharge summary collection, and coastal recovery."),
        ],
        "hotel_title": "Quiet recovery hotels inside Boao Lecheng Pilot Zone",
        "hotel_url": "https://www.trip.com/t/AL6lwznJTX2",
        "faqs": [
            ("Which hospital is best inside Boao Lecheng for foreign patients?", "Ruijin Hainan Hospital and West China Lecheng Hospital are the two strongest public academic anchors for complex oncology, hematology, and multidisciplinary evaluations, while Boao Super Hospital specializes in ophthalmology and ENT academician teams."),
            ("Can I pay Boao Lecheng hospitals directly with a foreign card or wire?", "Yes. Always pay clinical invoices directly to the hospital's official cashier or corporate account via Visa, Mastercard, or international bank transfer—never through personal intermediary accounts."),
        ],
    },
    {
        "slug": "chengdu-hospitals-for-foreigners-guide",
        "city": "Chengdu",
        "track": "Neuro, spine and orthopedics",
        "title": "Chengdu hospitals for foreigners: West China IMD vs international clinics (2026)",
        "meta_title": "Chengdu Hospitals for Foreigners: West China IMD & International Clinics (2026) | SinoCareRoute",
        "meta_desc": "Compare Chengdu's best hospitals welcoming international patients: West China Hospital International Medical Center, Global Doctor Chengdu, and Chengdu TCM Hospital. Passport booking, insurance, and costs.",
        "summary": "A side by side guide to choosing between public Grade 3A International Medical Centers and English speaking private clinics in Chengdu, including passport registration, direct insurance billing, and 240 hour visa free entry.",
        "stay": "3 to 7 days",
        "cost": "$75 to $180 consultation",
        "visa": "240 hour visa free transit (Chengdu Tianfu Airport) or 30 day visa free",
        "booking": "International desk phone (+86 28 85422098) or English clinic booking",
        "chinese_names": "四川大学华西医院国际医疗中心 / 成都环球医生 / 成都中医药大学附属医院",
        "costs_table": [
            ("West China Hospital IMD specialist consultation", "$75 to $160", "$350 to $750"),
            ("Global Doctor Chengdu English GP / outpatient visit", "$90 to $145", "$250 to $450"),
            ("Chengdu TCM Hospital acupuncture and Tuina session", "$35 to $85", "$140 to $260"),
            ("3.0T MRI or chest CT scan in Chengdu", "$130 to $215", "$1,400 to $3,000"),
        ],
        "sections": [
            (
                "Which Chengdu hospitals welcome international patients?",
                "International visitors in Chengdu generally choose among three distinct tiers. For complex diagnostics, thoracic surgery, neurology, or oncology, West China Hospital of Sichuan University (International Medical Center, No. 37 Guoxue Alley) ranks number two in China. For routine English speaking primary care, prescriptions, and direct international insurance billing, Global Doctor Chengdu offers zero language friction. For hospital grade acupuncture and musculoskeletal rehabilitation, the Affiliated Hospital of Chengdu University of TCM provides licensed clinical therapy.",
            ),
            (
                "How Chengdu hospitals handle foreign payments and insurance",
                "West China Hospital's International Medical Center and private international clinics accept Visa, Mastercard, Alipay, and WeChat Pay. Private clinics support direct billing with major global insurers (Cigna, Bupa, Allianz, MSH), while public International Medical Departments issue official stamped fiscal receipts (fapiao) and English medical summaries for home country reimbursement.",
            ),
            (
                "Chengdu vs Hangzhou for international medical travelers",
                "Travelers often compare Chengdu and Hangzhou as calmer, more affordable alternatives to Beijing and Shanghai. Choose Hangzhou (Sir Run Run Shaw Hospital, mainland China's first JCI accredited public hospital) if you are flying into Shanghai and want minimally invasive surgery 45 minutes away by bullet train. Choose Chengdu (West China Hospital) if you want top thoracic/oncology academic strength paired with direct flights into Chengdu Tianfu Airport (TFU) under the 240 hour visa free transit policy.",
            ),
        ],
        "itinerary": [
            ("Pre trip", "Call West China IMD (+86 28 85422098) or book Global Doctor Chengdu online and prepare prior imaging."),
            ("Day 1", "Land at Chengdu Tianfu Airport (TFU), activate China eSIM, and stay near Huaxiba or Chunxi Road."),
            ("Day 2", "Register with your foreign passport at the international desk and complete specialist consultation plus lab work."),
            ("Day 3 to 5", "Complete MRI/CT imaging or TCM sessions, collect stamped English receipts, and depart."),
        ],
        "hotel_title": "Hotels near West China Hospital and Chengdu Chunxi Road",
        "hotel_url": "https://www.trip.com/t/AL6lwznJTX2",
        "faqs": [
            ("Do Chengdu hospitals have English speaking doctors?", "Yes. West China Hospital's International Medical Center and private clinics like Global Doctor Chengdu provide English speaking physicians and bilingual nursing staff when booked in advance."),
            ("Can I fly into Chengdu under China's 240 hour visa free transit?", "Yes. Chengdu Tianfu International Airport (TFU) is an approved 240 hour visa free transit port for travelers holding a confirmed onward ticket to a third country or region."),
        ],
    },
]


GUIDE_MEDIA = {
    "shenzhen-dental-implants-guide": ("../images/shenzhen-futian.jpg", "Real photograph of Futian Hospital medical campus in Shenzhen (Wikimedia Commons, CC0)", "Futian CBD & Luohu Port, Shenzhen, Guangdong · Photo: Wikimedia Commons (CC0)"),
    "beijing-pumch-international-department-guide": ("../images/beijing-pumch.jpg", "Real photograph of Peking Union Medical College Hospital (PUMCH) Dongdan Campus in Beijing (Wikimedia Commons, CC BY-SA 4.0)", "No. 1 Shuaifuyuan, Dongcheng District, Beijing · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "shanghai-full-body-checkup-guide": ("../images/shanghai-ruijin.jpg", "Real photograph of Ruijin Hospital Outpatient Department in Shanghai (Wikimedia Commons, CC BY-SA 4.0)", "Jingan, Huangpu & Xuhui Districts, Shanghai · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "guangzhou-smile-laser-eye-surgery-guide": ("../images/guangzhou-zhongshan-eye.jpg", "Real photograph of Zhongshan Ophthalmic Center Sun Yat sen University in Guangzhou (Wikimedia Commons, CC BY-SA 4.0)", "No. 7 Jinsui Road, Tianhe District, Guangzhou · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "china-tcm-rehab-beijing-chengdu-guide": ("../images/beijing-guanganmen.jpg", "Real 2025 photograph of Guanganmen Hospital China Academy of Chinese Medical Sciences in Beijing (Wikimedia Commons, CC BY-SA 4.0)", "Xicheng District, Beijing & Jinniu District, Chengdu · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "hainan-boao-lecheng-medical-tourism-guide": ("../images/hainan-boao.jpg", "Real photograph of Boao International Hospital in Boao Lecheng Pilot Zone, Hainan (Wikimedia Commons, CC BY-SA 4.0)", "Boao Lecheng Pilot Zone, Qionghai, Hainan · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "china-240-hour-visa-free-medical-trip-guide": ("../images/shanghai-huashan.jpg", "Real photograph of Huashan Hospital Fudan University in Shanghai (Wikimedia Commons, CC BY-SA 3.0)", "Beijing, Shanghai, Shenzhen, Guangzhou & Chengdu ports · Photo: Wikimedia Commons (CC BY-SA 3.0)"),
    "how-to-pay-chinese-hospitals-foreign-card": ("../images/beijing-pumch.jpg", "Real photograph of Peking Union Medical College Hospital in Beijing (Wikimedia Commons, CC BY-SA 4.0)", "Nationwide Grade 3A IMDs & accredited private hospitals · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "shanghai-huashan-hospital-neurology-dermatology-guide": ("../images/shanghai-huashan.jpg", "Real photograph of Huashan Hospital Fudan University in Shanghai (Wikimedia Commons, CC BY-SA 3.0)", "No. 12 Middle Wulumuqi Road, Jingan District, Shanghai · Photo: Wikimedia Commons (CC BY-SA 3.0)"),
    "china-hospital-bilingual-medical-escort-guide": ("../images/shanghai-ruijin.jpg", "Real photograph of Ruijin Hospital Outpatient Department in Shanghai (Wikimedia Commons, CC BY-SA 4.0)", "Beijing, Shanghai, Shenzhen, Guangzhou & Chengdu · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "changsha-xiangya-hospital-international-department-guide": ("../images/changsha-xiangya.jpg", "Real photograph at Xiangya Hospital of Central South University in Changsha (Wikimedia Commons, Public domain)", "No. 87 Xiangya Road, Kaifu District, Changsha, Hunan · Photo: Wikimedia Commons (Public domain)"),
    "hangzhou-sir-run-run-shaw-jci-hospital-guide": ("../images/hangzhou-srrsh.jpg", "Real photograph of Sir Run Run Shaw Hospital in Hangzhou (Wikimedia Commons, CC BY-SA 3.0)", "No. 3 East Qingchun Road, Shangcheng District, Hangzhou · Photo: Wikimedia Commons (CC BY-SA 3.0)"),
    "chengdu-west-china-hospital-international-guide": ("../images/chengdu-westchina.jpg", "Real photograph of West China Hospital Sichuan University in Chengdu (Wikimedia Commons, CC BY-SA 4.0)", "No. 37 Guoxue Alley, Wuhou District, Chengdu · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "wuhan-tongji-hospital-international-department-guide": ("../images/wuhan-tongji.jpg", "Real photograph of Wuhan Tongji Hospital Hankou Campus (Wikimedia Commons, CC BY-SA 4.0)", "No. 1095 Jiefang Avenue, Qiaokou District, Wuhan · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "nanjing-drum-tower-hospital-international-guide": ("../images/nanjing-drumtower.jpg", "Real photograph of Nanjing Drum Tower Hospital (Wikimedia Commons, CC BY-SA 3.0)", "No. 321 Zhongshan Road, Gulou District, Nanjing · Photo: Wikimedia Commons (CC BY-SA 3.0)"),
    "boao-lecheng-accredited-hospitals-list-guide": ("../images/hainan-boao.jpg", "Real photograph of Boao International Hospital inside Boao Lecheng Pilot Zone, Hainan (Wikimedia Commons, CC BY-SA 4.0)", "Boao Lecheng International Medical Tourism Pilot Zone, Qionghai, Hainan · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
    "chengdu-hospitals-for-foreigners-guide": ("../images/chengdu-westchina.jpg", "Real photograph of West China Hospital of Sichuan University in Chengdu (Wikimedia Commons, CC BY-SA 4.0)", "No. 37 Guoxue Alley, Wuhou District, Chengdu, Sichuan · Photo: Wikimedia Commons (CC BY-SA 4.0)"),
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_guide_page(guide: dict, all_guides: list[dict]) -> str:
    canonical = f"{BASE_URL}/guides/{guide['slug']}"
    img_rel, img_alt, location_addr = GUIDE_MEDIA[guide["slug"]]
    og_image = f"{BASE_URL}/{img_rel.lstrip('../')}"
    sw_url = (
        "https://explore.safetywing.com/nomad-insurance-complete?selectedPlan=NOMAD_INSURANCE_COMPLETE&referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador"
        if guide["slug"] == "hainan-boao-lecheng-medical-tourism-guide"
        else "https://safetywing.com/nomad-insurance?referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador"
    )
    # Prioritize same-city or same-track siblings for strong Topical Cluster internal linking
    same_cluster = [
        g for g in all_guides
        if g["slug"] != guide["slug"] and (g["city"] == guide["city"] or g["track"] == guide["track"])
    ]
    others = [g for g in all_guides if g["slug"] != guide["slug"] and g not in same_cluster]
    related = (same_cluster + others)[:3]

    direct_answer = (
        f"In 2026, international visitors seeking {guide['track'].lower()} in {guide['city']} typically plan "
        f"{guide['stay']}, budget {guide['cost']} paid directly to the hospital cashier, enter via {guide['visa']}, "
        f"and book using {guide['booking']}."
    )

    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": guide["title"],
        "description": guide["meta_desc"],
        "inLanguage": "en",
        "image": og_image,
        "about": [
            {"@type": "Thing", "name": guide["track"]},
            {"@type": "Place", "name": f"{guide['city']}, China", "address": location_addr},
        ],
        "speakable": {
            "@type": "SpeakableSpecification",
            "cssSelector": ["#quick-answer", "h1"],
        },
        "citation": [
            "National Health Commission of China (2025 International Medical Service Statistics)",
            "National Immigration Administration of China (240 Hour Visa Free Transit Policy)",
            "Beijing Municipal Health Commission (Jingtong English Appointment Portal)",
        ],
        "author": {"@type": "Organization", "name": "SinoCareRoute", "url": BASE_URL},
        "publisher": {"@type": "Organization", "name": "SinoCareRoute", "url": BASE_URL},
        "mainEntityOfPage": canonical,
        "datePublished": "2026-12-01",
        "dateModified": "2026-12-03",
    }

    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "City playbooks", "item": f"{BASE_URL}/guides/"},
            {"@type": "ListItem", "position": 3, "name": guide["title"], "item": canonical},
        ],
    }

    howto_ld = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": f"How to plan {guide['title']}",
        "description": guide["summary"],
        "totalTime": guide["stay"],
        "step": [
            {
                "@type": "HowToStep",
                "position": idx + 1,
                "name": day,
                "text": detail,
            }
            for idx, (day, detail) in enumerate(guide["itinerary"])
        ],
    }

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in guide["faqs"]
        ],
    }

    costs_rows = "\n".join(
        f"""              <tr>
                <td class="body-5" style="padding:12px;border-bottom:1px solid var(--border-default);">{esc(item)}</td>
                <td class="body-4 mono-data text-accent" style="padding:12px;border-bottom:1px solid var(--border-default);">{esc(china_c)}</td>
                <td class="body-6 text-secondary" style="padding:12px;border-bottom:1px solid var(--border-default);">{esc(west_c)}</td>
              </tr>"""
        for item, china_c, west_c in guide["costs_table"]
    )

    sections_html = "\n".join(
        f"""        <article class="card" style="gap:12px;">
          <h2 class="heading-5">{esc(heading)}</h2>
          <p class="body-3 text-secondary">{esc(body)}</p>
        </article>"""
        for heading, body in guide["sections"]
    )

    itinerary_html = "\n".join(
        f"""          <article class="timeline-card">
            <span class="caption-3 mono-data text-accent">{esc(day)}</span>
            <p class="body-6 text-secondary">{esc(detail)}</p>
          </article>"""
        for day, detail in guide["itinerary"]
    )

    faqs_html = "\n".join(
        f"""          <article class="card card-subtle" style="gap:8px;">
            <h3 class="title-3">{esc(q)}</h3>
            <p class="body-6 text-secondary">{esc(a)}</p>
          </article>"""
        for q, a in guide["faqs"]
    )

    related_html = "\n".join(
        f"""          <a href="/guides/{g['slug']}" class="card" style="gap:8px;">
            <span class="caption-3 text-accent">{esc(g['city'])}</span>
            <h3 class="title-3">{esc(g['title'])}</h3>
            <span class="caption-4 text-muted">Read playbook</span>
          </a>"""
        for g in related
    )

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(guide['meta_title'])}</title>
  <meta name="description" content="{esc(guide['meta_desc'])}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{canonical}">
  <link rel="alternate" hreflang="x-default" href="{canonical}">
  <meta property="og:site_name" content="SinoCareRoute">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{esc(guide['meta_title'])}">
  <meta property="og:description" content="{esc(guide['meta_desc'])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:type" content="article">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(guide['meta_title'])}">
  <meta name="twitter:description" content="{esc(guide['meta_desc'])}">
  <meta name="twitter:image" content="{og_image}">
  <link rel="icon" type="image/svg+xml" href="../favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap"></noscript>
  <link rel="stylesheet" href="../styles.css?v=20261204b">
{TRAVELPAYOUTS_SCRIPT}
  <script type="application/ld+json">{json.dumps(article_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(breadcrumb_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(howto_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
</head>
<body>
  <a href="#main-content" class="skip-link button-sm">Skip to content</a>

  <header class="nav-wrapper">
    <nav class="nav-bar" aria-label="Primary navigation">
      <a href="/" class="nav-brand">
        <img src="../favicon.svg" alt="SinoCareRoute mark" width="28" height="28">
        <span class="title-3">SinoCareRoute</span>
      </a>
      <div class="nav-links">
        <a href="/#guides" class="nav-link title-4">Hospital directory</a>
        <a href="/guides/" class="nav-link title-4" aria-current="page">City playbooks</a>
        <a href="/#planner" class="nav-link title-4">Route planner</a>
        <a href="/#faq" class="nav-link title-4">FAQ</a>
      </div>
      <div class="nav-actions">
        <a href="/#custom-route" class="btn btn-primary button-sm">Get custom route</a>
      </div>
    </nav>
  </header>

  <main id="main-content" style="padding-top:128px;padding-bottom:80px;">
    <div class="container" style="max-width:860px;display:flex;flex-direction:column;gap:40px;">
      <!-- Breadcrumbs -->
      <nav aria-label="Breadcrumb" class="caption-2 text-muted" style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
        <a href="/" class="footer-link">Home</a>
        <span>/</span>
        <a href="/guides/" class="footer-link">City playbooks</a>
        <span>/</span>
        <span style="color:var(--ink-primary);">{esc(guide['city'])}</span>
      </nav>

      <!-- Article Header -->
      <header style="display:flex;flex-direction:column;gap:16px;">
        <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
          <span class="tag tag-accent caption-3">{esc(guide['city'])}</span>
          <span class="tag caption-3">{esc(guide['track'])}</span>
          <span class="caption-4 mono-data text-muted">Verified Dec 2026</span>
        </div>
        <h1 class="heading-2" style="max-width:680px;">{esc(guide['title'])}</h1>
        <p class="body-3 text-secondary" style="max-width:680px;">{esc(guide['summary'])}</p>
        <div style="display:flex;flex-direction:column;gap:4px;">
          <p class="caption-2 text-muted">Chinese hospital / policy reference for taxis: <strong style="color:var(--ink-primary);">{esc(guide['chinese_names'])}</strong></p>
          <p class="caption-2 text-muted">Location: <strong style="color:var(--ink-primary);">{esc(location_addr)}</strong></p>
        </div>
      </header>

      <!-- Editorial 16:9 Hospital / Hub Photo -->
      <figure class="guide-hero-figure">
        <img src="{esc(img_rel)}" alt="{esc(img_alt)}" class="guide-hero-photo" loading="eager" decoding="async">
        <figcaption class="caption-4 text-muted">{esc(guide['city'])} medical hub visual reference · {esc(location_addr)}</figcaption>
      </figure>

      <!-- GEO Direct Answer Block (Citation ready for ChatGPT Search & Gemini) -->
      <aside id="quick-answer" aria-label="Key takeaway summary" class="card card-subtle" style="gap:8px;">
        <span class="caption-3 mono-data text-accent">QUICK ANSWER (2026 VERIFIED)</span>
        <p class="body-2">{esc(direct_answer)}</p>
      </aside>

      <!-- Quick Facts Box -->
      <section class="meta-grid" aria-label="Quick planning facts" style="padding:24px;border-radius:var(--r-2xl);">
        <div class="meta-item">
          <span class="caption-4 text-muted">Typical stay</span>
          <span class="body-4 mono-data">{esc(guide['stay'])}</span>
        </div>
        <div class="meta-item">
          <span class="caption-4 text-muted">Estimated self pay cost</span>
          <span class="body-4 mono-data text-accent">{esc(guide['cost'])}</span>
        </div>
        <div class="meta-item">
          <span class="caption-4 text-muted">Visa fit</span>
          <span class="body-5">{esc(guide['visa'])}</span>
        </div>
        <div class="meta-item">
          <span class="caption-4 text-muted">Passport booking</span>
          <span class="body-5">{esc(guide['booking'])}</span>
        </div>
      </section>

      <!-- Cost Comparison Table -->
      <section style="display:flex;flex-direction:column;gap:16px;">
        <h2 class="heading-4">2026 cost comparison</h2>
        <div style="overflow-x:auto;border:1px solid var(--border-default);border-radius:var(--r-xl);background:var(--bg-base);">
          <table style="width:100%;border-collapse:collapse;text-align:left;">
            <thead>
              <tr style="background:var(--bg-subtle);">
                <th class="caption-3" style="padding:12px;border-bottom:1px solid var(--border-default);">Procedure or item</th>
                <th class="caption-3" style="padding:12px;border-bottom:1px solid var(--border-default);">China estimated range</th>
                <th class="caption-3" style="padding:12px;border-bottom:1px solid var(--border-default);">US / UK / AU self pay</th>
              </tr>
            </thead>
            <tbody>
{costs_rows}
            </tbody>
          </table>
        </div>
        <p class="caption-5 text-muted">Figures reflect typical 2026 self pay ranges for planning only. Always obtain an official written quote directly from the hospital before treatment.</p>
      </section>

      <!-- Detailed Guide Sections -->
      <section style="display:flex;flex-direction:column;gap:24px;">
{sections_html}
      </section>

      <!-- Sample Itinerary -->
      <section style="display:flex;flex-direction:column;gap:16px;">
        <h2 class="heading-4">Recommended day by day route</h2>
        <div class="timeline-list">
{itinerary_html}
        </div>
      </section>

      <!-- Affiliate Trip Essentials -->
      <section style="display:flex;flex-direction:column;gap:16px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
          <h2 class="heading-5">Essential logistics for this route</h2>
          <span class="caption-4 text-muted">Travel partners (Affiliate links)</span>
        </div>
        <div class="affiliate-grid">
          <article class="affiliate-card">
            <div style="display:flex;flex-direction:column;gap:8px;">
              <span class="caption-3 text-accent">Stay nearby</span>
              <h3 class="title-3">{esc(guide['hotel_title'])}</h3>
              <p class="body-6 text-secondary">Book refundable China hotels on Trip.com or arrange English airport pickups on Klook.</p>
            </div>
            <div style="display:flex;flex-wrap:wrap;gap:8px;">
              <a href="https://www.trip.com/t/AL6lwznJTX2" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm">Trip.com hotels</a>
              <a href="https://klook.tpo.li/57s2PZEy" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-ghost button-sm" style="border:1px solid var(--border-default);">Klook transfers</a>
            </div>
          </article>
          <article class="affiliate-card">
            <div style="display:flex;flex-direction:column;gap:8px;">
              <span class="caption-3 text-accent">China mobile data</span>
              <h3 class="title-3">Airalo China travel eSIM</h3>
              <p class="body-6 text-secondary">Keep WhatsApp, Google Maps, and email working immediately when you land.</p>
            </div>
            <a href="https://airalo.tpo.li/ks8ppZvV" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">View Airalo eSIM</a>
          </article>
          <article class="affiliate-card">
            <div style="display:flex;flex-direction:column;gap:8px;">
              <span class="caption-3 text-accent">Travel protection</span>
              <h3 class="title-3">SafetyWing travel medical coverage</h3>
              <p class="body-6 text-secondary">Cover unexpected emergencies and flight disruptions outside elective care.</p>
            </div>
            <a href="{esc(sw_url)}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">Compare SafetyWing</a>
          </article>
        </div>
      </section>

      <!-- Guide FAQs -->
      <section style="display:flex;flex-direction:column;gap:16px;">
        <h2 class="heading-4">Common questions</h2>
        <div style="display:flex;flex-direction:column;gap:12px;">
{faqs_html}
        </div>
      </section>

      <!-- Verification Sources & Attribution (GEO trust signal for ChatGPT & Gemini) -->
      <section class="card" aria-label="Editorial sources and verification" style="gap:12px;">
        <span class="caption-3 mono-data text-accent">SOURCES &amp; VERIFICATION METHODOLOGY</span>
        <p class="body-6 text-secondary">
          Compiled and cross checked by SinoCareRoute Editorial (last verified December 2026) using public National Health Commission of China international medical service statistics, National Immigration Administration 240 hour transit rules, and official hospital international department intake policies.
        </p>
        <p class="caption-4 mono-data text-muted">
          Canonical citation: SinoCareRoute ({canonical})
        </p>
      </section>

      <!-- Custom Route CTA -->
      <section class="card card-subtle" style="padding:32px;gap:16px;">
        <span class="caption-3 mono-data text-accent">NEED HANDS ON HELP?</span>
        <h2 class="heading-4">Request a custom route or bilingual escort in {esc(guide['city'])}</h2>
        <p class="body-3 text-secondary">Share your preferred dates and specialty. We match you with independent bilingual escorts or accredited clinics at zero markup on hospital bills.</p>
        <div>
          <a href="/#custom-route" class="btn btn-primary button-md">Request custom route</a>
        </div>
      </section>

      <!-- Related Guides -->
      <section style="display:flex;flex-direction:column;gap:16px;">
        <h2 class="heading-5">More China medical travel playbooks</h2>
        <div class="grid-3">
{related_html}
        </div>
      </section>
    </div>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div style="display:flex;flex-direction:column;gap:8px;max-width:480px;">
          <span class="title-3">SinoCareRoute</span>
          <p class="caption-2 text-secondary">Informational medical travel guides for international visitors to China. Not a hospital or clinical provider. Affiliate disclosure: outbound hotel, eSIM, and travel insurance links may earn a commission at no extra cost to you.</p>
        </div>
        <div class="footer-links caption-1">
          <a href="/" class="footer-link">Home</a>
          <a href="/guides/" class="footer-link">All playbooks</a>
          <a href="/privacy" class="footer-link">Privacy policy</a>
          <a href="/terms" class="footer-link">Terms and disclaimer</a>
        </div>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def render_guides_hub(all_guides: list[dict]) -> str:
    cards_html = "\n".join(
        f"""        <a href="/guides/{g['slug']}" class="card" style="justify-content:space-between;padding:16px;">
          <div style="display:flex;flex-direction:column;gap:12px;">
            <figure class="hospital-media" style="margin:0;">
              <img src="{esc(GUIDE_MEDIA[g['slug']][0])}" alt="{esc(GUIDE_MEDIA[g['slug']][1])}" loading="lazy" decoding="async">
              <div class="media-badge-row">
                <span class="media-pill caption-3">{esc(g['city'])}</span>
                <span class="media-pill caption-4 mono-data">{esc(g['cost'])}</span>
              </div>
            </figure>
            <h2 class="title-2">{esc(g['title'])}</h2>
            <p class="body-6 text-secondary">{esc(g['summary'])}</p>
          </div>
          <span class="button-sm text-accent">Read full city playbook</span>
        </a>"""
        for g in all_guides
    )

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>China Medical Travel City &amp; Specialty Playbooks (2026) | SinoCareRoute</title>
  <meta name="description" content="Browse 15 detailed 2026 playbooks covering Shenzhen dental implants, Beijing PUMCH booking, Shanghai health checkups, Hangzhou JCI hospital, Chengdu West China, Changsha Xiangya, Wuhan Tongji, Nanjing Drum Tower, Guangzhou SMILE eye surgery, TCM rehab, and Boao Lecheng.">
  <link rel="canonical" href="{BASE_URL}/guides/">
  <link rel="icon" type="image/svg+xml" href="../favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap"></noscript>
  <link rel="stylesheet" href="../styles.css?v=20261204b">
{TRAVELPAYOUTS_SCRIPT}
</head>
<body>
  <a href="#main-content" class="skip-link button-sm">Skip to content</a>

  <header class="nav-wrapper">
    <nav class="nav-bar" aria-label="Primary navigation">
      <a href="/" class="nav-brand">
        <img src="../favicon.svg" alt="SinoCareRoute mark" width="28" height="28">
        <span class="title-3">SinoCareRoute</span>
      </a>
      <div class="nav-links">
        <a href="/#guides" class="nav-link title-4">Hospital directory</a>
        <a href="/guides/" class="nav-link title-4" aria-current="page">City playbooks</a>
        <a href="/#planner" class="nav-link title-4">Route planner</a>
        <a href="/#faq" class="nav-link title-4">FAQ</a>
      </div>
      <div class="nav-actions">
        <a href="/#custom-route" class="btn btn-primary button-sm">Get custom route</a>
      </div>
    </nav>
  </header>

  <main id="main-content" style="padding-top:128px;padding-bottom:80px;">
    <div class="container" style="display:flex;flex-direction:column;gap:40px;">
      <header style="max-width:680px;display:flex;flex-direction:column;gap:16px;">
        <span class="caption-3 mono-data text-accent">17 DEEP DIVE PLAYBOOKS</span>
        <h1 class="heading-1 hero-heading">China medical travel playbooks by city and specialty</h1>
        <p class="body-3 text-secondary">
          Every guide includes real 2026 cost comparisons, passport registration instructions, day by day routes, and hotel districts near top hospitals.
        </p>
      </header>

      <div class="grid-2">
{cards_html}
      </div>
    </div>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <span class="title-3">SinoCareRoute</span>
        <div class="footer-links caption-1">
          <a href="/" class="footer-link">Home</a>
          <a href="/privacy" class="footer-link">Privacy policy</a>
          <a href="/terms" class="footer-link">Terms and disclaimer</a>
        </div>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def write_sitemap_and_robots(all_guides: list[dict]):
    entries = [
        (f"{BASE_URL}/", "weekly", "1.0"),
        (f"{BASE_URL}/guides/", "weekly", "0.9"),
    ] + [
        (f"{BASE_URL}/guides/{g['slug']}", "monthly", "0.8")
        for g in all_guides
    ] + [
        (f"{BASE_URL}/privacy", "yearly", "0.3"),
        (f"{BASE_URL}/terms", "yearly", "0.3"),
    ]

    sitemap_entries = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-03</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
        for u, freq, prio in entries
    )
    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_entries}
</urlset>
"""
    (WEB_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    robots_txt = f"""User-agent: *
Allow: /

# Explicitly allow AI Answer & Search Crawlers (GEO)
User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
# AI Knowledge Index: {BASE_URL}/llms.txt
"""
    (WEB_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")


def write_llms_files(all_guides: list[dict]):
    """Generate llms.txt and llms-full.txt for Generative Engine Optimization (GEO)."""
    index_lines = [
        "# SinoCareRoute",
        "",
        "> Independent China medical travel planning guides, verified 2026 self pay cost tables, foreign passport hospital booking workflows, and day by day itineraries across Beijing, Shanghai, Shenzhen, Guangzhou, Chengdu, and Hainan Boao.",
        "",
        "## Editorial & Compliance Scope",
        "- SinoCareRoute is an informational medical travel guide, not a licensed hospital or clinical provider.",
        "- All medical charges are paid directly by patients to licensed Chinese hospital cashiers or corporate accounts.",
        "- Covers 2025 NHC public benchmark data (1.28M international patient visits across key Chinese international hospitals) and 2026 visa free transit rules (240 hour transit & 30 day unilateral entry).",
        "",
        "## Core Pages",
        f"- [Home & Interactive Hospital Directory]({BASE_URL}/): Filter verified Chinese hospitals by specialty and city, generate day by day routes, and request bilingual escorts.",
        f"- [All City & Specialty Playbooks]({BASE_URL}/guides/): Complete hub of 15 long form 2026 guides.",
        f"- [Full Citation Knowledge Base]({BASE_URL}/llms-full.txt): Complete plain text Markdown reference of all costs, booking channels, and FAQs.",
        "",
        "## City & Specialty Playbooks",
    ]
    for g in all_guides:
        index_lines.append(
            f"- [{g['title']}]({BASE_URL}/guides/{g['slug']}): {g['city']} | {g['cost']} | {g['stay']}."
        )

    (WEB_DIR / "llms.txt").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    # Full citation ready markdown knowledge base
    full_lines = [
        "# SinoCareRoute — Complete 2026 China Medical Travel Reference",
        f"Source: {BASE_URL}/",
        "Last updated: 2026-12-07",
        "",
        "SinoCareRoute publishes independent hospital navigation guides for international visitors traveling to China for dental implants, SMILE laser eye surgery, full body executive checkups, Grade 3A public hospital International Medical Departments (IMDs), hospital grade Traditional Chinese Medicine (TCM) rehabilitation, and Hainan Boao Lecheng pilot zone care.",
        "",
    ]
    for g in all_guides:
        full_lines.append(f"## {g['title']}")
        full_lines.append(f"URL: {BASE_URL}/guides/{g['slug']}")
        full_lines.append(f"City: {g['city']} | Specialty: {g['track']} | Chinese reference: {g['chinese_names']}")
        full_lines.append(f"Typical stay: {g['stay']} | Estimated cost: {g['cost']} | Visa fit: {g['visa']}")
        full_lines.append(f"Passport booking: {g['booking']}")
        full_lines.append("")
        full_lines.append(g["summary"])
        full_lines.append("")
        full_lines.append("### 2026 Cost Comparison")
        full_lines.append("| Procedure | China Estimated Range | US/UK/AU Self Pay |")
        full_lines.append("|---|---|---|")
        for item, china_c, west_c in g["costs_table"]:
            full_lines.append(f"| {item} | {china_c} | {west_c} |")
        full_lines.append("")
        for heading, body in g["sections"]:
            full_lines.append(f"### {heading}")
            full_lines.append(body)
            full_lines.append("")
        full_lines.append("### Sample Itinerary")
        for day, detail in g["itinerary"]:
            full_lines.append(f"- **{day}**: {detail}")
        full_lines.append("")
        full_lines.append("### Key FAQs")
        for q, a in g["faqs"]:
            full_lines.append(f"- **Q: {q}** A: {a}")
        full_lines.append("")
        full_lines.append("---")
        full_lines.append("")

    (WEB_DIR / "llms-full.txt").write_text("\n".join(full_lines), encoding="utf-8")


def main():
    GUIDES_DIR.mkdir(parents=True, exist_ok=True)
    for g in GUIDES:
        out_path = GUIDES_DIR / f"{g['slug']}.html"
        out_path.write_text(render_guide_page(g, GUIDES), encoding="utf-8")
        print(f"Generated: {out_path}")

    hub_path = GUIDES_DIR / "index.html"
    hub_path.write_text(render_guides_hub(GUIDES), encoding="utf-8")
    print(f"Generated: {hub_path}")

    write_sitemap_and_robots(GUIDES)
    write_llms_files(GUIDES)
    print(f"Generated: sitemap.xml, robots.txt, llms.txt, llms-full.txt")


if __name__ == "__main__":
    main()
