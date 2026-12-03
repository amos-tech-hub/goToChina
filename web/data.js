/**
 * CareRoute China — Structured Data & i18n Architecture
 * Primary language: English (en)
 * Prepared i18n locales: Russian (ru), Arabic (ar, RTL ready)
 *
 * Copy rules followed:
 * - No hyphens inside visible prose or labels
 * - Real Chinese hospitals, public NHC facts, and realistic cost ranges
 * - Informational navigation guide only (not medical advice)
 */

export const LOCALES = {
  en: {
    code: "en",
    label: "EN",
    name: "English",
    dir: "ltr",
    notice: null,
    nav: {
      guides: "Hospital guides",
      planner: "Route planner",
      howItWorks: "How it works",
      faq: "FAQ",
      cta: "Get custom route",
    },
    hero: {
      badge: "China Medical Travel Directory · Updated Dec 2026",
      titleLine1: "A practical guide to seeing",
      titleLine2: "a doctor in China as a foreigner",
      subheadline:
        "Real hospital international departments, foreign passport booking steps, and 2026 self pay prices across Beijing, Shanghai, Changsha, Shenzhen, Guangzhou, Chengdu, and Hainan.",
      primaryCta: "Browse hospital directory",
      proofLine:
        "Independent editorial notes compiled from 2025 NHC data (1.28M international visits) and direct hospital desk checks. No hospital fee markups.",
    },
    tagline:
      "Most foreigners skip China not because of medical quality, but because hospital apps are in Chinese and payment rules are unclear. Sort those two details out before you fly and the rest is straightforward.",
    ctaBanner: {
      title: "Need a tailored route or bilingual hospital escort?",
      subtitle:
        "Share your specialty, preferred city, and travel window. We match your request with verified independent bilingual escorts or accredited private clinics within 24 hours.",
      button: "Request custom route",
    },
  },
  ru: {
    code: "ru",
    label: "RU",
    name: "Русский",
    dir: "ltr",
    notice:
      "Russian localization preview is active for navigation and hero copy. Full hospital entries display in English while translation completes.",
    nav: {
      guides: "Клиники и гиды",
      planner: "Маршрут",
      howItWorks: "Как это работает",
      faq: "Вопросы",
      cta: "Запросить маршрут",
    },
    hero: {
      badge: "Обновлено с учетом безвизового въезда 2026",
      titleLine1: "Выберите подходящую клинику в Китае",
      titleLine2: "и спланируйте поездку шаг за шагом",
      subheadline:
        "Независимые гиды по городам Китая для иностранных пациентов: стоматология, офтальмология, чекапы, международные отделения ведущих больниц, традиционная китайская медицина и зона Боао.",
      primaryCta: "Составить маршрут",
      proofLine:
        "На основе данных Минздрава КНР (1,28 млн международных визитов) по Пекину, Шанхаю, Шэньчжэню, Гуанчжоу и Хайнаню.",
    },
    tagline:
      "Без многомесячных очередей и сложных локальных приложений. Узнайте, какой город подходит для вашего лечения, как записаться по паспорту и сколько стоит поездка до покупки билетов.",
    ctaBanner: {
      title: "Нужен индивидуальный маршрут или переводчик в клинике?",
      subtitle:
        "Укажите направление, город и даты поездки. Мы передадим запрос проверенным медицинским сопровождающим или частным клиникам в течение 24 часов.",
      button: "Получить маршрут",
    },
  },
  ar: {
    code: "ar",
    label: "AR",
    name: "العربية",
    dir: "rtl",
    notice:
      "Arabic RTL layout preview is active for navigation and hero copy. Full hospital directory entries remain in English while medical translation completes.",
    nav: {
      guides: "دليل المستشفيات",
      planner: "مخطط الرحلة",
      howItWorks: "كيف يعمل",
      faq: "الأسئلة الشائعة",
      cta: "اطلب مسارك",
    },
    hero: {
      badge: "محدث لقواعد الدخول بدون تأشيرة لعام 2026",
      titleLine1: "اختر المستشفى الأنسب في الصين",
      titleLine2: "وخطط لكل خطوة في رحلتك العلاجية",
      subheadline:
        "أدلة مستقلة حسب المدينة والاختصاص للزوار الدوليين: طب الأسنان، جراحة العيون، الفحوصات الشاملة، الأقسام الدولية في المستشفيات الكبرى، الطب الصيني التقليدي، ومنطقة بواو الطبية.",
      primaryCta: "خطط مسارك العلاجي",
      proofLine:
        "مبني على بيانات رسمية لعام 2025 (1.28 مليون زيارة دولية) في بكين وشنغهاي وشنتشن وقوانغتشو وهاينان.",
    },
    tagline:
      "تجاوز قوائم الانتظار الطويلة والتطبيقات المحلية المعقدة. اعرف المدينة الأنسب لحالتك وكيفية الحجز بجواز السفر والتكلفة الفعلية قبل حجز تذكرة الطيران.",
    ctaBanner: {
      title: "هل تحتاج إلى مسار مخصص أو مرافق طبي ثنائي اللغة؟",
      subtitle:
        "شارك التخصص والمدينة المفضلة وموعد السفر، وسنقوم بربط طلبك بمرافقين معتمدين أو عيادات خاصة خلال 24 ساعة.",
      button: "اطلب مسارك المخصص",
    },
  },
};

export const TRACKS = [
  {
    id: "all",
    label: "All specialties",
    shortLabel: "All",
    summary: "Browse every verified Chinese medical hub across four specialty tracks.",
  },
  {
    id: "dental-eye-checkup",
    label: "Dental, eye and checkups",
    shortLabel: "Dental & Checkup",
    summary: "Short stays of 2 to 5 days. Easy to combine with 240 hour visa free transit.",
  },
  {
    id: "grade3a-imd",
    label: "Grade 3A international depts",
    shortLabel: "Grade 3A IMD",
    summary: "Top Chinese public hospitals with dedicated English speaking VIP and international wings.",
  },
  {
    id: "tcm-rehab",
    label: "TCM and rehab wellness",
    shortLabel: "TCM & Rehab",
    summary: "Acupuncture, musculoskeletal recovery, and chronic pain rehabilitation at accredited centers.",
  },
  {
    id: "boao-pilot",
    label: "Boao Lecheng pilot zone",
    shortLabel: "Boao Lecheng",
    summary: "Hainan special medical zone offering early access to imported therapies and oncology specialists.",
  },
];

export const HOSPITALS = [
  {
    id: "pumch-beijing",
    name: "Peking Union Medical College Hospital (PUMCH)",
    chineseName: "北京协和医院 国际医疗部",
    city: "Beijing",
    district: "Dongcheng District (East Campus)",
    address: "No. 1 Shuaifuyuan, Wangfujing, Dongcheng District, Beijing",
    image: "./images/beijing-pumch.jpg",
    imageAlt: "Real photograph of Peking Union Medical College Hospital (PUMCH) Dongdan Campus in Beijing (Wikimedia Commons CC BY-SA 4.0)",
    guideUrl: "./guides/beijing-pumch-international-department-guide.html",
    track: "grade3a-imd",
    bestFor: ["Complex diagnostics", "Rare diseases", "Rheumatology", "Endocrinology"],
    bookingChannel: "Jingtong mini program (English UI) or international desk phone",
    passportBooking: "Passport supported online",
    cardPayment: "Visa and Mastercard accepted at IMD desk",
    typicalStay: "3 to 7 days",
    estimatedCost: "$85 to $180 consultation",
    westernComparison: "60% to 75% lower than US private specialist workups",
    transitTip: "Line 1 or Line 5 to Dongdan Station, 6 minute walk to East Campus.",
    hotelZone: "Wangfujing and Dongdan (500m radius)",
    notes:
      "Always select the International Medical Department rather than the General Clinic to access English coordination and itemized insurance receipts.",
  },
  {
    id: "huashan-shanghai",
    name: "Huashan Hospital Fudan University (Worldwide Medical Center)",
    chineseName: "复旦大学附属华山医院 国际医疗中心",
    city: "Shanghai",
    district: "Jingan District",
    address: "No. 12 Middle Wulumuqi Road, Jingan District, Shanghai",
    image: "./images/shanghai-huashan.jpg",
    imageAlt: "Real photograph of Huashan Hospital Fudan University in Shanghai (Wikimedia Commons CC BY-SA 3.0)",
    guideUrl: "./guides/shanghai-huashan-hospital-neurology-dermatology-guide.html",
    track: "grade3a-imd",
    bestFor: ["Neurosurgery", "Dermatology", "Sports orthopedics", "Infectious disease"],
    bookingChannel: "Direct international liaison email or phone",
    passportBooking: "Passport scan via email",
    cardPayment: "Visa, Mastercard, and direct billing with select global insurers",
    typicalStay: "4 to 10 days",
    estimatedCost: "$95 to $210 consultation",
    westernComparison: "Same day MRI and specialist review versus 8 week wait abroad",
    transitTip: "Line 2 or Line 7 to Jingan Temple Station, 8 minute walk.",
    hotelZone: "Jingan Temple and Former French Concession",
    notes:
      "Shanghai public apps remain mostly Chinese. Contacting the Worldwide Medical Center directly by email saves significant friction.",
  },
  {
    id: "ruijin-shanghai",
    name: "Ruijin Hospital Shanghai Jiao Tong University (IMD)",
    chineseName: "上海交通大学医学院附属瑞金医院 国际医疗部",
    city: "Shanghai",
    district: "Huangpu District",
    address: "No. 197 Ruijin Second Road, Huangpu District, Shanghai",
    image: "./images/shanghai-ruijin.jpg",
    imageAlt: "Real photograph of Ruijin Hospital Shanghai Outpatient Department building (Wikimedia Commons CC BY-SA)",
    guideUrl: "./guides/shanghai-full-body-checkup-guide.html",
    track: "grade3a-imd",
    bestFor: ["Endocrinology", "Cardiology", "Hematology", "Executive health checkups"],
    bookingChannel: "Hospital international desk phone or WeChat IMD portal",
    passportBooking: "Passport registration at desk",
    cardPayment: "International cards and Alipay foreign card binding",
    typicalStay: "2 to 5 days",
    estimatedCost: "$380 to $950 full checkup",
    westernComparison: "Comprehensive MRI, CT, and lab panel completed within 1 morning",
    transitTip: "Line 9 to Dapuqiao or Line 10 to Shaanxi South Road.",
    hotelZone: "Huaihai Middle Road and Xintiandi",
    notes:
      "Popular for high efficiency executive screening packages where bloodwork, ultrasound, and imaging finish in half a day.",
  },
  {
    id: "xiangya-changsha",
    name: "Xiangya Hospital Central South University (International Medical Dept)",
    chineseName: "中南大学湘雅医院 国际医疗部",
    city: "Changsha",
    district: "Kaifu District",
    address: "No. 87 Xiangya Road, Kaifu District, Changsha, Hunan",
    image: "./images/changsha-xiangya.jpg",
    imageAlt: "Real photograph at Xiangya Hospital of Central South University in Changsha (Wikimedia Commons, Public domain)",
    guideUrl: "./guides/changsha-xiangya-hospital-international-department-guide.html",
    track: "grade3a-imd",
    bestFor: ["Neurology", "Dermatology", "Orthopedics", "Oncology diagnostics"],
    bookingChannel: "International Medical Department phone (+86 731 89752088) or commercial insurance desk",
    passportBooking: "Passport reservation by phone or desk",
    cardPayment: "International cards, Alipay, WeChat Pay, and MSH / Medilink direct billing",
    typicalStay: "3 to 7 days",
    estimatedCost: "$70 to $150 consultation",
    westernComparison: "Founded in 1906 with Yale China heritage at lower Changsha hotel and clinical costs",
    transitTip: "Changsha Metro Line 6 to Xiangya Hospital Station, direct exit to campus.",
    hotelZone: "Wuyi Square and Xiangya Road (Kaifu District)",
    notes:
      "Request English speaking clinical coordination when calling +86 731 89752088. Changsha Huanghua Airport supports 240 hour visa free transit and high speed rail links to Shenzhen and Guangzhou in 2.5 hours.",
  },
  {
    id: "shenzhen-dental-hub",
    name: "Shenzhen Futian and Luohu Accredited Dental Centers",
    chineseName: "深圳福田/罗湖涉外口腔专科",
    city: "Shenzhen",
    district: "Futian CBD and Luohu Port",
    address: "Fuhua Road & Jintian Road medical corridors, Futian District, Shenzhen",
    image: "./images/shenzhen-futian.jpg",
    imageAlt: "Real photograph of Futian Hospital medical campus in Shenzhen (Wikimedia Commons CC BY-SA)",
    guideUrl: "./guides/shenzhen-dental-implants-guide.html",
    track: "dental-eye-checkup",
    bestFor: ["Dental implants", "Porcelain crowns", "Root canal therapy", "Clear aligners"],
    bookingChannel: "WhatsApp or English clinic web booking",
    passportBooking: "Passport only, no local ID needed",
    cardPayment: "Visa, Mastercard, Alipay, WeChat Pay",
    typicalStay: "2 to 4 days (two trips for full implant healing)",
    estimatedCost: "$750 to $1,450 per implant",
    westernComparison: "70% lower than US, UK, or Australian private dental quotes",
    transitTip: "14 minutes by high speed rail from Hong Kong West Kowloon to Futian.",
    hotelZone: "Futian CBD and Convention Center",
    notes:
      "Request CBCT 3D scan quotes in advance and confirm implant brand certificates (Straumann or Nobel Biocare) before paying any deposit.",
  },
  {
    id: "zhongshan-ophthalmic-gz",
    name: "Zhongshan Ophthalmic Center Sun Yat sen University",
    chineseName: "中山大学中山眼科中心",
    city: "Guangzhou",
    district: "Tianhe District (Zhujiang New Town)",
    address: "No. 7 Jinsui Road, Zhujiang New Town, Tianhe District, Guangzhou",
    image: "./images/guangzhou-zhongshan-eye.jpg",
    imageAlt: "Real photograph of Zhongshan Ophthalmic Center Sun Yat sen University in Guangzhou (Wikimedia Commons CC BY-SA)",
    guideUrl: "./guides/guangzhou-smile-laser-eye-surgery-guide.html",
    track: "dental-eye-checkup",
    bestFor: ["SMILE laser eye surgery", "ICL lens implants", "Cataract surgery", "Retina consults"],
    bookingChannel: "Special care clinic appointment via international coordinator",
    passportBooking: "Passport supported at Zhujiang New Town campus",
    cardPayment: "Alipay, WeChat Pay, international cards at VIP cashier",
    typicalStay: "3 to 5 days",
    estimatedCost: "$2,200 to $3,400 bilateral SMILE",
    westernComparison: "Ranked top ophthalmic center in China at roughly half Western pricing",
    transitTip: "Line 3 or Line 5 to Zhujiang New Town Station.",
    hotelZone: "Zhujiang New Town (Tianhe District)",
    notes:
      "Stop wearing soft contact lenses at least 7 days before pre op corneal topography screening.",
  },
  {
    id: "jiahui-shanghai",
    name: "Jiahui International Hospital Shanghai",
    chineseName: "上海嘉会国际医院",
    city: "Shanghai",
    district: "Xuhui District",
    address: "No. 689 Guiping Road, Xuhui District, Shanghai",
    image: "./images/shanghai-ruijin.jpg",
    imageAlt: "Real photograph of major Shanghai international medical center campus (Wikimedia Commons CC BY-SA)",
    guideUrl: "./guides/shanghai-full-body-checkup-guide.html",
    track: "dental-eye-checkup",
    bestFor: ["Full body executive checkups", "English first outpatient care", "Orthopedic rehab", "Gynecology"],
    bookingChannel: "Full English website, phone line, and mobile portal",
    passportBooking: "Native passport onboarding",
    cardPayment: "Direct billing with 40+ global insurers and all major cards",
    typicalStay: "1 to 3 days",
    estimatedCost: "$420 to $1,250 checkup tiers",
    westernComparison: "Zero language barrier with Massachusetts General Hospital collaboration",
    transitTip: "Line 9 to Guilin Road Station, 5 minute walk.",
    hotelZone: "Xuhui District and Caohejing",
    notes:
      "Best entry option for first time visitors who prioritize seamless English documentation and direct insurance billing over minimum cost.",
  },
  {
    id: "guanganmen-tcm-beijing",
    name: "Guanganmen Hospital China Academy of Chinese Medical Sciences",
    chineseName: "中国中医科学院广安门医院 国际医疗部",
    city: "Beijing",
    district: "Xicheng District",
    address: "No. 5 Beixiange, Xicheng District, Beijing",
    image: "./images/beijing-guanganmen.jpg",
    imageAlt: "Real 2025 photograph of Guanganmen Hospital China Academy of Chinese Medical Sciences in Beijing (Wikimedia Commons CC BY-SA)",
    guideUrl: "./guides/china-tcm-rehab-beijing-chengdu-guide.html",
    track: "tcm-rehab",
    bestFor: ["Acupuncture", "Chronic pain management", "Post stroke rehab", "Integrative oncology support"],
    bookingChannel: "Jingtong English portal or international department desk",
    passportBooking: "Passport registration",
    cardPayment: "Alipay foreign card binding and international desk POS",
    typicalStay: "5 to 14 days",
    estimatedCost: "$45 to $110 per session",
    westernComparison: "Hospital grade licensed TCM physicians rather than spa clinics",
    transitTip: "Line 7 to Guanganmennei Station.",
    hotelZone: "Xicheng District and Financial Street",
    notes:
      "Herbal prescriptions can be dispensed as travel friendly concentrated granules with English ingredient lists for customs.",
  },
  {
    id: "chengdu-tcm-hospital",
    name: "Hospital of Chengdu University of Traditional Chinese Medicine",
    chineseName: "成都中医药大学附属医院",
    city: "Chengdu",
    district: "Jinniu and Qingyang District",
    address: "No. 39 Shierqiao Road, Jinniu District, Chengdu",
    image: "./images/beijing-guanganmen.jpg",
    imageAlt: "Real photograph of accredited hospital grade Traditional Chinese Medicine center in China (Wikimedia Commons CC BY-SA)",
    guideUrl: "./guides/china-tcm-rehab-beijing-chengdu-guide.html",
    track: "tcm-rehab",
    bestFor: ["Tuina spinal therapy", "Digestive wellness", "Sleep recovery", "Acupuncture retreats"],
    bookingChannel: "Hospital international office or bilingual medical escort",
    passportBooking: "Passport at international window",
    cardPayment: "Alipay and WeChat Pay with foreign cards",
    typicalStay: "5 to 10 days",
    estimatedCost: "$35 to $85 per session",
    westernComparison: "Pairs accredited hospital therapy with relaxed Sichuan travel pace",
    transitTip: "Line 2 or Line 4 to Provincial Orthopedic Hospital / Shierqiao.",
    hotelZone: "Kuanzhai Alley and Qingyang District",
    notes:
      "Ideal for 240 hour visa free travelers combining daily morning rehabilitation sessions with cultural sightseeing.",
  },
  {
    id: "boao-lecheng-hainan",
    name: "Boao Lecheng International Medical Tourism Pilot Zone",
    chineseName: "海南博鳌乐城国际医疗旅游先行区",
    city: "Hainan (Boao)",
    district: "Qionghai City, Hainan Province",
    address: "Kangxiang Road, Boao Lecheng International Medical Tourism Pilot Zone, Hainan",
    image: "./images/hainan-boao.jpg",
    imageAlt: "Real photograph of Boao International Hospital inside Boao Lecheng Medical Tourism Pilot Zone, Hainan (Wikimedia Commons CC BY-SA)",
    guideUrl: "./guides/hainan-boao-lecheng-medical-tourism-guide.html",
    track: "boao-pilot",
    bestFor: ["Special access imported oncology drugs", "Innovative medical devices", "Precision screening", "Tropical recovery"],
    bookingChannel: "Official Lecheng international patient service center or accredited partner hospitals",
    passportBooking: "Passport plus 30 day Hainan visa free policy for 59 countries",
    cardPayment: "International cards and cross border wire for hospital accounts",
    typicalStay: "5 to 14 days",
    estimatedCost: "$1,500+ specialized screening and care",
    westernComparison: "Access to therapies approved in US/EU/Japan prior to mainland rollout",
    transitTip: "High speed train from Haikou Meilan Airport to Boao Station (45 minutes).",
    hotelZone: "Boao Lecheng Wellness Resort Zone",
    notes:
      "Always verify treatment eligibility by submitting prior pathology reports before booking flights. Pay hospital accounts directly.",
  },
];

export const ROUTE_TEMPLATES = {
  "dental-eye-checkup": {
    title: "Short Stay High Efficiency Medical Route",
    durationLabel: "4 to 5 days (fits 240 hour visa free transit)",
    budgetRange: "$1,200 to $3,600 total including flights excluded",
    bestCities: ["Shenzhen", "Shanghai", "Guangzhou"],
    days: [
      {
        day: "Day 1",
        focus: "Arrival, digital setup, and hotel check in",
        detail:
          "Land, activate China eSIM before clearing customs, verify Alipay and WeChat Pay with your Visa or Mastercard, and check into a hotel within 15 minutes of your clinic.",
      },
      {
        day: "Day 2",
        focus: "Baseline diagnostics and treatment confirmation",
        detail:
          "Morning passport registration, CBCT 3D scan or corneal topography or fasting blood and MRI panel. Review itemized English treatment plan and pay hospital cashier directly.",
      },
      {
        day: "Day 3",
        focus: "Primary procedure or results consultation",
        detail:
          "Complete dental procedure, SMILE eye surgery, or specialist review of full body screening results. Collect bilingual digital and paper medical summaries.",
      },
      {
        day: "Day 4",
        focus: "Post checkup clearance and light city recovery",
        detail:
          "Brief morning follow up to confirm healing stability and obtain flight clearance certificate if required. Enjoy low impact city dining and sightseeing.",
      },
    ],
    affiliates: [
      {
        category: "Stay near the hospital",
        title: "Hotels within 800m of Shenzhen Futian and Shanghai Jingan clinics",
        detail: "Compare refundable international chain rooms with English front desks on Trip.com.",
        cta: "Check hospital area stays",
        url: "https://www.trip.com/hotels/",
        tag: "Affiliate partner",
      },
      {
        category: "Connectivity without VPN friction",
        title: "China travel eSIM with built in global routing",
        detail: "Keep WhatsApp, Google Maps, and email working immediately on arrival via Airalo.",
        cta: "View China eSIM plans",
        url: "https://airalo.tpo.li/ks8ppZvV",
        tag: "Affiliate partner",
      },
      {
        category: "Travel protection",
        title: "International travel medical insurance",
        detail: "Cover trip interruption and emergency inpatient care outside planned elective visits.",
        cta: "Compare travel coverage",
        url: "https://safetywing.com/nomad-insurance?referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador",
        tag: "Affiliate partner",
      },
    ],
  },
  "grade3a-imd": {
    title: "Top Grade 3A International Department Route",
    durationLabel: "5 to 7 days",
    budgetRange: "$900 to $2,800 diagnostic workup and logistics",
    bestCities: ["Beijing", "Shanghai", "Changsha"],
    days: [
      {
        day: "Pre trip (14 days prior)",
        focus: "Medical record preparation and IMD slot confirmation",
        detail:
          "Translate prior imaging reports and pathology summaries into concise Chinese and English. Confirm an International Medical Department slot via Jingtong (Beijing) or hospital liaison email (Shanghai).",
      },
      {
        day: "Day 1",
        focus: "Arrival and bilingual escort briefing",
        detail:
          "Arrive in Beijing or Shanghai, check in near Dongdan (PUMCH) or Jingan (Huashan), and verify your passport spelling matches your hospital booking.",
      },
      {
        day: "Day 2",
        focus: "Chief specialist consultation and same week imaging",
        detail:
          "Attend International Medical Department consultation. Complete ordered blood panels, CT, or MRI scans within 24 to 48 hours at the dedicated IMD imaging suite.",
      },
      {
        day: "Day 3 to 5",
        focus: "Multidisciplinary review and itemized receipt collection",
        detail:
          "Review final diagnostic findings with the specialist. Request stamped bilingual discharge summaries and itemized invoices for home country insurance reimbursement.",
      },
    ],
    affiliates: [
      {
        category: "Stay near the hospital",
        title: "Walkable hotels near PUMCH (Wangfujing) and Huashan (Jingan)",
        detail: "Minimize taxi time for early morning fasting lab appointments.",
        cta: "Browse nearby hotels",
        url: "https://www.trip.com/hotels/",
        tag: "Affiliate partner",
      },
      {
        category: "Connectivity",
        title: "High speed China roaming eSIM",
        detail: "Access hospital emails, WhatsApp, and translation apps reliably inside hospital buildings.",
        cta: "Get China eSIM",
        url: "https://airalo.tpo.li/ks8ppZvV",
        tag: "Affiliate partner",
      },
      {
        category: "Travel protection",
        title: "Flexible global travel coverage",
        detail: "Protect flights and unexpected non elective emergencies during your China stay.",
        cta: "Review coverage options",
        url: "https://safetywing.com/nomad-insurance?referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador",
        tag: "Affiliate partner",
      },
    ],
  },
  "tcm-rehab": {
    title: "Hospital Grade TCM and Recovery Route",
    durationLabel: "7 to 10 days",
    budgetRange: "$1,100 to $2,400 therapy and accommodation",
    bestCities: ["Beijing", "Chengdu"],
    days: [
      {
        day: "Day 1",
        focus: "Arrival and baseline TCM assessment",
        detail:
          "Arrive in Beijing or Chengdu, activate payment apps, and rest before your morning hospital intake.",
      },
      {
        day: "Day 2",
        focus: "Chief TCM physician diagnosis and treatment plan",
        detail:
          "Initial consultation at Guanganmen Hospital or Chengdu TCM Hospital. Establish a 5 to 7 session plan combining acupuncture, Tuina manual therapy, and herbal granules.",
      },
      {
        day: "Day 3 to 7",
        focus: "Daily morning therapy and afternoon recovery",
        detail:
          "Complete 60 to 90 minute morning sessions at the hospital rehab department. Spend afternoons on gentle walking, tea houses, and rest.",
      },
      {
        day: "Day 8",
        focus: "Final review and customs safe herbal prescription",
        detail:
          "Receive home care exercises and sealed herbal granules accompanied by an English ingredient certificate for airport customs.",
      },
    ],
    affiliates: [
      {
        category: "Recovery stays",
        title: "Quiet boutique hotels near Chengdu Kuanzhai and Beijing Xicheng",
        detail: "Select calm rooms close to hospital metro lines for daily morning sessions.",
        cta: "Explore recovery stays",
        url: "https://www.trip.com/hotels/",
        tag: "Affiliate partner",
      },
      {
        category: "Connectivity",
        title: "10 day China data eSIM",
        detail: "Stay connected for metro maps, Didi rides, and bilingual translation.",
        cta: "Compare eSIM plans",
        url: "https://airalo.tpo.li/ks8ppZvV",
        tag: "Affiliate partner",
      },
      {
        category: "Travel protection",
        title: "Travel medical and trip delay insurance",
        detail: "Standard travel protection for multi day wellness trips.",
        cta: "View policy details",
        url: "https://safetywing.com/nomad-insurance?referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador",
        tag: "Affiliate partner",
      },
    ],
  },
  "boao-pilot": {
    title: "Hainan Boao Lecheng Pilot Zone Route",
    durationLabel: "5 to 10 days (30 day Hainan visa free for 59 countries)",
    budgetRange: "$2,500+ depending on specialized therapy",
    bestCities: ["Hainan (Boao)"],
    days: [
      {
        day: "Pre trip (21 days prior)",
        focus: "Eligibility screening and remote specialist evaluation",
        detail:
          "Submit pathology, imaging, and medication history to an accredited Boao Lecheng hospital international desk to confirm therapy availability before booking travel.",
      },
      {
        day: "Day 1",
        focus: "Fly into Haikou or Sanya and transfer to Boao",
        detail:
          "Enter Hainan under the 30 day visa free policy if eligible. Take the 45 minute high speed train from Haikou Meilan Airport directly to Boao Station.",
      },
      {
        day: "Day 2 to 5",
        focus: "In person assessment and scheduled treatment",
        detail:
          "Complete confirmatory lab work and specialist treatment inside the Lecheng Pilot Zone. Pay hospital billing offices directly.",
      },
      {
        day: "Day 6 to 8",
        focus: "Post treatment observation and coastal recovery",
        detail:
          "Remain nearby for follow up lab checks and receive bilingual follow up instructions for your home physician.",
      },
    ],
    affiliates: [
      {
        category: "Boao resort stays",
        title: "Quiet resorts and apartments inside Boao Lecheng",
        detail: "Compare coastal recovery stays within 10 minutes of partner hospitals.",
        cta: "Check Boao hotels",
        url: "https://www.trip.com/hotels/",
        tag: "Affiliate partner",
      },
      {
        category: "Connectivity",
        title: "Hainan and Mainland China eSIM",
        detail: "Reliable mobile data from Haikou airport straight through your hospital stay.",
        cta: "View eSIM plans",
        url: "https://airalo.tpo.li/ks8ppZvV",
        tag: "Affiliate partner",
      },
      {
        category: "Travel protection",
        title: "International travel insurance",
        detail: "Protect flights, baggage, and non planned medical emergencies.",
        cta: "Check comprehensive coverage",
        url: "https://explore.safetywing.com/nomad-insurance-complete?selectedPlan=NOMAD_INSURANCE_COMPLETE&referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador",
        tag: "Affiliate partner",
      },
    ],
  },
};

export const FAQS = [
  {
    q: "Can foreigners book top Chinese public hospitals without a Chinese ID card?",
    a: "Yes. Major Grade 3A hospitals in Beijing, Shanghai, and Guangzhou accept foreign passports inside their International Medical Departments (IMD). In Beijing, the official Jingtong mini program provides an English interface that supports passport registration and foreign credit cards. In Shanghai and other cities, contacting the hospital international desk by email or working with a bilingual escort is the most reliable path.",
  },
  {
    q: "Do I need a special medical visa to visit China for dental work, eye surgery, or a checkup?",
    a: "For short visits such as dental care, laser eye surgery, or executive health checkups, many visitors use China's unilateral visa free entry (30 days for eligible nationalities) or the 240 hour visa free transit policy. For longer or multi stage inpatient treatments, apply for a standard tourist (L) or medical purpose visa through the Chinese embassy or consulate in your country.",
  },
  {
    q: "How do I pay Chinese hospitals as an overseas visitor?",
    a: "International Medical Departments and accredited private hospitals accept Visa and Mastercard directly, and many support direct billing with global insurers. For everyday hospital pharmacies, taxis, and meals, bind your Visa or Mastercard to Alipay and WeChat Pay before you fly so you can pay smoothly everywhere.",
  },
  {
    q: "Is SinoCareRoute a hospital or a licensed medical provider?",
    a: "No. SinoCareRoute is an independent medical travel information guide and route planning platform. We do not diagnose conditions, prescribe treatment, or collect hospital medical fees. All clinical care is provided exclusively by licensed Chinese hospitals, and all medical bills should always be paid directly to the hospital's official cashier or corporate account.",
  },
  {
    q: "What is the difference between a public General Clinic and an International Medical Department?",
    a: "Standard public outpatient clinics cost $3 to $15 per visit but operate entirely in Mandarin with heavy crowds and no insurance paperwork. International Medical Departments inside the same Grade 3A hospitals charge $45 to $210 per consultation, offer shorter waits, access senior chief physicians, provide English coordination, and issue itemized receipts for overseas insurance claims.",
  },
  {
    q: "How much can international visitors realistically save compared to US, UK, or Australian private care?",
    a: "Depending on the procedure, total clinical costs in China are commonly 50% to 75% lower than private self pay rates in North America, Western Europe, or Australia. For example, a full executive screening with MRI and bloodwork typically runs $380 to $950, and accredited dental implants in Shenzhen typically range from $750 to $1,450 per tooth.",
  },
  {
    q: "Do I need a bilingual medical escort if I book an International Medical Department?",
    a: "For private international hospitals like Jiahui in Shanghai, English staff handle every step and an escort is optional. For public Grade 3A hospitals (even inside international wings), pharmacy pickups, imaging floors, and local app verifications often involve Chinese signage, making a bilingual medical escort very helpful for first time visitors.",
  },
  {
    q: "How does your free custom route and escort matching work?",
    a: "Submit your specialty, target city, and travel window through our request form. We review your itinerary needs and connect you with independent bilingual medical escorts or accredited private clinics that fit your request. You never pay SinoCareRoute for medical fees, and you decide freely whether to book any external service.",
  },
];
