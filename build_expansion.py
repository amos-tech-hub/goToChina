#!/usr/bin/env python3
"""
SinoCareRoute Traffic Expansion Generator (Option 1 + Option 2):
1. Interactive 2026 China Visa-Free & 240-Hour Transit Eligibility Checker (/visa/)
   + 15 high-volume Country Programmatic SEO Landing Pages (/visa/<slug>)
2. Real static multilingual SEO subdirectories:
   - Russian (/ru/ + 5 high-demand RU medical travel guides)
   - Arabic RTL (/ar/ + 5 high-demand AR medical travel guides)
3. Updates web/sitemap.xml (clean extensionless URLs) and web/llms.txt.

Run: python3 build_expansion.py
"""

import html
import json
from pathlib import Path

BASE_URL = "https://sinocareroute.com"
WEB_DIR = Path(__file__).parent / "web"

TRIP_URL = "https://www.trip.com/t/AL6lwznJTX2"
KLOOK_URL = "https://klook.tpo.li/57s2PZEy"
AIRALO_URL = "https://airalo.tpo.li/ks8ppZvV"
SW_ESSENTIAL = "https://safetywing.com/nomad-insurance?referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador"
SW_COMPLETE = "https://explore.safetywing.com/nomad-insurance-complete?selectedPlan=NOMAD_INSURANCE_COMPLETE&referenceID=26649691&campaign=adam999&utm_campaign=adam999&utm_source=26649691&utm_medium=Ambassador"

TRACKING_HEAD = """  <!-- Google tag (gtag.js) - GA4 -->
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

# 15 high-volume target passports for 2026 China visa-free & medical travel
COUNTRIES = [
    ("us-citizens", "United States", "US citizens", "240h_transit", "No (use 240h transit or 30d Hainan)", "Yes (up to 10 days with Country C ticket)", "Yes (30 days in Hainan)", "Fly US to Shanghai or Beijing, then onward to Hong Kong, Tokyo, or Seoul. Ideal for 4 to 7 day dental, eye surgery, or executive checkups."),
    ("uk-citizens", "United Kingdom", "UK citizens", "240h_transit", "Check latest unilateral updates; 240h transit confirmed", "Yes (up to 10 days with Country C ticket)", "Yes (30 days in Hainan)", "Direct London flights to Beijing, Shanghai, Chengdu, and Guangzhou pair cleanly with a Hong Kong onward leg for 240 hour visa free entry."),
    ("canadian-citizens", "Canada", "Canadian citizens", "240h_transit", "No (use 240h transit or 30d Hainan)", "Yes (up to 10 days with Country C ticket)", "Yes (30 days in Hainan)", "Vancouver and Toronto travelers commonly combine a 7 day Shanghai or Beijing checkup with a short Hong Kong or Tokyo onward leg."),
    ("australian-citizens", "Australia", "Australian citizens", "30d_unilateral", "Yes (30 days visa free round trip)", "Yes (also eligible for 240h transit)", "Yes (30 days in Hainan)", "Direct Sydney and Melbourne flights to Guangzhou, Shenzhen, Shanghai, and Chengdu allow effortless 30 day round trip dental, eye, and hospital visits."),
    ("german-citizens", "Germany", "German citizens", "30d_unilateral", "Yes (30 days visa free round trip)", "Yes (also eligible for 240h transit)", "Yes (30 days in Hainan)", "30 day visa free entry makes visiting Wuhan Tongji Hospital (German medical heritage), Shanghai Huashan, or Hangzhou JCI effortless."),
    ("french-citizens", "France", "French citizens", "30d_unilateral", "Yes (30 days visa free round trip)", "Yes (also eligible for 240h transit)", "Yes (30 days in Hainan)", "Direct Paris flights to Shanghai (Ruijin IMD has French speaking heritage) and Beijing with 30 days visa free."),
    ("russian-citizens", "Russia", "Russian citizens", "240h_transit", "Group visa free or 30d Hainan; check bilateral updates", "Yes (up to 10 days with Country C ticket)", "Yes (30 days in Hainan)", "Direct flights from Moscow and Vladivostok to Haikou/Sanya (30 day Hainan Boao visa free) and Beijing/Chengdu."),
    ("uae-citizens", "United Arab Emirates", "UAE citizens", "30d_mutual", "Yes (30 days mutual visa free)", "Yes", "Yes (30 days in Hainan)", "Direct Emirates and Etihad flights to Beijing, Shanghai, and Guangzhou with full 30 day mutual visa exemption."),
    ("saudi-citizens", "Saudi Arabia", "Saudi citizens", "30d_unilateral", "Yes (30 days visa free entry)", "Yes", "Yes (30 days in Hainan)", "Direct Riyadh and Jeddah flights to Beijing and Guangzhou for Grade 3A International Medical Departments and Hangzhou JCI care."),
    ("singapore-citizens", "Singapore", "Singaporean citizens", "30d_mutual", "Yes (30 days mutual visa free)", "Yes", "Yes (30 days in Hainan)", "Short 4 to 5 hour flights to Shenzhen, Guangzhou, Shanghai, and Hainan Boao with full 30 day mutual visa free access."),
    ("south-korean-citizens", "South Korea", "South Korean citizens", "30d_unilateral", "Yes (30 days visa free entry)", "Yes", "Yes (30 days in Hainan)", "2 hour flights from Seoul to Shanghai, Beijing, Hangzhou, and Nanjing for executive health checkups and TCM wellness."),
    ("japanese-citizens", "Japan", "Japanese citizens", "30d_unilateral", "Yes (30 days visa free entry)", "Yes", "Yes (30 days in Hainan)", "Quick direct flights from Tokyo and Osaka to Shanghai, Beijing, and Hangzhou for full body checkups and TCM care."),
    ("dutch-citizens", "Netherlands", "Dutch citizens", "30d_unilateral", "Yes (30 days visa free round trip)", "Yes", "Yes (30 days in Hainan)", "Direct Amsterdam flights to Beijing, Shanghai, Guangzhou, and Chengdu with 30 day visa free entry."),
    ("spanish-citizens", "Spain", "Spanish citizens", "30d_unilateral", "Yes (30 days visa free round trip)", "Yes", "Yes (30 days in Hainan)", "Direct Madrid and Barcelona connections to Beijing, Shanghai, and Shenzhen with 30 days visa free."),
    ("italian-citizens", "Italy", "Italian citizens", "30d_unilateral", "Yes (30 days visa free round trip)", "Yes", "Yes (30 days in Hainan)", "Direct Rome and Milan flights to Beijing, Shanghai, and Hangzhou with 30 days visa free."),
]

RU_GUIDES = [
    {
        "slug": "boao-lecheng-hainan",
        "title": "Боао Лечэн (Хайнань): гид по международной медицинской зоне 2026",
        "meta_desc": "Безвизовый въезд на Хайнань до 30 дней для граждан РФ, клиники Руйцзинь Хайнань и Хуаси Лечэн, цены и маршрут из аэропорта Хайкоу.",
        "city": "Хайнань (Боао)",
        "cost": "от $1,500",
        "stay": "5–14 дней",
        "img": "/images/hainan-boao.jpg",
        "en_url": f"{BASE_URL}/guides/hainan-boao-lecheng-medical-tourism-guide",
        "summary": "Зона Боао Лечэн на острове Хайнань — единственная медицинская пилотная зона Китая с ускоренным доступом к новейшим зарубежным препаратам и безвизовым въездом до 30 дней для граждан 59 стран, включая Россию.",
        "points": [
            ("Безвизовый режим Хайнаня 30 дней", "Граждане России могут прилететь прямым рейсом в Хайкоу или Санью и находиться на Хайнане без визы до 30 дней. От аэропорта Хайкоу Мэйлань до станции Боао скоростной поезд идет 45 минут."),
            ("Ключевые клиники зоны", "Филиал шанхайской клиники Руйцзинь (Ruijin Hainan Hospital), филиал клиники Хуаси (West China Lecheng) и Boao Super Hospital. Все медицинские счета оплачиваются напрямую в кассу клиники."),
            ("Предварительная проверка выписок", "За 2–3 недели до вылета отправьте переведенные гистологию и КТ/МРТ в международный отдел выбранной больницы, чтобы подтвердить наличие нужного протокола."),
        ],
    },
    {
        "slug": "beijing-pumch-guide",
        "title": "Пекинская больница Сехэ (PUMCH): как иностранцу записаться по паспорту",
        "meta_desc": "Пошаговая инструкция 2026 для иностранцев по записи в международное отделение Пекинской больницы Сехэ (PUMCH) через Jingtong (En) и реальные цены.",
        "city": "Пекин",
        "cost": "$85–$180 прием",
        "stay": "3–7 дней",
        "img": "/images/beijing-pumch.jpg",
        "en_url": f"{BASE_URL}/guides/beijing-pumch-international-department-guide",
        "summary": "Пекинская больница Сехэ (PUMCH, 北京协和医院) занимает 1 место в Китае по сложной диагностике, ревматологии и эндокринологии. Иностранцы записываются в Международное отделение (国际医疗部) по загранпаспорту.",
        "points": [
            ("Запись через мини-приложение Jingtong (京通)", "В WeChat или Alipay откройте Jingtong, нажмите кнопку En в правом верхнем углу, зарегистрируйте загранпаспорт и выберите International Medical Department (не общую поликлинику)."),
            ("Ориентиры цен 2026", "Прием ведущего специалиста стоит $85–$180, МРТ 3.0Т — $160–$240, развернутые анализы крови — $120–$260. Обследование занимает 2–4 дня вместо месяцев ожидания."),
            ("Оплата и чеки для страховки", "Международное отделение принимает карты и Alipay, а также выдает официальные чеки (fapiao) и выписки на английском языке."),
        ],
    },
    {
        "slug": "shenzhen-dental-implants",
        "title": "Имплантация зубов и коронки в Шэньчжэне: цены и клиники 2026",
        "meta_desc": "Гид по стоматологии в Шэньчжэне (Футянь и Лоху): импланты Straumann и Osstem от $750, 14 минут на поезде от Гонконга, пошаговый план поездки.",
        "city": "Шэньчжэнь",
        "cost": "$750–$1,450 имплант",
        "stay": "2–4 дня",
        "img": "/images/shenzhen-futian.jpg",
        "en_url": f"{BASE_URL}/guides/shenzhen-dental-implants-guide",
        "summary": "Шэньчжэнь (районы Футянь и Лоху) — главный центр стоматологического туризма юга Китая в 14 минутах езды на скоростном поезде от Гонконга.",
        "points": [
            ("Прозрачные цены 2026", "Корейский имплант Osstem с коронкой — $750–$980, швейцарский Straumann или Nobel Biocare — $1,150–$1,480, циркониевая коронка — $280–$520."),
            ("Как избежать скрытых доплат", "Запросите письменную смету до вылета с указанием бренда импланта, стоимости КТ 3D и включения финальной коронки в цену."),
            ("Сколько дней планировать", "Коронки и лечение каналов занимают 3–4 дня. Полная имплантация обычно требует 2 коротких визита с перерывом 3–4 месяца на приживление."),
        ],
    },
    {
        "slug": "shanghai-checkup-guide",
        "title": "Полный чекап организма в Шанхае за 1 утро: Руйцзинь, Хуашань, Цзяхуэй",
        "meta_desc": "Сравнение программ полного медицинского чекапа в Шанхае в 2026 году ($380–$1,250): КТ, МРТ, УЗИ и анализы крови за 3–4 часа с отчетом на английском.",
        "city": "Шанхай",
        "cost": "$380–$1,250 чекап",
        "stay": "2–4 дня",
        "img": "/images/shanghai-ruijin.jpg",
        "en_url": f"{BASE_URL}/guides/shanghai-full-body-checkup-guide",
        "summary": "В Шанхае комплексное обследование (кровь, УЗИ, низкодозовая КТ легких, МРТ) проходит в одном здании за 3–4 часа утром натощак.",
        "points": [
            ("Госбольницы 3А против частных", "Международные отделения Руйцзинь и Хуашань предлагают лучшую академическую диагностику от $380; частная Jiahui International (партнер MGH США) обеспечивает полностью англоязычный сервис и прямое списание по 40+ страховкам."),
            ("Удобно под 240-часовой транзит", "Маршрут занимает 3–4 дня и идеально укладывается в безвизовый транзит 240 часов (до 10 дней)."),
            ("Подготовка к чекапу", "Приходите натощак (8–10 часов без еды); базовые результаты готовы через 24–48 часов."),
        ],
    },
    {
        "slug": "tcm-rehab-beijing-chengdu",
        "title": "Больничная ТКМ и иглоукалывание в Пекине и Чэнду (2026)",
        "meta_desc": "Лечение позвоночника, хронической боли и реабилитация в государственных клиниках ТКМ: Гуаньаньмэнь (Пекин) и больница ТКМ Чэнду.",
        "city": "Пекин и Чэнду",
        "cost": "$35–$110 сеанс",
        "stay": "7–10 дней",
        "img": "/images/beijing-guanganmen.jpg",
        "en_url": f"{BASE_URL}/guides/china-tcm-rehab-beijing-chengdu-guide",
        "summary": "В отличие от туристических массажных салонов, государственные клиники ТКМ уровня 3А (Гуаньаньмэнь в Пекине и клиника ТКМ в Чэнду) сочетают МРТ-диагностику с дипломированными врачами акупунктуры и Туйна.",
        "points": [
            ("Оптимальная длительность курса", "Врачи рекомендуют 5–7 ежедневных утренних сеансов (поездка 7–10 дней) при болях в спине, невропатии и восстановлении после травм."),
            ("Травяные сборы и таможня", "Просите в аптеке клиники заводские гранулы (免煎颗粒) со списком ингредиентов на английском языке — их безопасно провозить через таможню."),
            ("Доступная стоимость", "Сеанс акупунктуры или лечебного массажа Туйна стоит $35–$85, прием профессора ТКМ — $45–$110."),
        ],
    },
]

AR_GUIDES = [
    {
        "slug": "beijing-pumch-guide",
        "title": "دليل حجز مستشفى بكين يونيون (PUMCH) القسم الدولي بجواز السفر 2026",
        "meta_desc": "خطوات حجز القسم الدولي في مستشفى بكين يونيون (PUMCH) للزوار الأجانب عبر تطبيق Jingtong باللغة الإنجليزية، والتكاليف التقريبية في 2026.",
        "city": "بكين",
        "cost": "$85 إلى $180 للاستشارة",
        "stay": "3 إلى 7 أيام",
        "img": "/images/beijing-pumch.jpg",
        "en_url": f"{BASE_URL}/guides/beijing-pumch-international-department-guide",
        "summary": "يعد مستشفى بكين يونيون (PUMCH) المصنف الأول في الصين للتشخيص الدقيق والأمراض النادرة والغدد الصماء، ويوفر قسماً دولياً مخصصاً يقبل جواز السفر الأجنبي والبطاقات الدولية.",
        "points": [
            ("الحجز عبر تطبيق Jingtong بالإنجليزية", "افتح WeChat أو Alipay وابحث عن Jingtong ثم اضغط على زر En في الأعلى للتسجيل بجواز السفر واختيار القسم الدولي (International Medical Department)."),
            ("تكاليف الاستشارة والفحوصات 2026", "استشارة الأخصائي $85 إلى $180، الرنين المغناطيسي 3.0T حوالي $160 إلى $240، وتنتهي معظم الفحوصات خلال 2 إلى 4 أيام."),
            ("الدفع المباشر والفواتير", "يقبل القسم الدولي بطاقات Visa و Mastercard ويوفر فواتير مفصلة بالإنجليزية للمطالبات التأمينية."),
        ],
    },
    {
        "slug": "hangzhou-jci-hospital",
        "title": "مستشفى سير ران ران شو في هانغتشو (معتمد من JCI الأمريكية) دليل 2026",
        "meta_desc": "أول مستشفى حكومي في الصين يحصل على اعتماد JCI الدولي للجودة: الجراحة الروبوتية والمناظير، 45 دقيقة بالقطار السريع من شنغهاي.",
        "city": "هانغتشو",
        "cost": "$80 إلى $170 للاستشارة",
        "stay": "3 إلى 7 أيام",
        "img": "/images/hangzhou-srrsh.jpg",
        "en_url": f"{BASE_URL}/guides/hangzhou-sir-run-run-shaw-jci-hospital-guide",
        "summary": "يعد مستشفى سير ران ران شو التابع لجامعة تشجيانغ أول مستشفى عام في البر الرئيسي الصيني يحصل على اعتماد اللجنة الدولية المشتركة (JCI) وفق المعايير الأمريكية.",
        "points": [
            ("معايير JCI الأمريكية والجراحة الروبوتية", "تأسس بالتعاون مع جامعة لوما ليندا الأمريكية، ويتميز بجراحات المناظير الدقيقة والروبوت الجراحي وأمراض القلب."),
            ("سهولة الوصول من شنغهاي", "يبعد 45 دقيقة فقط بالقطار السريع من محطة شنغهاي هونغتشياو، ويقع بجوار محطة مترو Qingling Road."),
            ("الدخول بدون تأشيرة لمواطني الخليج", "يستفيد مواطنو الإمارات والسعودية من دخول الصين بدون تأشيرة حتى 30 يوماً لرحلات العلاج والفحص."),
        ],
    },
    {
        "slug": "shanghai-executive-checkup",
        "title": "الفحص الطبي الشامل في شنغهاي خلال صباح واحد (رويجين وجياهوي 2026)",
        "meta_desc": "مقارنة باقات الفحص الطبي التنفيذي الشامل في شنغهاي ($380 إلى $1,250) مع الأشعة المقطعية والرنين المغناطيسي وتقارير إنجليزية.",
        "city": "شنغهاي",
        "cost": "$380 إلى $1,250",
        "stay": "2 إلى 4 أيام",
        "img": "/images/shanghai-ruijin.jpg",
        "en_url": f"{BASE_URL}/guides/shanghai-full-body-checkup-guide",
        "summary": "يمكن إتمام فحص شامل للدم والأشعة التلفزيونية والمقطعية والرنين المغناطيسي في شنغهاي خلال 3 إلى 4 ساعات في مبنى واحد.",
        "points": [
            ("مستشفى جياهوي الدولي مقابل رويجين", "يوفر مستشفى جياهوي (بالتعاون مع MGH الأمريكية) خدمة إنجليزية كاملة وتغطية مباشرة مع أكثر من 40 شركة تأمين عالمية، بينما يقدم قسم رويجين الدولي فحوصات دقيقة بتكلفة أقل."),
            ("الاستعداد للفحص", "يتطلب الصيام 8 إلى 10 ساعات قبل موعد الصباح، وتصدر التقارير الإنجليزية خلال 2 إلى 5 أيام عمل."),
            ("مناطق السكن القريبة", "الإقامة في جينغ آن أو شينتياندي تضعك على بعد دقائق من المستشفى."),
        ],
    },
    {
        "slug": "boao-lecheng-hainan",
        "title": "منطقة بواو ليتشنغ الطبية في هاينان: دليل العلاج المتقدم 2026",
        "meta_desc": "دليل الوصول إلى منطقة بواو ليتشنغ الطبية في هاينان بدخول بدون تأشيرة لمدة 30 يوماً لـ 59 دولة، وأهم المستشفيات المعتمدة.",
        "city": "هاينان (بواو)",
        "cost": "من $1,500",
        "stay": "5 إلى 14 يوماً",
        "img": "/images/hainan-boao.jpg",
        "en_url": f"{BASE_URL}/guides/hainan-boao-lecheng-medical-tourism-guide",
        "summary": "تتيح منطقة بواو ليتشنغ في جزيرة هاينان وصولاً مبكراً لأدوية الأورام والأجهزة الطبية المعتمدة عالمياً في بيئة استشفاء ساحلية هادئة.",
        "points": [
            ("دخول هاينان بدون تأشيرة 30 يوماً", "يشمل مواطني 59 دولة من بينها الإمارات والسعودية وقطر. القطار السريع من مطار هايكو إلى بواو يستغرق 45 دقيقة."),
            ("أبرز المستشفيات في المنطقة", "مستشفى رويجين هاينان ومستشفى غرب الصين ليتشنغ ومستشفى بواو سوبر."),
            ("مراجعة التقارير قبل السفر", "أرسل تقارير الأنسجة والأشعة قبل 2 إلى 3 أسابيع لتأكيد توفر العلاج والتكلفة الرسمية قبل حجز الطيران."),
        ],
    },
    {
        "slug": "payment-and-escort-guide",
        "title": "كيف يدفع الأجانب في مستشفيات الصين؟ البطاقات و Alipay والمرافق الطبي",
        "meta_desc": "دليل عملي لاستخدام Visa و Mastercard و Alipay في المستشفيات الصينية وتجنب رسوم 3% والحصول على فواتير التأمين.",
        "city": "جميع مدن الصين",
        "cost": "دفع مباشر للمستشفى",
        "stay": "تجهيز قبل السفر",
        "img": "/images/shanghai-huashan.jpg",
        "en_url": f"{BASE_URL}/guides/how-to-pay-chinese-hospitals-foreign-card",
        "summary": "احمِ ميزانيتك الطبية عبر ربط بطاقتك البنكية بتطبيق Alipay قبل السفر واستخدام البطاقة الفعلية للفواتير الكبيرة في المستشفى.",
        "points": [
            ("استخدم بطاقة Visa أو Mastercard للفواتير الكبيرة", "يفرض Alipay و WeChat Pay رسوماً بنسبة 3% على المعاملات الفردية فوق 200 يوان، لذا ادفع فواتير المستشفى الكبيرة بالبطاقة الفعلية في صندوق القسم الدولي."),
            ("قاعدة الدفع المباشر", "ادفع جميع الرسوم الطبية مباشرة لحساب المستشفى الرسمي فقط، ولا تحول تكاليف العلاج لأي وسيط شخصي."),
            ("المرافق الطبي ثنائي اللغة", "تتراوح تكلفة المرافق المستقل في المستشفيات الحكومية الكبرى بين $110 و $180 يومياً للمساعدة في التسجيل والصيدلية والترجمة."),
        ],
    },
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def render_visa_hub() -> str:
    country_cards = "\n".join(
        f"""        <a href="/visa/{slug}" class="card" style="gap:8px;">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
            <span class="title-3">{esc(name)}</span>
            <span class="tag tag-accent caption-4">{'30d Visa Free' if mode.startswith('30d') else '240h Transit'}</span>
          </div>
          <p class="caption-2 text-secondary">{esc(note)}</p>
        </a>"""
        for slug, name, _, mode, _, _, _, note in COUNTRIES
    )

    countries_json = json.dumps(
        [
            {
                "slug": c[0],
                "name": c[1],
                "mode": c[3],
                "unilateral": c[4],
                "transit240": c[5],
                "hainan30": c[6],
                "note": c[7],
            }
            for c in COUNTRIES
        ],
        ensure_ascii=False,
    )

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>2026 China Visa Free &amp; 240 Hour Transit Checker | SinoCareRoute</title>
  <meta name="description" content="Free interactive 2026 China visa free eligibility checker. Verify 30 day unilateral visa free entry, 240 hour visa free transit rules (Country A to China to Country C), and 30 day Hainan Boao entry by passport.">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{BASE_URL}/visa/">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap"></noscript>
  <link rel="stylesheet" href="/styles.css?v=20261204b">
{TRACKING_HEAD}
</head>
<body>
  <header class="nav-wrapper">
    <nav class="nav-bar" aria-label="Primary navigation">
      <a href="/" class="nav-brand">
        <img src="/favicon.svg" alt="SinoCareRoute mark" width="28" height="28">
        <span class="title-3">SinoCareRoute</span>
      </a>
      <div class="nav-links">
        <a href="/#guides" class="nav-link title-4">Hospitals</a>
        <a href="/visa/" class="nav-link title-4" aria-current="page">Visa checker</a>
        <a href="/guides/" class="nav-link title-4">City playbooks</a>
        <a href="/ru/" class="nav-link title-4">RU</a>
        <a href="/ar/" class="nav-link title-4">AR</a>
      </div>
      <div class="nav-actions">
        <a href="/#custom-route" class="btn btn-primary button-sm">Get custom route</a>
      </div>
    </nav>
  </header>

  <main style="padding-top:120px;padding-bottom:80px;">
    <div class="container" style="display:flex;flex-direction:column;gap:40px;">
      <header style="max-width:680px;display:flex;flex-direction:column;gap:16px;">
        <span class="caption-3 mono-data text-accent">FREE 2026 ENTRY ELIGIBILITY TOOL</span>
        <h1 class="heading-2 hero-heading">Can you enter China visa free in 2026?</h1>
        <p class="body-3 text-secondary">
          Select your passport and flight routing to check whether you qualify for 30 day visa free entry, 240 hour (10 day) visa free transit, or 30 day Hainan Boao entry.
        </p>
      </header>

      <section class="planner-shell" aria-label="Interactive visa eligibility checker">
        <div class="form-row">
          <div class="field-group">
            <label for="visa-passport" class="title-4">Your passport country</label>
            <select id="visa-passport" class="select-field body-6"></select>
          </div>
          <div class="field-group">
            <label for="visa-routing" class="title-4">Your flight routing</label>
            <select id="visa-routing" class="select-field body-6">
              <option value="roundtrip">Round trip (Home to China to Home)</option>
              <option value="transit">Transit via 3rd region (e.g. Home to China to Hong Kong / Tokyo / Seoul)</option>
              <option value="hainan">Direct to Hainan (Haikou or Sanya only)</option>
            </select>
          </div>
        </div>
        <div id="visa-result" aria-live="polite"></div>
      </section>

      <section style="display:flex;flex-direction:column;gap:20px;">
        <h2 class="heading-4">2026 China visa free guides by passport (15 countries)</h2>
        <div class="grid-3">
{country_cards}
        </div>
      </section>
    </div>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <p class="caption-2 text-secondary">SinoCareRoute · Verify final entry rules with your airline or Chinese embassy before flying. Affiliate links may earn a commission at no extra cost to you.</p>
        <div class="footer-links caption-1">
          <a href="/" class="footer-link">Home</a>
          <a href="/guides/" class="footer-link">Playbooks</a>
          <a href="/privacy" class="footer-link">Privacy</a>
          <a href="/terms" class="footer-link">Terms</a>
        </div>
      </div>
    </div>
  </footer>

  <script>
    const DATA = {countries_json};
    const pSel = document.getElementById("visa-passport");
    const rSel = document.getElementById("visa-routing");
    const out = document.getElementById("visa-result");

    pSel.innerHTML = DATA.map((c, i) => `<option value="${{i}}">${{c.name}}</option>`).join("");

    function render() {{
      const c = DATA[Number(pSel.value)] || DATA[0];
      const route = rSel.value;
      let verdict = "";
      let detail = "";

      if (route === "hainan") {{
        verdict = "Eligible: 30 Day Hainan Visa Free Entry";
        detail = `${{c.name}} passport holders qualify for up to 30 days visa free inside Hainan Province (including Boao Lecheng Medical Pilot Zone).`;
      }} else if (c.mode.startsWith("30d")) {{
        verdict = "Eligible: 30 Day Visa Free Entry (Round Trip Allowed)";
        detail = `${{c.name}} citizens can enter China visa free for up to 30 days on a direct round trip ticket without needing a third country transit leg.`;
      }} else if (route === "transit") {{
        verdict = "Eligible: 240 Hour (10 Day) Visa Free Transit";
        detail = `${{c.name}} citizens qualify for up to 240 hours (10 days) visa free across 24 approved provinces when flying Country A to China to Country C (Hong Kong, Macau, and Taiwan count as Country C).`;
      }} else {{
        verdict = "Action Needed: Add a 3rd Region Stop or Apply for an L Visa";
        detail = `${{c.name}} passports require a third country/region onward ticket (such as Hong Kong, Tokyo, or Seoul) to use the 240 hour visa free transit rule. Direct round trips require a standard Chinese visa.`;
      }}

      out.innerHTML = `
        <div class="card card-subtle" style="gap:12px;">
          <span class="caption-3 mono-data text-accent">2026 ELIGIBILITY RESULT</span>
          <h2 class="heading-5">${{verdict}}</h2>
          <p class="body-3 text-secondary">${{detail}}</p>
          <p class="caption-2 text-muted">${{c.note}}</p>
          <div style="display:flex;flex-wrap:wrap;gap:8px;padding-top:8px;">
            <a href="/visa/${{c.slug}}" class="btn btn-primary button-sm">Full ${{c.name}} guide</a>
            <a href="{TRIP_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm">Trip.com flights &amp; hotels</a>
            <a href="{AIRALO_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm">Airalo China eSIM</a>
            <a href="{SW_ESSENTIAL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm">SafetyWing insurance</a>
          </div>
        </div>
      `;
    }}

    pSel.addEventListener("change", render);
    rSel.addEventListener("change", render);
    render();
  </script>
</body>
</html>
"""


def render_country_page(c: tuple) -> str:
    slug, name, citizens, mode, unilateral, transit240, hainan30, note = c
    canonical = f"{BASE_URL}/visa/{slug}"
    headline = f"China 240 hour visa free transit and 30 day entry guide for {citizens} (2026)"
    desc = f"Updated 2026 China visa free entry rules for {citizens}: {unilateral}, 240 hour transit eligibility, Hainan Boao 30 day entry, Alipay foreign cards, and top hospitals."
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>China Visa Free &amp; Medical Travel Guide for {esc(citizens)} (2026) | SinoCareRoute</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap"></noscript>
  <link rel="stylesheet" href="/styles.css?v=20261204b">
{TRACKING_HEAD}
</head>
<body>
  <header class="nav-wrapper">
    <nav class="nav-bar" aria-label="Primary navigation">
      <a href="/" class="nav-brand">
        <img src="/favicon.svg" alt="SinoCareRoute mark" width="28" height="28">
        <span class="title-3">SinoCareRoute</span>
      </a>
      <div class="nav-links">
        <a href="/#guides" class="nav-link title-4">Hospitals</a>
        <a href="/visa/" class="nav-link title-4" aria-current="page">Visa checker</a>
        <a href="/guides/" class="nav-link title-4">City playbooks</a>
      </div>
      <div class="nav-actions">
        <a href="/#custom-route" class="btn btn-primary button-sm">Get custom route</a>
      </div>
    </nav>
  </header>

  <main style="padding-top:120px;padding-bottom:80px;">
    <div class="container" style="max-width:840px;display:flex;flex-direction:column;gap:32px;">
      <nav aria-label="Breadcrumb" class="caption-2 text-muted" style="display:flex;gap:8px;flex-wrap:wrap;">
        <a href="/" class="footer-link">Home</a><span>/</span>
        <a href="/visa/" class="footer-link">Visa checker</a><span>/</span>
        <span style="color:var(--ink-primary);">{esc(name)}</span>
      </nav>

      <header style="display:flex;flex-direction:column;gap:12px;">
        <span class="caption-3 mono-data text-accent">2026 ENTRY RULES · {esc(name.upper())}</span>
        <h1 class="heading-2">{esc(headline)}</h1>
        <p class="body-3 text-secondary">{esc(note)}</p>
      </header>

      <section class="card" style="gap:0;">
        <div class="spec-row"><span class="caption-4 spec-key">30 day unilateral / mutual visa free</span><span class="body-4 spec-val">{esc(unilateral)}</span></div>
        <div class="spec-row"><span class="caption-4 spec-key">240 hour (10 day) visa free transit</span><span class="body-4 text-accent spec-val">{esc(transit240)}</span></div>
        <div class="spec-row"><span class="caption-4 spec-key">Hainan Boao 30 day visa free</span><span class="body-4 spec-val">{esc(hainan30)}</span></div>
      </section>

      <section class="card card-subtle" style="gap:12px;">
        <h2 class="heading-5">Combining a {esc(name)} trip with Chinese healthcare</h2>
        <p class="body-6 text-secondary">
          Short stays of 3 to 10 days comfortably cover full body executive health checkups in Shanghai ($380 to $1,250), Shenzhen dental crowns or first stage implants ($750 to $1,450), Guangzhou SMILE eye surgery ($2,200 to $3,400), or Grade 3A International Medical Department workups in Beijing, Hangzhou (JCI), Chengdu, and Changsha.
        </p>
        <div style="display:flex;flex-wrap:wrap;gap:8px;">
          <a href="/guides/shenzhen-dental-implants-guide" class="btn btn-secondary button-sm">Shenzhen dental guide</a>
          <a href="/guides/shanghai-full-body-checkup-guide" class="btn btn-secondary button-sm">Shanghai checkup guide</a>
          <a href="/guides/beijing-pumch-international-department-guide" class="btn btn-secondary button-sm">Beijing PUMCH guide</a>
        </div>
      </section>

      <section class="affiliate-grid">
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">Flights &amp; hotels</span><h3 class="title-3" style="margin-top:4px;">Trip.com China stays</h3></div>
          <a href="{TRIP_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">Check Trip.com</a>
        </article>
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">China mobile data</span><h3 class="title-3" style="margin-top:4px;">Airalo China eSIM</h3></div>
          <a href="{AIRALO_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">View Airalo eSIM</a>
        </article>
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">Travel medical cover</span><h3 class="title-3" style="margin-top:4px;">SafetyWing Nomad</h3></div>
          <a href="{SW_ESSENTIAL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">Compare SafetyWing</a>
        </article>
      </section>
    </div>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <span class="caption-2 text-secondary">SinoCareRoute · Verify current visa rules with your airline prior to boarding.</span>
        <div class="footer-links caption-1">
          <a href="/visa/" class="footer-link">All countries</a>
          <a href="/" class="footer-link">Home</a>
          <a href="/terms" class="footer-link">Disclaimer</a>
        </div>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def render_localized_hub(lang: str, direction: str, title: str, subtitle: str, badge: str, guides: list[dict]) -> str:
    canonical = f"{BASE_URL}/{lang}/"
    cards = "\n".join(
        f"""        <a href="/{lang}/{g['slug']}" class="card" style="padding:16px;justify-content:space-between;">
          <div style="display:flex;flex-direction:column;gap:12px;">
            <figure class="hospital-media" style="margin:0;">
              <img src="{esc(g['img'])}" alt="{esc(g['title'])}" width="960" height="540" loading="lazy" decoding="async">
              <div class="media-badge-row">
                <span class="media-pill caption-3">{esc(g['city'])}</span>
                <span class="media-pill caption-4 mono-data">{esc(g['cost'])}</span>
              </div>
            </figure>
            <h2 class="title-2">{esc(g['title'])}</h2>
            <p class="body-6 text-secondary">{esc(g['summary'])}</p>
          </div>
          <span class="button-sm text-accent">{'Читать гид' if lang == 'ru' else 'اقرأ الدليل الكامل'}</span>
        </a>"""
        for g in guides
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)} | SinoCareRoute</title>
  <meta name="description" content="{esc(subtitle)}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{BASE_URL}/">
  <link rel="alternate" hreflang="ru" href="{BASE_URL}/ru/">
  <link rel="alternate" hreflang="ar" href="{BASE_URL}/ar/">
  <link rel="alternate" hreflang="x-default" href="{BASE_URL}/">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'">
  <link rel="stylesheet" href="/styles.css?v=20261204b">
{TRACKING_HEAD}
</head>
<body>
  <header class="nav-wrapper">
    <nav class="nav-bar" aria-label="Primary navigation">
      <a href="/{lang}/" class="nav-brand">
        <img src="/favicon.svg" alt="SinoCareRoute" width="28" height="28">
        <span class="title-3">SinoCareRoute</span>
      </a>
      <div class="nav-links">
        <a href="/" class="nav-link title-4">EN</a>
        <a href="/ru/" class="nav-link title-4" {'aria-current="page"' if lang == 'ru' else ''}>RU</a>
        <a href="/ar/" class="nav-link title-4" {'aria-current="page"' if lang == 'ar' else ''}>AR</a>
        <a href="/visa/" class="nav-link title-4">Visa 2026</a>
      </div>
      <div class="nav-actions">
        <a href="/#custom-route" class="btn btn-primary button-sm">{'Запросить маршрут' if lang == 'ru' else 'اطلب مسارك'}</a>
      </div>
    </nav>
  </header>

  <main style="padding-top:120px;padding-bottom:80px;">
    <div class="container" style="display:flex;flex-direction:column;gap:40px;">
      <header style="max-width:680px;display:flex;flex-direction:column;gap:16px;">
        <span class="caption-3 mono-data text-accent">{esc(badge)}</span>
        <h1 class="heading-2">{esc(title)}</h1>
        <p class="body-3 text-secondary">{esc(subtitle)}</p>
      </header>

      <div class="grid-2">
{cards}
      </div>

      <section class="affiliate-grid">
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">Trip.com</span><h3 class="title-3" style="margin-top:4px;">{'Отели рядом с клиниками Китая' if lang == 'ru' else 'فنادق قريبة من مستشفيات الصين'}</h3></div>
          <a href="{TRIP_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">Trip.com</a>
        </article>
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">Airalo eSIM</span><h3 class="title-3" style="margin-top:4px;">{'Интернет eSIM для Китая без VPN' if lang == 'ru' else 'شريحة إنترنت eSIM للصين'}</h3></div>
          <a href="{AIRALO_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">Airalo eSIM</a>
        </article>
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">SafetyWing</span><h3 class="title-3" style="margin-top:4px;">{'Туристическая медстраховка' if lang == 'ru' else 'تأمين السفر الطبي الدولي'}</h3></div>
          <a href="{SW_ESSENTIAL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">SafetyWing</a>
        </article>
      </section>
    </div>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <span class="caption-2 text-secondary">SinoCareRoute · Independent informational guide only. Affiliate links may earn a commission at no extra cost.</span>
        <div class="footer-links caption-1">
          <a href="/" class="footer-link">English</a>
          <a href="/ru/" class="footer-link">Русский</a>
          <a href="/ar/" class="footer-link">العربية</a>
        </div>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def render_localized_guide(lang: str, direction: str, g: dict) -> str:
    canonical = f"{BASE_URL}/{lang}/{g['slug']}"
    points_html = "\n".join(
        f"""        <article class="card" style="gap:8px;">
          <h2 class="heading-5">{esc(h)}</h2>
          <p class="body-3 text-secondary">{esc(b)}</p>
        </article>"""
        for h, b in g["points"]
    )
    sw_link = SW_COMPLETE if "boao" in g["slug"] else SW_ESSENTIAL

    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(g['title'])} | SinoCareRoute</title>
  <meta name="description" content="{esc(g['meta_desc'])}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="{lang}" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{esc(g['en_url'])}">
  <link rel="alternate" hreflang="x-default" href="{esc(g['en_url'])}">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'">
  <link rel="stylesheet" href="/styles.css?v=20261204b">
{TRACKING_HEAD}
</head>
<body>
  <header class="nav-wrapper">
    <nav class="nav-bar" aria-label="Primary navigation">
      <a href="/{lang}/" class="nav-brand">
        <img src="/favicon.svg" alt="SinoCareRoute" width="28" height="28">
        <span class="title-3">SinoCareRoute</span>
      </a>
      <div class="nav-links">
        <a href="/{lang}/" class="nav-link title-4">{'Все гиды' if lang == 'ru' else 'جميع الأدلة'}</a>
        <a href="/" class="nav-link title-4">English</a>
        <a href="/visa/" class="nav-link title-4">Visa 2026</a>
      </div>
      <div class="nav-actions">
        <a href="/#custom-route" class="btn btn-primary button-sm">{'Запросить маршрут' if lang == 'ru' else 'اطلب مسارك'}</a>
      </div>
    </nav>
  </header>

  <main style="padding-top:120px;padding-bottom:80px;">
    <div class="container" style="max-width:840px;display:flex;flex-direction:column;gap:32px;">
      <header style="display:flex;flex-direction:column;gap:12px;">
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <span class="tag tag-accent caption-3">{esc(g['city'])}</span>
          <span class="tag caption-3 mono-data">{esc(g['cost'])}</span>
          <span class="tag caption-3 mono-data">{esc(g['stay'])}</span>
        </div>
        <h1 class="heading-2">{esc(g['title'])}</h1>
        <p class="body-3 text-secondary">{esc(g['summary'])}</p>
      </header>

      <figure class="guide-hero-figure">
        <img src="{esc(g['img'])}" alt="{esc(g['title'])}" class="guide-hero-photo" width="960" height="540" loading="eager">
      </figure>

      <section style="display:flex;flex-direction:column;gap:20px;">
{points_html}
      </section>

      <section class="affiliate-grid">
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">Trip.com</span><h3 class="title-3" style="margin-top:4px;">{'Отели и авиабилеты' if lang == 'ru' else 'فنادق ورحلات الصين'}</h3></div>
          <a href="{TRIP_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">Trip.com</a>
        </article>
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">Airalo eSIM</span><h3 class="title-3" style="margin-top:4px;">{'eSIM для Китая' if lang == 'ru' else 'شريحة eSIM للصين'}</h3></div>
          <a href="{AIRALO_URL}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">Airalo</a>
        </article>
        <article class="affiliate-card">
          <div><span class="caption-3 text-accent">SafetyWing</span><h3 class="title-3" style="margin-top:4px;">{'Медстраховка' if lang == 'ru' else 'التأمين الطبي للسفر'}</h3></div>
          <a href="{sw_link}" target="_blank" rel="noopener noreferrer sponsored" class="btn btn-secondary button-sm" style="width:fit-content;">SafetyWing</a>
        </article>
      </section>

      <section class="card card-subtle" style="gap:12px;">
        <p class="body-6 text-secondary">
          {'Нужен индивидуальный маршрут или переводчик? Заполните форму на главной странице (оплата лечения всегда напрямую в кассу клиники).' if lang == 'ru' else 'هل تحتاج إلى مسار مخصص أو مرافق طبي؟ أرسل طلبك عبر الصفحة الرئيسية (الدفع الطبي دائماً مباشرة لصندوق المستشفى).'}
        </p>
        <div>
          <a href="/#custom-route" class="btn btn-primary button-sm">{'Перейти к заявке' if lang == 'ru' else 'انتقل إلى نموذج الطلب'}</a>
        </div>
      </section>
    </div>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <span class="caption-2 text-secondary">SinoCareRoute · Independent informational guide only.</span>
        <div class="footer-links caption-1">
          <a href="/{lang}/" class="footer-link">{'Все гиды' if lang == 'ru' else 'جميع الأدلة'}</a>
          <a href="{esc(g['en_url'])}" class="footer-link">English version</a>
        </div>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def update_sitemap_and_llms():
    """Append all new /visa/, /ru/, /ar/ clean URLs into web/sitemap.xml and web/llms.txt."""
    sitemap_path = WEB_DIR / "sitemap.xml"
    existing_xml = sitemap_path.read_text(encoding="utf-8")

    extra_urls = [
        (f"{BASE_URL}/visa/", "weekly", "0.95"),
        (f"{BASE_URL}/ru/", "weekly", "0.9"),
        (f"{BASE_URL}/ar/", "weekly", "0.9"),
    ]
    for c in COUNTRIES:
        extra_urls.append((f"{BASE_URL}/visa/{c[0]}", "monthly", "0.8"))
    for g in RU_GUIDES:
        extra_urls.append((f"{BASE_URL}/ru/{g['slug']}", "monthly", "0.8"))
    for g in AR_GUIDES:
        extra_urls.append((f"{BASE_URL}/ar/{g['slug']}", "monthly", "0.8"))

    blocks = []
    for u, freq, prio in extra_urls:
        if f"<loc>{u}</loc>" not in existing_xml:
            blocks.append(
                f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-14</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
            )

    if blocks:
        updated_xml = existing_xml.replace("</urlset>", "\n".join(blocks) + "\n</urlset>")
        sitemap_path.write_text(updated_xml, encoding="utf-8")

    # Append to llms.txt if not already present
    llms_path = WEB_DIR / "llms.txt"
    llms_text = llms_path.read_text(encoding="utf-8")
    if "## 2026 China Visa-Free Eligibility Checker" not in llms_text:
        extra_llms = [
            "",
            "## 2026 China Visa-Free Eligibility Checker & Country Guides",
            f"- [Interactive 2026 China Visa-Free Checker]({BASE_URL}/visa/): Check 30-day unilateral entry, 240-hour transit, and 30-day Hainan entry.",
        ]
        for c in COUNTRIES:
            extra_llms.append(f"- [China Visa-Free Guide for {c[2]}]({BASE_URL}/visa/{c[0]}): {c[4]} | 240h transit: {c[5]}.")
        extra_llms.extend([
            "",
            "## Multilingual Hubs",
            f"- [Russian China Medical Travel Hub (Русский)]({BASE_URL}/ru/): Boao Hainan, Beijing PUMCH, Shenzhen Dental, Shanghai Checkups, TCM Rehab.",
            f"- [Arabic China Medical Travel Hub (العربية)]({BASE_URL}/ar/): Beijing PUMCH, Hangzhou JCI, Shanghai Checkups, Boao Hainan, Payments & Escorts.",
        ])
        llms_path.write_text(llms_text.rstrip() + "\n" + "\n".join(extra_llms) + "\n", encoding="utf-8")


def main():
    visa_dir = WEB_DIR / "visa"
    ru_dir = WEB_DIR / "ru"
    ar_dir = WEB_DIR / "ar"
    for d in (visa_dir, ru_dir, ar_dir):
        d.mkdir(parents=True, exist_ok=True)

    (visa_dir / "index.html").write_text(render_visa_hub(), encoding="utf-8")
    for c in COUNTRIES:
        (visa_dir / f"{c[0]}.html").write_text(render_country_page(c), encoding="utf-8")

    (ru_dir / "index.html").write_text(
        render_localized_hub(
            "ru",
            "ltr",
            "Лечение и диагностика в Китае для иностранцев (2026)",
            "Независимые гиды по ведущим клиникам Китая на русском языке: Боао Хайнань (30 дней без визы), Пекин Сехэ, Шэньчжэнь стоматология, Шанхай чекап и ТКМ.",
            "SINOCAREROUTE · РУССКАЯ ВЕРСИЯ 2026",
            RU_GUIDES,
        ),
        encoding="utf-8",
    )
    for g in RU_GUIDES:
        (ru_dir / f"{g['slug']}.html").write_text(render_localized_guide("ru", "ltr", g), encoding="utf-8")

    (ar_dir / "index.html").write_text(
        render_localized_hub(
            "ar",
            "rtl",
            "دليل العلاج والفحص الطبي في الصين للزوار الدوليين (2026)",
            "أدلة مستقلة باللغة العربية لأفضل المستشفيات المعتمدة في الصين: بكين يونيون، هانغتشو JCI، شنغهاي، ومنطقة بواو الطبية في هاينان.",
            "SINOCAREROUTE · النسخة العربية 2026",
            AR_GUIDES,
        ),
        encoding="utf-8",
    )
    for g in AR_GUIDES:
        (ar_dir / f"{g['slug']}.html").write_text(render_localized_guide("ar", "rtl", g), encoding="utf-8")

    update_sitemap_and_llms()
    print(f"Generated: /visa/ + {len(COUNTRIES)} country pages, /ru/ + {len(RU_GUIDES)} RU guides, /ar/ + {len(AR_GUIDES)} AR guides")


if __name__ == "__main__":
    main()
