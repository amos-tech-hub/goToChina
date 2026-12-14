#!/usr/bin/env python3
"""
YardCurb Programmatic SEO Generator
Generates:
  - 14 English specialty tool landing pages in web/tools/
  - 2 English competitor alternative pages in web/vs/
  - 4 German pages in web/de/
  - 4 French pages in web/fr/
  - 4 Japanese pages in web/ja/
  - Tools Hub index page at web/tools/index.html
  - web/sitemap.xml, web/robots.txt, and web/llms.txt

Run: python3 build_seo_pages.py
After buying your domain, update BASE_URL below and re-run.
"""

from datetime import date
import html
import json
from pathlib import Path
from seo_expansion_data import build_expansion_pages

BASE_URL = "https://yardcurb.app"
WEB_DIR = Path(__file__).parent / "web"
LASTMOD = date.today().isoformat()

# Multilingual hreflang clusters linking equivalent EN / DE / FR / JA pages
HREFLANG_CLUSTERS = {
    "front-yard": {
        "en": "/tools/curb-appeal-ai",
        "de": "/de/vorgarten-gestalten-ki",
        "fr": "/fr/amenagement-jardin-ia",
        "es": "/es/diseno-jardines-ia",
        "ja": "/ja/gaikou-simulation-ai",
    },
    "exterior-paint": {
        "en": "/tools/exterior-paint-visualizer",
        "de": "/de/hausfassade-streichen-simulator-ki",
        "fr": "/fr/simulation-facade-maison-ia",
        "es": "/es/simulador-pintura-fachada-gratis",
        "ja": "/ja/gaiheki-tosou-simulation-ai",
    },
    "backyard": {
        "en": "/tools/backyard-fire-pit-design",
        "de": "/de/garten-planer-ki",
        "fr": "/fr/amenagement-jardin-ia",
        "es": "/es/diseno-patio-trasero-ia",
        "ja": "/ja/niwa-design-ai",
    },
    "patio": {
        "en": "/tools/small-patio-makeover",
        "de": "/de/terrasse-umgestalten-ki",
        "fr": "/fr/plan-terrasse-ia",
        "es": "/es/pergola-terraza-ia",
        "ja": "/ja/wood-deck-simulation-ai",
    },
    "low-maintenance": {
        "en": "/tools/low-maintenance-garden",
        "fr": "/fr/jardin-sans-entretien-ia",
        "es": "/es/jardin-bajo-mantenimiento-ia",
    },
}

SLUG_TO_CLUSTER = {
    "curb-appeal-ai": "front-yard",
    "vorgarten-gestalten-ki": "front-yard",
    "gaikou-simulation-ai": "front-yard",
    "exterior-paint-visualizer": "exterior-paint",
    "hausfassade-streichen-simulator-ki": "exterior-paint",
    "simulation-facade-maison-ia": "exterior-paint",
    "gaiheki-tosou-simulation-ai": "exterior-paint",
    "backyard-fire-pit-design": "backyard",
    "garten-planer-ki": "backyard",
    "amenagement-jardin-ia": "backyard",
    "niwa-design-ai": "backyard",
    "small-patio-makeover": "patio",
    "terrasse-umgestalten-ki": "patio",
    "plan-terrasse-ia": "patio",
    "wood-deck-simulation-ai": "patio",
    "low-maintenance-garden": "low-maintenance",
    "jardin-sans-entretien-ia": "low-maintenance",
    "diseno-jardines-ia": "front-yard",
    "simulador-pintura-fachada-gratis": "exterior-paint",
    "diseno-patio-trasero-ia": "backyard",
    "pergola-terraza-ia": "patio",
    "jardin-bajo-mantenimiento-ia": "low-maintenance",
}

GTM_SNIPPET = """  <!-- Google Tag Manager & GA4 -->
  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WC3VSBWL"></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-BZ3B79L468"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-BZ3B79L468');
  </script>"""

LOCALE_UI = {
    "en": {
        "nav_home": "Home",
        "nav_studio": "Studio",
        "nav_pricing": "Pricing",
        "nav_all": "All 30 tools",
        "cta_primary": "Open studio with this preset",
        "cta_sub": "2 free renders · No credit card · One time packs from $9",
        "before": "Before",
        "after": "After",
        "included_title": "What this preset locks and generates",
        "budget_title": "Typical DIY vs contractor planning ranges",
        "guide_title": "Before you start: practical planning checklist",
        "faq_title": "Common questions",
        "related_title": "Explore related outdoor tools",
        "back_home": "Back to YardCurb studio",
    },
    "de": {
        "nav_home": "Startseite",
        "nav_studio": "Studio",
        "nav_pricing": "Preise",
        "nav_all": "Alle 30 Tools",
        "cta_primary": "Kostenlos im Studio testen",
        "cta_sub": "2 Gratis Entwürfe · Keine Kreditkarte · Einmalzahlung ab 9 $",
        "before": "Vorher",
        "after": "Nachher",
        "included_title": "Was diese Vorlage beibehält und plant",
        "budget_title": "Typische DIY und Fachbetrieb Richtwerte",
        "guide_title": "Praxis Checkliste vor der Umsetzung",
        "faq_title": "Häufige Fragen",
        "related_title": "Weitere Garten und Fassaden Tools",
        "back_home": "Zurück zum YardCurb Studio",
    },
    "fr": {
        "nav_home": "Accueil",
        "nav_studio": "Studio",
        "nav_pricing": "Tarifs",
        "nav_all": "Les 30 outils",
        "cta_primary": "Ouvrir ce modèle dans le studio",
        "cta_sub": "2 rendus gratuits · Sans carte bancaire · Packs uniques dès 9 $",
        "before": "Avant",
        "after": "Après",
        "included_title": "Ce que ce réglage préserve et génère",
        "budget_title": "Fourchettes indicatives DIY et artisan",
        "guide_title": "Points clés avant de démarrer vos travaux",
        "faq_title": "Questions fréquentes",
        "related_title": "Autres outils jardin et façade",
        "back_home": "Retour au studio YardCurb",
    },
    "ja": {
        "nav_home": "ホーム",
        "nav_studio": "スタジオ",
        "nav_pricing": "料金",
        "nav_all": "全70ツール",
        "cta_primary": "この設定で無料シミュレーション",
        "cta_sub": "2回無料・クレカ不要・買い切りパック $9 から",
        "before": "施工前",
        "after": "シミュレーション後",
        "included_title": "このプリセットで維持・提案される内容",
        "budget_title": "DIYと業者依頼の目安費用",
        "guide_title": "失敗を防ぐための事前チェックポイント",
        "faq_title": "よくある質問",
        "related_title": "関連する外構・庭デザインツール",
        "back_home": "YardCurb スタジオに戻る",
    },
    "es": {
        "nav_home": "Inicio",
        "nav_studio": "Estudio",
        "nav_pricing": "Precios",
        "nav_all": "Todas las herramientas",
        "cta_primary": "Abrir en el estudio gratis",
        "cta_sub": "2 diseños gratis · Sin tarjeta · Pago único desde $9",
        "before": "Antes",
        "after": "Después",
        "included_title": "Qué conserva y genera esta plantilla",
        "budget_title": "Rangos típicos de presupuesto DIY vs profesional",
        "guide_title": "Consejos prácticos antes de comenzar",
        "faq_title": "Preguntas frecuentes",
        "related_title": "Otras herramientas de jardín y fachada",
        "back_home": "Volver al estudio YardCurb",
    },
}

PAGES = [
    # --- 14 English Tool Pages ---
    {
        "dir": "tools", "slug": "curb-appeal-ai", "lang": "en", "category": "Front yard & exterior",
        "keyword": "curb appeal designer",
        "h1": "AI curb appeal designer and app that keeps your house intact",
        "meta_title": "AI Curb Appeal Designer & App (2 Free Renders, No Subscription) | YardCurb",
        "meta_desc": "Upload a front of house photo to our online curb appeal designer. Preview landscaping, stone edging, native plants, and lighting without warping your roof or windows.",
        "lead": "Preview front yard landscaping, walkway borders, and foundation beds on your exact home before buying mulch or calling a crew.",
        "preset": {"area": "front-yard", "style": "modern-native", "elements": "pathway,lighting"},
        "diy_range": "$1,200 to $2,600", "pro_range": "$4,500 to $9,200",
        "highlights": [
            "Locks roof lines, garage doors, siding, and driveway edges so proportions stay honest.",
            "Pairs every curb appeal render with climate matched perennial shrubs and ornamental grasses.",
            "Pay once from $9 for 15 renders instead of getting trapped in an annual renewal.",
        ],
        "faqs": [
            ("Will the AI change my windows or roof shape?", "No. YardCurb uses a structure locking prompt pipeline, and every render includes one free reroll if an edge shifts."),
            ("What photo angle works best for curb appeal?", "Stand across the sidewalk or street in afternoon daylight so the full front facade and lawn fit cleanly in frame."),
            ("Do I need a subscription to download HD images?", "No. Start with 2 free renders and buy one time packs only if you want more variations."),
        ],
    },
    {
        "dir": "tools", "slug": "exterior-paint-visualizer", "lang": "en", "category": "Front yard & exterior",
        "keyword": "outdoor paint visualizer",
        "h1": "Free outdoor and house exterior paint color visualizer",
        "meta_title": "Free Outdoor & Exterior Paint Color Visualizer (SW & BM Codes) | YardCurb",
        "meta_desc": "Virtually paint your house exterior free (2 renders, no card). Test Sherwin-Williams Alabaster, Iron Ore, Urbane Bronze, and Benjamin Moore White Dove on your real photo.",
        "lead": "Compare official Sherwin-Williams and Benjamin Moore siding colors, matte dark window trim, shutters, and cedar porch accents on your actual elevation before ordering paint.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim"},
        "diy_range": "$550 to $1,100", "pro_range": "$3,800 to $7,500",
        "highlights": [
            "Preserves brick texture, lap siding seams, rooflines, and window mullions accurately.",
            "Test classic off white, dark charcoal trim, and warm cedar door finishes side by side.",
            "Includes rough exterior paint gallon and contractor labor cost bands for quick budgeting.",
        ],
        "faqs": [
            ("Can I test dark window trim on my existing siding?", "Yes. Enable the Charcoal trim chip in the studio to preview dark frames and matching shutters."),
            ("Does it work on two story suburban homes?", "Yes. Wide street view daytime photos produce the cleanest color transitions across two stories."),
            ("Can I show the output to my house painter?", "Yes. Download the unwatermarked render and print the summary sheet for your painting quote."),
        ],
    },
    {
        "dir": "tools", "slug": "brick-house-makeover", "lang": "en", "category": "Front yard & exterior",
        "keyword": "brick house exterior makeover ai",
        "h1": "Brick house exterior makeover visualizer",
        "meta_title": "Brick House Exterior Makeover AI Visualizer | YardCurb",
        "meta_desc": "Preview painted brick, limewash, dark trim, cedar shutters, and updated foundation beds on your brick home without altering brickwork geometry.",
        "lead": "See whether limewash, warm off white paint, dark bronze trim, or fresh native foundation beds modernize your brick facade best.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim,native-plants"},
        "diy_range": "$900 to $2,100", "pro_range": "$4,800 to $11,000",
        "highlights": [
            "Respects existing brick masonry lines, chimneys, and porch columns.",
            "Helps decide between painting brick versus keeping natural brick and upgrading trim plus landscaping.",
            "Generates evergreen boxwood and hydrangea foundation lists sized for your hardiness zone.",
        ],
        "faqs": [
            ("Can I keep the natural brick and only modernize the trim and plants?", "Yes. Select Front yard with Modern native style and Charcoal trim to leave brickwork untouched."),
            ("Will it punch fake windows into solid brick walls?", "Our prompts explicitly lock existing openings, and you get 1 free reroll if any geometry drifts."),
            ("How many looks can I test?", "You get 2 free renders upfront, or 15 renders in the $9 one time Homeowner pack."),
        ],
    },
    {
        "dir": "tools", "slug": "front-yard-xeriscape", "lang": "en", "category": "Front yard & exterior",
        "keyword": "front yard xeriscape design ai",
        "h1": "Front yard xeriscape AI planner with drought hardy plants",
        "meta_title": "Front Yard Xeriscape Design AI + Drought Plant List | YardCurb",
        "meta_desc": "Replace thirsty turf with gravel paths, boulders, agave, lavender, and native xeriscape beds on your real front yard photo plus USDA zone plant specs.",
        "lead": "Visualize water wise gravel paths, architectural boulders, and low water perennials on your exact front lawn to cut irrigation bills.",
        "preset": {"area": "front-yard", "style": "xeriscape", "elements": "pathway,native-plants"},
        "diy_range": "$1,400 to $3,200", "pro_range": "$5,200 to $11,500",
        "highlights": [
            "Swaps patchy turf for decomposed granite, stone edging, and drought tolerant native beds.",
            "Outputs climate matched water wise plant names (Russian sage, blue fescue, lavender, agave).",
            "Ideal for HOA approval packets and municipal turf rebate applications.",
        ],
        "faqs": [
            ("Can I use YardCurb renders for HOA landscape approval?", "Yes. Print the before and after visual along with the named plant list to speed up HOA architectural review."),
            ("Does it know my desert or western climate?", "Enter your 5 digit ZIP code so the plant list adapts to arid Zone 8 through Zone 10 conditions."),
            ("How much maintenance do xeriscape yards take?", "Most generated xeriscape plans estimate around 1.5 hours per month once established."),
        ],
    },
    {
        "dir": "tools", "slug": "modern-farmhouse-exterior", "lang": "en", "category": "Front yard & exterior",
        "keyword": "modern farmhouse exterior visualizer",
        "h1": "Modern farmhouse exterior visualizer for existing homes",
        "meta_title": "Modern Farmhouse Exterior AI Visualizer | YardCurb",
        "meta_desc": "Preview warm white siding, black window trim, cedar porch posts, and carriage lights on your existing home with structure locked AI.",
        "lead": "Test how warm off white siding, matte black trim, natural cedar accents, and structured evergreen beds transform a dated suburban elevation.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim,lighting"},
        "diy_range": "$1,100 to $2,400", "pro_range": "$5,500 to $12,000",
        "highlights": [
            "Adds black trim contrast, cedar accents, and modern sconces without changing roof pitch.",
            "Pairs exterior paint palettes with clean boxwood and white hydrangea foundation beds.",
            "Zero subscription required to compare multiple white and greige exterior tones.",
        ],
        "faqs": [
            ("Will it change my ranch or colonial house into a different building?", "No. The roofline, garage position, and window layout stay locked to your uploaded photo."),
            ("Can I preview a wood garage door?", "Yes. The Modern farmhouse preset pairs warm cedar garage and porch tones with dark trim."),
            ("How fast do renders finish?", "Most structure locked renders plus budget plans finish in about 15 seconds."),
        ],
    },
    {
        "dir": "tools", "slug": "backyard-fire-pit-design", "lang": "en", "category": "Backyard & patio",
        "keyword": "ai backyard design with fire pit",
        "h1": "AI backyard design with stone fire pit and seating",
        "meta_title": "AI Backyard Design With Fire Pit & Patio Visualizer | YardCurb",
        "meta_desc": "Upload a photo of your empty backyard and visualize a stone fire pit, flagstone patio, Adirondack chairs, and native fence borders in seconds.",
        "lead": "Turn a blank fenced lawn into a warm gathering zone with a circular stone fire pit, paver seating circle, and low maintenance perimeter shrubs.",
        "preset": {"area": "backyard", "style": "modern-native", "elements": "fire-pit,pathway,lighting"},
        "diy_range": "$1,800 to $3,600", "pro_range": "$6,000 to $13,500",
        "highlights": [
            "Respects your exact privacy fence height, back house wall, and existing mature trees.",
            "More realistic than retail AR overlays (Home Depot, Lowe's, Amazon): integrates the stone pit, paver patio, shadows, and border plantings seamlessly into your yard.",
            "Estimates fire pit kit, gravel base, paver circle, and lighting costs for DIY vs contractor.",
        ],
        "faqs": [
            ("Will the AI erase my wooden fence or neighbor trees?", "No. Structure locking preserves fence lines and background silhouettes so the scale stays realistic."),
            ("Can I combine a fire pit with a pergola?", "Yes. Toggle both Stone fire pit and Cedar pergola chips before clicking Generate."),
            ("Does the plan include a fire pit cost estimate?", "Yes. Selecting the fire pit element automatically adds a line item for kit and gravel base pricing."),
        ],
    },
    {
        "dir": "tools", "slug": "small-patio-makeover", "lang": "en", "category": "Backyard & patio",
        "keyword": "small backyard patio makeover ai",
        "h1": "Small backyard patio makeover AI visualizer",
        "meta_title": "Small Backyard Patio Makeover AI Visualizer | YardCurb",
        "meta_desc": "Redesign a plain concrete slab or compact townhome patio with pavers, planters, pergola shade, and warm lighting from one phone photo.",
        "lead": "Upgrade a narrow townhome courtyard or bare concrete slab into an outdoor dining and lounge spot scaled to compact footprints.",
        "preset": {"area": "patio", "style": "mediterranean", "elements": "pergola,lighting"},
        "diy_range": "$950 to $2,200", "pro_range": "$3,400 to $7,800",
        "highlights": [
            "Works cleanly on tight townhome patios, concrete pads, and side yards.",
            "Shows realistic planter sizing, paver patterns, and warm string or path lighting.",
            "One time $9 pack lets you test 15 layouts for the price of two coffees.",
        ],
        "faqs": [
            ("Does YardCurb work on small townhome courtyards?", "Yes. Stand in one corner facing diagonally across the patio so the AI sees the full floor slab and walls."),
            ("Can I test Mediterranean versus Japanese zen styles?", "Yes. Switch style chips in one click and compare both side by side."),
            ("Are credits locked to one photo?", "No. Use your one time credit pack across as many different photos and angles as you like."),
        ],
    },
    {
        "dir": "tools", "slug": "pool-landscape-design", "lang": "en", "category": "Backyard & patio",
        "keyword": "backyard pool landscape visualizer ai",
        "h1": "Backyard pool landscape visualizer for clean hardscapes",
        "meta_title": "Backyard Pool Landscape AI Visualizer | YardCurb",
        "meta_desc": "Visualize poolside pavers, privacy shrubs, ornamental grasses, and shade pergolas around your existing pool deck without distorting pool geometry.",
        "lead": "Frame your pool deck with non shedding evergreen shrubs, limestone pavers, and shaded lounge seating tailored to your climate zone.",
        "preset": {"area": "backyard", "style": "mediterranean", "elements": "pergola,native-plants,lighting"},
        "diy_range": "$1,900 to $4,200", "pro_range": "$6,500 to $15,000",
        "highlights": [
            "Keeps existing pool coping, water edge, and back patio doors locked in place.",
            "Prioritizes clean, low litter ornamental grasses and evergreens suited to poolside zones.",
            "Includes DIY material versus pro landscaping cost bands.",
        ],
        "faqs": [
            ("Will the AI distort my pool shape?", "Structure locking preserves existing hardscape edges, and a free reroll is built in if needed."),
            ("What plants work well near pools?", "Enter your ZIP code to get clean foliage perennials and evergreens that minimize leaf drop."),
            ("Can pool builders use this with clients?", "Yes. The $49 Pro Contractor pack grants commercial rights for 150 client renders."),
        ],
    },
    {
        "dir": "tools", "slug": "low-maintenance-garden", "lang": "en", "category": "Backyard & patio",
        "keyword": "low maintenance garden design ai",
        "h1": "Low maintenance garden AI planner with native plants",
        "meta_title": "Low Maintenance Garden Design AI + Native Plant List | YardCurb",
        "meta_desc": "Turn high maintenance lawn into hardy perennial beds, mulch borders, and native shrubs that take under 2 hours a month to care for.",
        "lead": "Cut weekend mowing and watering with hardy native perennials, clean steel or stone edging, and evergreen structure matched to your ZIP code.",
        "preset": {"area": "front-yard", "style": "modern-native", "elements": "native-plants,pathway"},
        "diy_range": "$900 to $2,100", "pro_range": "$3,200 to $6,800",
        "highlights": [
            "Focuses on hardy perennials and ornamental grasses that return every spring.",
            "Lists water needs and estimated monthly upkeep hours right inside your project sheet.",
            "Simple one time packs with zero recurring monthly charges.",
        ],
        "faqs": [
            ("How do I know the suggested plants will survive winter?", "Enter your ZIP code or city so YardCurb matches your USDA or regional hardiness zone."),
            ("Can I keep a small patch of grass for kids or dogs?", "Yes. Modern native style keeps functional turf while replacing awkward edges with clean mulch beds."),
            ("Is the plant list printable?", "Yes. Click Print plant plan to save a clean PDF or paper checklist for your local nursery."),
        ],
    },
    {
        "dir": "tools", "slug": "pergola-deck-visualizer", "lang": "en", "category": "Backyard & patio",
        "keyword": "pergola and deck visualizer ai",
        "h1": "Pergola and deck visualizer on your real backyard",
        "meta_title": "AI Pergola and Deck Visualizer (Pay Once) | YardCurb",
        "meta_desc": "Preview a cedar pergola, composite deck extension, and outdoor seating on your real back wall photo before buying lumber or kits.",
        "lead": "Check how a natural cedar pergola and shaded patio zone balance your back elevation before ordering a kit or pouring footings.",
        "preset": {"area": "patio", "style": "modern-native", "elements": "pergola,lighting"},
        "diy_range": "$2,100 to $3,900", "pro_range": "$5,800 to $12,500",
        "highlights": [
            "Preserves back sliding doors, siding, and roofline clearance accurately.",
            "Adds realistic cedar pergola kit and concrete footing estimates to your budget breakdown.",
            "Compare open patio versus shaded pergola designs in minutes.",
        ],
        "faqs": [
            ("Does the budget include pergola kit costs?", "Yes. When Cedar pergola is selected, the plan includes DIY kit and contractor install ranges."),
            ("Can I preview warm string lighting under the pergola?", "Yes. Keep Brass path lights enabled to preview warm evening ambiance."),
            ("Is there any subscription required?", "Never. Buy a one time pack only if you need more than the 2 free renders."),
        ],
    },
    {
        "dir": "tools", "slug": "airbnb-outdoor-makeover", "lang": "en", "category": "Pro & commercial",
        "keyword": "airbnb outdoor space makeover ai",
        "h1": "Airbnb outdoor space makeover visualizer for higher ADR",
        "meta_title": "Airbnb Outdoor Space Makeover AI Visualizer | YardCurb",
        "meta_desc": "Turn a plain short term rental patio or backyard into a high converting fire pit and pergola lounge with realistic DIY budget ranges.",
        "lead": "Plan photogenic outdoor amenities like stone fire pits, cedar shade, and warm lighting that lift listing clicks and nightly rates.",
        "preset": {"area": "backyard", "style": "mediterranean", "elements": "fire-pit,pergola,lighting"},
        "diy_range": "$2,200 to $4,500", "pro_range": "$6,500 to $14,000",
        "highlights": [
            "Focuses on high ROI guest amenities: fire pit circles, string lights, and low upkeep planters.",
            "Gives you a clear DIY material cost sheet to weigh against projected nightly rate gains.",
            "Commercial presentation rights available in the $49 one time Pro pack.",
        ],
        "faqs": [
            ("Can I test multiple rental properties on one credit pack?", "Yes. Credits stay in your account forever and work across any number of properties."),
            ("Are the designs realistic enough to actually build?", "Yes. Structure lock keeps your real yard footprint so you do not plan features that cannot fit."),
            ("Do I get a shopping and budget guide?", "Every render pairs with plant names and DIY versus contractor material estimates."),
        ],
    },
    {
        "dir": "tools", "slug": "real-estate-exterior-ai", "lang": "en", "category": "Pro & commercial",
        "keyword": "real estate exterior virtual renovation",
        "h1": "Real estate exterior virtual renovation that stays honest",
        "meta_title": "Real Estate Exterior Virtual Renovation AI | YardCurb",
        "meta_desc": "Help buyers picture refreshed curb appeal, paint, and lawn cleanup without altering structural walls, windows, or property boundaries.",
        "lead": "Show prospective buyers achievable exterior paint and landscaping potential while keeping every architectural line truthful to the listing.",
        "preset": {"area": "front-yard", "style": "modern-farmhouse", "elements": "pathway,native-plants"},
        "diy_range": "$1,300 to $2,800", "pro_range": "$4,800 to $9,800",
        "highlights": [
            "Locks roof geometry, window placement, and driveway width to avoid misleading buyers.",
            "Fast 15 second turnaround with clean unwatermarked downloads on paid packs.",
            "Commercial client presentation rights included in the $49 Pro pack (150 renders).",
        ],
        "faqs": [
            ("Why is structure lock important for real estate agents?", "Buyers and brokerages push back when AI alters walls or room sizes. Locking geometry keeps concepts ethical and achievable."),
            ("How much does each render cost on the Pro pack?", "$49 for 150 renders works out to $0.33 per image with zero monthly fee."),
            ("Can I pair the render with a renovation estimate for buyers?", "Yes. Print the DIY and contractor range sheet to hand out at open houses."),
        ],
    },
    {
        "dir": "tools", "slug": "landscape-contractor-tool", "lang": "en", "category": "Pro & commercial",
        "keyword": "landscape contractor design visualizer",
        "h1": "Landscape contractor visualizer for fast client approvals",
        "meta_title": "Landscape Contractor AI Design Visualizer (No Monthly Fee) | YardCurb",
        "meta_desc": "Close landscaping quotes faster by showing homeowners before and after visuals on their real yard plus a climate matched plant list.",
        "lead": "Walk onto a bid, snap one phone photo, and send the homeowner two clean visual concepts plus a plant spec before competitors reply.",
        "preset": {"area": "front-yard", "style": "modern-native", "elements": "pathway,lighting,native-plants"},
        "diy_range": "$1,400 to $2,900", "pro_range": "$5,200 to $10,500",
        "highlights": [
            "Generates client ready before and after visuals in 15 seconds on mobile or desktop.",
            "150 commercial renders for $49 one time with no idle off season subscription bills.",
            "Free reroll button protects your credits when a tricky camera angle needs a second pass.",
        ],
        "faqs": [
            ("Do I have to pay during winter off season?", "No. Buy a 150 credit Pro pack once for $49 and your credits never expire."),
            ("Can I legally send these images in client proposals?", "Yes. The Pro Contractor pack explicitly includes commercial client presentation rights."),
            ("Does it replace CAD blueprints?", "No. Use YardCurb for rapid concept sign off and upselling lighting or hardscapes before drafting full plans."),
        ],
    },
    {
        "dir": "tools", "slug": "free-backyard-ai", "lang": "en", "category": "Backyard & patio",
        "keyword": "free backyard design ai without credit card",
        "h1": "Free backyard design AI with no credit card required",
        "meta_title": "Free Backyard Design AI (No Credit Card Needed) | YardCurb",
        "meta_desc": "Try 2 free structure locked backyard redesigns with zero credit card upfront. Compare before and after sliders and get a climate plant list.",
        "lead": "Upload a photo of your backyard and test two real AI concepts plus a zone matched plant list before deciding if you ever want more credits.",
        "preset": {"area": "backyard", "style": "modern-native", "elements": "fire-pit,lighting"},
        "diy_range": "$1,500 to $3,100", "pro_range": "$5,400 to $11,200",
        "highlights": [
            "Zero credit card form blocking your first two renders.",
            "If you want more designs later, one time packs start at just $9 for 15 images.",
            "Includes both the interactive comparison slider and climate plant guide.",
        ],
        "faqs": [
            ("Is a credit card really not required to start?", "Correct. Sign in with an email or test the interactive studio directly with 2 free renders."),
            ("Will I get billed automatically later?", "Impossible. We do not collect a card for free renders and we do not sell recurring subscriptions."),
            ("What file formats can I upload?", "Standard JPG, PNG, and WebP photos from any iPhone or Android camera under 10 MB."),
        ],
    },
    {
        "dir": "tools", "slug": "online-patio-design", "lang": "en", "category": "Backyard & patio",
        "keyword": "online patio design",
        "h1": "Online patio design visualizer from your backyard photo",
        "meta_title": "Free Online Patio Design Visualizer & Budget Planner | YardCurb",
        "meta_desc": "Design your patio online from one real photo. Preview flagstone pavers, cedar pergolas, fire pits, and warm lighting with instant DIY vs contractor cost estimates.",
        "lead": "Skip clunky 3D drag and drop floor planners. Upload a daytime photo of your backyard slab or lawn and generate realistic patio layouts in 15 seconds.",
        "preset": {"area": "patio", "style": "modern-native", "elements": "pergola,pathway,lighting"},
        "diy_range": "$1,400 to $3,400", "pro_range": "$4,800 to $11,000",
        "highlights": [
            "Works directly in your browser on phone or desktop with zero CAD learning curve.",
            "Locks your existing back house wall, sliding doors, and fence perimeter so proportions stay honest.",
            "Exports a 1 page HOA and contractor PDF brief plus shareable partner vote board.",
        ],
        "faqs": [
            ("How is YardCurb different from 3D online patio planners?", "Instead of building a cartoonish 3D model from scratch, YardCurb edits your actual backyard photo so you see true daylight, shadows, and exact house scale."),
            ("Can I try online patio design for free?", "Yes. Start with 2 free structure locked renders with no credit card required."),
            ("Does it estimate paver and pergola costs?", "Every render pairs with DIY material ranges and pro install ranges tailored to your selected elements."),
        ],
    },
    {
        "dir": "tools", "slug": "virtually-paint-house-exterior-free", "lang": "en", "category": "Front yard & exterior",
        "keyword": "virtually paint your house exterior free",
        "h1": "Virtually paint your house exterior free with real paint codes",
        "meta_title": "Virtually Paint Your House Exterior Free (Sherwin-Williams & BM) | YardCurb",
        "meta_desc": "Upload a photo of your home to virtually paint your house exterior free (2 renders, no card). Preview real Sherwin-Williams and Benjamin Moore body, trim, and door pairings.",
        "lead": "Test real exterior siding, trim, shutter, and front door paint pairings on your exact house photo before spending thousands on an exterior paint crew.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim"},
        "diy_range": "$550 to $1,200", "pro_range": "$3,800 to $8,200",
        "highlights": [
            "Built in Sherwin-Williams (SW 7008 Alabaster, SW 7069 Iron Ore, SW 7048 Urbane Bronze) and Benjamin Moore (OC-17 White Dove, HC-154 Hale Navy) presets.",
            "Outputs an official paint specification card showing body satin and trim semi gloss finishes.",
            "2 free renders upfront with zero subscription trap; one time packs start at $9 for 15 colors.",
        ],
        "faqs": [
            ("Is it really free to virtually paint my house exterior?", "Yes. Sign in with your email to claim 2 free renders with no credit card required."),
            ("Can I compare 3 different exterior paint colors side by side?", "Yes. Save up to 4 rendered color palettes to a shareable vote board so your family or HOA can vote on their favorite."),
            ("Will the AI change my brick, windows, or roofline?", "No. Architecture stays locked, and every render includes 1 free reroll if an edge shifts."),
        ],
    },
    # --- 2 English Comparison / Alternative Pages ---
    {
        "dir": "vs", "slug": "neighborbrite-alternative", "lang": "en", "category": "Alternatives",
        "keyword": "neighborbrite alternative no subscription",
        "h1": "YardCurb vs Neighborbrite: visual concepts plus a real plant plan",
        "meta_title": "Neighborbrite Alternative With Plant Lists & No Subscription | YardCurb",
        "meta_desc": "Looking for a Neighborbrite alternative? YardCurb adds structure locked exterior editing, climate zone plant and budget lists, and one time credit packs.",
        "lead": "Keep the fast browser workflow you like, and add what Neighborbrite leaves out: climate matched plant names, DIY vs contractor budgets, and one time pricing.",
        "preset": {"area": "front-yard", "style": "modern-native", "elements": "pathway,native-plants"},
        "diy_range": "$1,360 to $2,400", "pro_range": "$4,800 to $8,600",
        "highlights": [
            "Adds an actionable USDA hardiness zone plant list and material cost table to every render.",
            "Handles both yard landscaping and house exterior paint or trim changes cleanly.",
            "One time credit packs ($9 to $49) instead of recurring monthly pro plans.",
        ],
        "faqs": [
            ("How is YardCurb different from Neighborbrite?", "Neighborbrite outputs mood board visuals only. YardCurb pairs every render with climate matched plant names, DIY cost ranges, and a free structure reroll."),
            ("Can I test YardCurb free first?", "Yes. You get 2 free renders with no credit card required."),
            ("Does YardCurb keep my house architecture intact?", "Yes. Structure locking prompts explicitly preserve rooflines, windows, and fence boundaries."),
        ],
    },
    {
        "dir": "vs", "slug": "homedesigns-ai-alternative", "lang": "en", "category": "Alternatives",
        "keyword": "homedesigns ai alternative pay as you go",
        "h1": "HomeDesigns AI alternative with one time packs and structure lock",
        "meta_title": "HomeDesigns AI Alternative (Pay Once, No Auto Renewal) | YardCurb",
        "meta_desc": "Skip $27 to $37 monthly subscriptions and warped exterior renders. YardCurb offers structure locked yard and facade AI with one time packs from $9.",
        "lead": "Built for homeowners tired of hitting a subscription paywall right after uploading a photo or losing credits on distorted exterior renders.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim,pathway"},
        "diy_range": "$1,250 to $2,500", "pro_range": "$4,900 to $9,600",
        "highlights": [
            "No $29 to $37 monthly subscription or surprise annual renewal charges.",
            "Dedicated outdoor and exterior prompt pipeline avoids random windows or warped roofs.",
            "1 free reroll per generation so you never pay for an AI glitch.",
        ],
        "faqs": [
            ("Why switch from a monthly home design subscription?", "Most homeowners redesign a yard once every few years. Paying $9 once for 15 renders saves hundreds compared to an annual plan."),
            ("What if an exterior render still looks off?", "Click Free structure reroll once per generation at zero credit cost."),
            ("Are unused credit packs refundable?", "Yes. Unused packs can be refunded in full within 14 days."),
        ],
    },
    # --- 4 German Blue-Ocean Pages (/de/) ---
    {
        "dir": "de", "slug": "garten-planer-ki", "lang": "de", "category": "Deutsch",
        "keyword": "garten planer ki",
        "h1": "Garten Planer KI aus Ihrem eigenen Foto ohne Abo",
        "meta_title": "Garten Planer KI mit Foto & Pflanzenliste (Kein Abo) | YardCurb",
        "meta_desc": "Laden Sie ein Foto Ihres Gartens hoch. Erhalten Sie realistische KI Gartenideen mit passender Pflanzenliste und Kostenrahmen als Einmalpaket.",
        "lead": "Sehen Sie in 15 Sekunden neue Beete, Natursteinwege und Sitzplätze direkt in Ihrem echten Garten, ohne Hauswände oder Zäune zu verzerren.",
        "preset": {"area": "backyard", "style": "modern-native", "elements": "pathway,native-plants"},
        "diy_range": "1.200 € bis 2.500 €", "pro_range": "4.500 € bis 9.000 €",
        "highlights": [
            "Hausfassade, Fenster, Dach und Grundstücksgrenzen bleiben exakt erhalten.",
            "Jeder Entwurf enthält winterharte Pflanzenempfehlungen für Ihr lokales Klima.",
            "Kein laufendes Abo: Einmalpaket ab 9 $ für 15 Entwürfe, Guthaben verfällt nie.",
        ],
        "faqs": [
            ("Schließe ich ein automatisches Abo ab?", "Nein. YardCurb bietet ausschließlich Einmalpakete ohne automatische Verlängerung."),
            ("Was passiert, wenn die KI eine Wand verändert?", "Pro Entwurf steht Ihnen ein kostenloser zweiter Versuch (Free Reroll) ohne Guthabenabzug zu."),
            ("Funktioniert der Planer für europäische Klimazonen?", "Ja. Geben Sie einfach Ihre Stadt wie München, Berlin oder Hamburg ein."),
        ],
    },
    {
        "dir": "de", "slug": "vorgarten-gestalten-ki", "lang": "de", "category": "Deutsch",
        "keyword": "vorgarten gestalten ki",
        "h1": "Vorgarten gestalten mit KI und pflegeleichten Stauden",
        "meta_title": "Vorgarten gestalten KI Simulator ohne Abo | YardCurb",
        "meta_desc": "Vorgarten per Foto modern und pflegeleicht umgestalten: Naturstein, Gräser, Lavendel und Wegbeleuchtung realistisch vorab testen.",
        "lead": "Vergleichen Sie moderne Kiesbeete, Ziergräser und Natursteinwege direkt vor Ihrem Eingang, inklusive geschätzter Materialkosten.",
        "preset": {"area": "front-yard", "style": "modern-native", "elements": "pathway,lighting"},
        "diy_range": "950 € bis 2.100 €", "pro_range": "3.400 € bis 7.200 €",
        "highlights": [
            "Ideal für den Umbau von Schottergärten zu pflegeleichten Staudenbeeten.",
            "Einfahrt, Haustür und Fenster bleiben unverändert an ihrer Position.",
            "2 kostenlose Testentwürfe ohne Angabe einer Kreditkarte.",
        ],
        "faqs": [
            ("Eignet sich das Tool für schmale Reihenhaus Vorgärten?", "Ja. Fotografieren Sie den Vorgarten bei Tageslicht frontal von der Straße."),
            ("Erhalte ich konkrete Pflanzennamen?", "Ja. Zu jedem Bild gibt es eine übersichtliche Liste winterharter Pflanzen."),
            ("Kann ich den Entwurf ausdrucken?", "Ja. Über den Druckbutton erstellen Sie direkt eine kompakte Projektübersicht."),
        ],
    },
    {
        "dir": "de", "slug": "hausfassade-streichen-simulator-ki", "lang": "de", "category": "Deutsch",
        "keyword": "hausfassade streichen simulator ki",
        "h1": "Hausfassade streichen Simulator mit KI vom eigenen Foto",
        "meta_title": "Hausfassade streichen Simulator KI (Einmalzahlung) | YardCurb",
        "meta_desc": "Testen Sie Fassadenfarben, anthrazitfarbene Fensterrahmen und Holz Akzente an Ihrem echten Hausfoto bevor der Maler kommt.",
        "lead": "Probieren Sie warmes Weiß, Greige, dunkle Akzente und passende Vorgartenbepflanzung direkt an Ihrer eigenen Hausfassade aus.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim"},
        "diy_range": "600 € bis 1.300 €", "pro_range": "3.800 € bis 8.200 €",
        "highlights": [
            "Dachform, Fensterpositionen und Putzstruktur bleiben originalgetreu erhalten.",
            "Direkter Vorher Nachher Schieberegler für die Abstimmung mit Familie oder Maler.",
            "Keine Abo Falle, sondern transparente Einmalpakete ab 9 $.",
        ],
        "faqs": [
            ("Funktioniert der Simulator auch bei Klinker oder Putzfassaden?", "Ja. Die Architektur und Fassadenstruktur werden im Prompt fest verankert."),
            ("Wie viele Farbvarianten kann ich testen?", "Sie starten mit 2 kostenlosen Versuchen und können bei Bedarf 15 oder 45 Credits einmalig nachkaufen."),
            ("Bleiben meine Hausfotos privat?", "Ja. Ihre Uploads werden nicht veröffentlicht oder verkauft."),
        ],
    },
    {
        "dir": "de", "slug": "terrasse-umgestalten-ki", "lang": "de", "category": "Deutsch",
        "keyword": "terrasse umgestalten ki",
        "h1": "Terrasse umgestalten mit KI: Pergola, Platten und Licht",
        "meta_title": "Terrasse umgestalten KI Planer mit Foto | YardCurb",
        "meta_desc": "Visualisieren Sie neue Terrassenplatten, Holzpergola, Feuerschale und Kübelpflanzen direkt auf Ihrem echten Terrassenfoto.",
        "lead": "Verwandeln Sie eine schlichte Beton oder Steinterrasse in einen gemütlichen Außenbereich mit Pergola, Naturstein und warmem Licht.",
        "preset": {"area": "patio", "style": "mediterranean", "elements": "pergola,lighting"},
        "diy_range": "1.400 € bis 3.200 €", "pro_range": "4.800 € bis 10.500 €",
        "highlights": [
            "Berücksichtigt vorhandene Terrassentüren, Hauswand und Sichtschutz.",
            "Enthält grobe DIY und Handwerker Kostenrahmen für Pergola und Belag.",
            "Schnelle Ergebnisse in rund 15 Sekunden direkt im Browser.",
        ],
        "faqs": [
            ("Kann ich eine Holzpergola direkt einplanen?", "Ja. Aktivieren Sie einfach den Baustein Cedar pergola vor der Generierung."),
            ("Muss ich eine App installieren?", "Nein. YardCurb läuft komplett im Browser auf Smartphone und Desktop."),
            ("Gibt es versteckte monatliche Gebühren?", "Nein, nur einmalige Guthabenpakete ohne Ablaufdatum."),
        ],
    },
    # --- 4 French Blue-Ocean Pages (/fr/) ---
    {
        "dir": "fr", "slug": "amenagement-jardin-ia", "lang": "fr", "category": "Français",
        "keyword": "aménagement jardin ia",
        "h1": "Aménagement jardin IA sur photo sans abonnement",
        "meta_title": "Aménagement Jardin IA sur Photo + Liste Plantes (Sans Abonnement) | YardCurb",
        "meta_desc": "Importez une photo de votre jardin et visualisez un aménagement paysager réaliste avec plantes adaptées au climat et budget indicatif.",
        "lead": "Visualisez massifs, allées en pierre et coins détente sur votre vrai terrain en 15 secondes, sans déformer votre maison ni vos clôtures.",
        "preset": {"area": "backyard", "style": "modern-native", "elements": "pathway,native-plants"},
        "diy_range": "1 200 € à 2 600 €", "pro_range": "4 500 € à 9 200 €",
        "highlights": [
            "Architecture, toiture, fenêtres et murs de clôture strictement conservés.",
            "Liste de plantes vivaces adaptées à votre ville plus estimation des matériaux.",
            "Paiement unique dès 9 $ pour 15 rendus, sans renouvellement automatique.",
        ],
        "faqs": [
            ("Y a t il un abonnement mensuel caché ?", "Jamais. Tous nos packs de crédits sont en paiement unique et n expirent pas."),
            ("Que faire si l IA modifie un mur ou une fenêtre ?", "Chaque rendu inclut une régénération gratuite (Free reroll) sans consommer de crédit."),
            ("Puis je essayer gratuitement ?", "Oui, 2 rendus gratuits sont inclus sans carte bancaire."),
        ],
    },
    {
        "dir": "fr", "slug": "simulation-facade-maison-ia", "lang": "fr", "category": "Français",
        "keyword": "simulation façade maison gratuit ia",
        "h1": "Simulation façade maison IA gratuit à partir de votre photo",
        "meta_title": "Simulation Façade Maison IA Gratuit sur Photo (Sans Abonnement) | YardCurb",
        "meta_desc": "Simulation façade maison IA gratuit (2 essais sans carte). Testez ravalement, teinte d enduit, menuiseries gris anthracite et massifs sur votre vraie maison.",
        "lead": "Comparez gratuitement teintes d enduit, volets sombres, touches bois et bordures végétales sur votre vraie façade avant de valider un devis.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim"},
        "diy_range": "650 € à 1 400 €", "pro_range": "4 000 € à 8 800 €",
        "highlights": [
            "Respecte les ouvertures, la pente du toit et la perspective de votre photo.",
            "Curseur Avant / Après interactif pour comparer immédiatement les teintes.",
            "Idéal pour préparer une déclaration préalable ou un devis façade.",
        ],
        "faqs": [
            ("Le simulateur conserve t il mes fenêtres et ma toiture ?", "Oui. Notre pipeline verrouille la géométrie du bâtiment existant."),
            ("Combien coûte un pack complet ?", "Le pack 15 rendus est à 9 $ en paiement unique, sans engagement."),
            ("Mes photos restent elles privées ?", "Oui, vos photos ne sont ni publiées ni revendues."),
        ],
    },
    {
        "dir": "fr", "slug": "plan-terrasse-ia", "lang": "fr", "category": "Français",
        "keyword": "plan terrasse ia",
        "h1": "Plan terrasse IA avec pergola, dallage et éclairage",
        "meta_title": "Plan Terrasse IA sur Photo avec Pergola & Budget | YardCurb",
        "meta_desc": "Transformez une dalle béton ou une petite terrasse en espace détente avec pergola bois, dalles pierre et plantes résistantes.",
        "lead": "Projetez une pergola bois, un revêtement en pierre naturelle et un éclairage chaleureux directement sur votre terrasse existante.",
        "preset": {"area": "patio", "style": "mediterranean", "elements": "pergola,lighting"},
        "diy_range": "1 300 € à 3 000 €", "pro_range": "4 600 € à 9 800 €",
        "highlights": [
            "Adapté aux petites cours de ville comme aux grandes terrasses de maison.",
            "Inclut une estimation DIY et artisan pour la pergola et le dallage.",
            "Téléchargement propre et fiche projet imprimable.",
        ],
        "faqs": [
            ("Puis je tester le style méditerranéen et le style zen ?", "Oui, changez simplement de style dans le studio en un clic."),
            ("Faut il entrer une carte bancaire pour tester ?", "Non, 2 essais gratuits sont disponibles immédiatement."),
            ("Les crédits achetés ont ils une date limite ?", "Non, vos crédits restent valables sans limite de durée."),
        ],
    },
    {
        "dir": "fr", "slug": "jardin-sans-entretien-ia", "lang": "fr", "category": "Français",
        "keyword": "jardin sans entretien ia",
        "h1": "Jardin sans entretien IA avec plantes résistantes à la sécheresse",
        "meta_title": "Jardin Sans Entretien IA & Plantes Sèches | YardCurb",
        "meta_desc": "Remplacez une pelouse gourmande en eau par du gravier, des graminées, de la lavande et des vivaces faciles à vivre sur votre vraie photo.",
        "lead": "Créez un jardin sec et élégant avec allées minérales, lavande, sauge et graminées qui demandent moins de 2 heures par mois.",
        "preset": {"area": "front-yard", "style": "xeriscape", "elements": "pathway,native-plants"},
        "diy_range": "1 100 € à 2 400 €", "pro_range": "4 200 € à 8 500 €",
        "highlights": [
            "Sélectionne des espèces sobres en eau adaptées à votre région.",
            "Affiche le temps d entretien mensuel estimé et le coût des fournitures.",
            "Aucune souscription obligatoire.",
        ],
        "faqs": [
            ("Quelles plantes sont proposées pour un jardin sec ?", "Graminées, lavande, sauge de Russie, fétuque bleue et arbustes persistants selon votre zone."),
            ("Puis je imprimer la liste pour la pépinière ?", "Oui, le bouton d impression génère une fiche claire prête à emporter."),
            ("Combien de temps prend un rendu ?", "Environ 15 secondes."),
        ],
    },
    # --- 4 Japanese Blue-Ocean Pages (/ja/) ---
    {
        "dir": "ja", "slug": "niwa-design-ai", "lang": "ja", "category": "日本語",
        "keyword": "庭 デザイン AI",
        "h1": "自宅の写真から庭デザインをAIシミュレーション（買い切り・サブスクなし）",
        "meta_title": "庭 デザイン AI シミュレーション｜自宅写真＋植栽リスト【買い切り】YardCurb",
        "meta_desc": "自宅の庭写真をアップロードするだけで、建物の形を崩さずモダンな庭デザインと地域に合う植栽・概算予算を15秒で提案。サブスク不要の買い切りパック。",
        "lead": "スマホで撮った庭や玄関前の写真から、建物・窓・フェンスの位置を保ったまま自然な外構・植栽デザインと予算目安を作成します。",
        "preset": {"area": "backyard", "style": "japanese-zen", "elements": "pathway,lighting"},
        "diy_range": "約15万円〜35万円", "pro_range": "約60万円〜130万円",
        "highlights": [
            "屋根・窓・外壁・境界フェンスを勝手に変えない構造ロック設計。",
            "日本の気候に合う低木・下草リストとDIY/業者の概算費用を自動出力。",
            "解約忘れの心配がない買い切りクレジット制（15回 $9〜、有効期限なし）。",
        ],
        "faqs": [
            ("月額サブスクリプションに自動更新されますか？", "いいえ。YardCurbは完全買い切りパックのみで、自動更新は一切ありません。"),
            ("AIが建物の形を変えてしまった場合は？", "1画像につき1回、クレジット消費なしで無料再生成（Free reroll）ができます。"),
            ("まずは無料で試せますか？", "はい、クレジットカード登録なしで2回まで無料でお試しいただけます。"),
        ],
    },
    {
        "dir": "ja", "slug": "gaikou-simulation-ai", "lang": "ja", "category": "日本語",
        "keyword": "外構 シミュレーション AI",
        "h1": "外構シミュレーションAI｜アプローチ・植栽・照明を自宅写真で確認",
        "meta_title": "外構 シミュレーション AI｜自宅写真でアプローチ・門周りを比較 | YardCurb",
        "meta_desc": "新築・リフォームの外構計画を自宅写真でシミュレーション。石畳アプローチ、植栽、フットライトの完成イメージを業者見積もり前に確認。",
        "lead": "外構業者へ見積もりを依頼する前に、石畳アプローチやシンボルツリー、足元照明のバランスをビフォーアフターで確認できます。",
        "preset": {"area": "front-yard", "style": "modern-native", "elements": "pathway,lighting"},
        "diy_range": "約18万円〜40万円", "pro_range": "約70万円〜150万円",
        "highlights": [
            "駐車場や玄関ドアの位置を維持したまま、アプローチと植栽帯のみを自然に刷新。",
            "ビフォーアフター比較スライダーで家族や外構業者とイメージを共有可能。",
            "買い切りパックなので必要なタイミングだけ低コストで利用できます。",
        ],
        "faqs": [
            ("狭小地や日本の戸建て住宅でも使えますか？", "はい。昼間に道路側から建物全体と玄関前が入るように撮ると最も精度が高くなります。"),
            ("外構業者へのイメージ共有に使えますか？", "はい。高画質画像をダウンロードし、植栽・予算シートと一緒にそのまま共有できます。"),
            ("生成にはどれくらい時間がかかりますか？", "通常15秒ほどで比較画像とプランが表示されます。"),
        ],
    },
    {
        "dir": "ja", "slug": "gaiheki-tosou-simulation-ai", "lang": "ja", "category": "日本語",
        "keyword": "外壁塗装 シミュレーション 無料 AI",
        "h1": "外壁塗装シミュレーション無料AI｜自宅写真で色選びの失敗を防ぐ",
        "meta_title": "外壁塗装 シミュレーション 無料 AI｜自宅写真で配色比較（2回無料・登録簡単）YardCurb",
        "meta_desc": "一戸建ての外壁塗装シミュレーション（シュミレーション）を自宅で無料体験。オフホワイト・チャコールグレー・木目アクセントを自宅写真のままリアルに比較。",
        "lead": "色見本帳だけでは分からない日中の見え方を、自宅写真のまま無料で外壁塗装シミュレーション（シュミレーション）比較。窓枠・屋根・玄関との相性を塗る前に確認できます。",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim"},
        "diy_range": "参考材料 約10万〜20万円", "pro_range": "塗装工事 約75万〜140万円",
        "highlights": [
            "窓の数や屋根の形状を保ったまま、外壁色・サッシ周り・玄関アクセントを変更。",
            "オフホワイト×チャコール、木目アクセントなど人気配色をすぐ比較。",
            "塗装業者との打ち合わせ用シートとしてそのまま印刷可能。",
        ],
        "faqs": [
            ("サイディングやモルタル外壁でも対応できますか？", "はい。昼間の明るい正面写真であれば質感を生かしたまま色味を比較できます。"),
            ("何パターンくらい試せますか？", "無料2回のほか、$9の買い切りパックで15パターンまで自由に比較できます。"),
            ("アップロードした自宅写真は公開されますか？", "いいえ。生成処理のみに使用され、外部に公開されることはありません。"),
        ],
    },
    {
        "dir": "ja", "slug": "wood-deck-simulation-ai", "lang": "ja", "category": "日本語",
        "keyword": "ウッドデッキ シミュレーション AI",
        "h1": "ウッドデッキ・パーゴラ AIシミュレーション",
        "meta_title": "ウッドデッキ シミュレーション AI｜自宅の庭写真で設置イメージ確認 | YardCurb",
        "meta_desc": "掃き出し窓の前にウッドデッキや木製パーゴラを設置したイメージを自宅写真でAIシミュレーション。DIYと業者依頼の目安費用も表示。",
        "lead": "殺風景な土や芝生の庭に、天然木風のパーゴラやデッキ空間、間接照明を置いた完成イメージを施工前にリアルに確認できます。",
        "preset": {"area": "patio", "style": "modern-native", "elements": "pergola,lighting"},
        "diy_range": "約25万円〜50万円", "pro_range": "約70万円〜150万円",
        "highlights": [
            "掃き出し窓や隣家フェンスとの距離感を崩さずデッキ・パーゴラを配置。",
            "DIYキットと業者施工それぞれの概算レンジを自動提示。",
            "クレジット無期限の買い切りプランで安心。",
        ],
        "faqs": [
            ("パーゴラや照明も一緒に試せますか？", "はい、スタジオでパーゴラと照明チップをオンにするだけで反映されます。"),
            ("スマホだけで完結しますか？", "はい、アプリのインストール不要でスマホのブラウザからそのまま使えます。"),
            ("無料枠の後に勝手に課金されませんか？", "カード登録不要のため、自動的に課金されることは絶対にありません。"),
        ],
    },
]


def render_page(page: dict, related: list[dict]) -> str:
    ui = LOCALE_UI[page["lang"]]
    url_path = f"/{page['dir']}/{page['slug']}"
    canonical = f"{BASE_URL}{url_path}"
    preset = page["preset"]
    studio_href = (
        f"/?area={preset['area']}&style={preset['style']}&elements={preset['elements']}#studio"
    )
    if preset["area"] in ("backyard", "patio"):
        before_img = "/images/backyard-before.jpg"
        after_img = "/images/backyard-after.jpg"
    elif preset["area"] == "exterior":
        before_img = "/images/front-before.jpg"
        after_img = "/images/exterior-after.jpg"
    else:
        before_img = "/images/front-before.jpg"
        after_img = "/images/front-after.jpg"

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in page["faqs"]
        ],
    }
    crumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "YardCurb", "item": f"{BASE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": page["category"], "item": f"{BASE_URL}/tools/"},
            {"@type": "ListItem", "position": 3, "name": page["h1"], "item": canonical},
        ],
    }
    app_ld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": f"YardCurb — {page['h1']}",
        "applicationCategory": "DesignApplication",
        "operatingSystem": "Web",
        "inLanguage": page["lang"],
        "url": canonical,
        "image": f"{BASE_URL}{after_img}",
        "offers": {
            "@type": "AggregateOffer",
            "lowPrice": "0.00",
            "highPrice": "49.00",
            "priceCurrency": "USD",
            "offerCount": "4",
        },
    }

    cluster_key = SLUG_TO_CLUSTER.get(page["slug"])
    hreflang_lines = []
    if cluster_key:
        cluster = HREFLANG_CLUSTERS[cluster_key]
        for lang_code, rel_path in cluster.items():
            hreflang_lines.append(
                f'  <link rel="alternate" hreflang="{lang_code}" href="{BASE_URL}{rel_path}">'
            )
        hreflang_lines.append(
            f'  <link rel="alternate" hreflang="x-default" href="{BASE_URL}{cluster.get("en", url_path)}">'
        )
    hreflang_html = "\n".join(hreflang_lines)

    highlights_html = "\n".join(
        f'          <li class="body-5" style="display:flex;gap:var(--s-75);"><span class="text-accent">✓</span><span>{html.escape(h)}</span></li>'
        for h in page["highlights"]
    )
    faqs_html = "\n".join(
        f"""          <details class="faq-item">
            <summary class="title-3">{html.escape(q)}</summary>
            <div class="faq-answer body-5">{html.escape(a)}</div>
          </details>"""
        for q, a in page["faqs"]
    )
    related_html = "\n".join(
        f"""          <a href="/{r['dir']}/{r['slug']}" class="card" style="gap:var(--s-75);">
            <span class="caption-4 text-accent">{html.escape(r['category'])}</span>
            <span class="title-3">{html.escape(r['h1'])}</span>
          </a>"""
        for r in related
    )

    # Unique per-page editorial planning checklist (eliminates thin/duplicate canonical flags in GSC)
    area_tips = {
        "en": {
            "front-yard": f"When planning {page['keyword']}, measure walkway clearance (at least 42 to 48 inches wide) and keep foundation shrubs 18 inches off siding to prevent moisture damage. Pair evergreen structure with 2 to 3 repeating native perennials for year round curb appeal within {page['diy_range']} DIY materials.",
            "exterior": f"Before committing to {page['keyword']}, always test two large sample boards on both the sunny and shaded elevations of your house. Exterior light washes out paint by roughly one shade compared to indoor chips, so checking trim contrast against your roof shingles prevents a costly repaint (typical pro quotes run {page['pro_range']}).",
            "backyard": f"For {page['keyword']}, confirm local setback distances from wood fences and overhead tree canopies before ordering stone or lumber. Leave at least 36 inches of seating clearance around fire pits or dining tables, and stage hardscape base prep first so planting beds stay clean (DIY budgets typically span {page['diy_range']}).",
            "patio": f"When laying out {page['keyword']}, verify slope drainage away from your foundation (1/4 inch drop per foot) and check sliding door swing clearance before setting pergola posts or pavers. Comparing 2 to 3 layouts on a YardCurb vote board helps align budgets ({page['diy_range']} DIY vs {page['pro_range']} pro) before buying materials.",
        },
        "de": {
            "front-yard": f"Für {page['keyword']} empfiehlt sich ein mindestens 110 cm breiter Zugangsweg sowie ein Abstand von rund 40 cm zwischen Sträuchern und Hauswand, damit die Fassade trocken bleibt. Typische Materialkosten im Eigenbau liegen bei {page['diy_range']}.",
            "exterior": f"Prüfen Sie bei {page['keyword']} Farbtöne immer bei direkter Sonne und im Schatten, da Außenfarben im Tageslicht deutlich heller wirken als auf Farbkarten. Mit der Vorher Nachher Ansicht stimmen Sie Angebote ({page['pro_range']}) sicher mit dem Maler ab.",
            "backyard": f"Achten Sie bei {page['keyword']} auf Grenzabstände zu Nachbarzäunen, Entwässerung und klare Laufwege rund um Sitzplätze. Eine strukturierte Vorplanung spart erfahrungsgemäß deutliche Korrekturkosten im Bereich von {page['diy_range']}.",
            "patio": f"Planen Sie bei {page['keyword']} ein Gefälle von etwa 2 % vom Haus weg sowie ausreichend Platz für Terrassentüren und Pergola Fundamente. So lassen sich DIY Budget ({page['diy_range']}) und Fachbetrieb ({page['pro_range']}) realistisch vergleichen.",
        },
        "fr": {
            "front-yard": f"Pour réussir votre projet {page['keyword']}, prévoyez une allée d au moins 1,10 m de large et laissez 40 cm entre les plantations et le crépi pour préserver l étanchéité. Les matériaux en DIY se situent généralement entre {page['diy_range']}.",
            "exterior": f"Avant de lancer un projet {page['keyword']}, vérifiez le PLU de votre commune pour les teintes autorisées et comparez les nuances à la lumière du matin et de l après midi. Un rendu réaliste facilite vos devis ({page['pro_range']}).",
            "backyard": f"Pour {page['keyword']}, pensez d abord aux circulations, aux zones d ombre en fin de journée et au drainage avant de commander dalles ou végétaux. Budget indicatif matériaux : {page['diy_range']}.",
            "patio": f"Lors d un projet {page['keyword']}, vérifiez la pente d évacuation d eau (2 %) et l ouverture des baies vitrées avant de poser une pergola ou un dallage. Comparez facilement les fourchettes DIY ({page['diy_range']}) et artisan ({page['pro_range']}).",
        },
        "es": {
            "front-yard": f"Al planificar {page['keyword']}, deja un paso libre de al menos 110 cm y separa los arbustos 40 cm de la pared para evitar humedad. El presupuesto típico en materiales DIY es de {page['diy_range']}.",
            "exterior": f"Antes de decidir en {page['keyword']}, recuerda que la luz solar exterior aclara la pintura aproximadamente un tono respecto al muestrario. Compara tus opciones sobre tu casa real antes de pedir presupuesto ({page['pro_range']}).",
            "backyard": f"En proyectos de {page['keyword']}, define primero el drenaje, las zonas de sombra y el espacio libre alrededor de mesas o fogones. Materiales DIY estimados: {page['diy_range']}.",
            "patio": f"Al diseñar {page['keyword']}, confirma una pendiente del 2% hacia afuera de la casa y el espacio libre de puertas antes de instalar pérgolas o adoquines ({page['diy_range']} DIY vs {page['pro_range']} profesional).",
        },
        "ja": {
            "front-yard": f"{page['keyword']}を進める際は、玄関アプローチの有効幅（100〜120cm目安）と雨天時の水はけ、外壁から30cm以上の植栽スペース確保がポイントです。DIY材料の目安は{page['diy_range']}、業者依頼は{page['pro_range']}です。",
            "exterior": f"{page['keyword']}では、小さな色見本帳より太陽光の下で明るく見えやすい「面積効果」に注意が必要です。屋根色やサッシ枠とのバランスを事前に写真で確認してから塗装業者（目安{page['pro_range']}）へ相談すると失敗を防げます。",
            "backyard": f"{page['keyword']}では、隣地境界フェンスとの距離や掃き出し窓からの動線、日当たりを先に整理しておくと資材の無駄が減ります。DIYなら{page['diy_range']}、外構業者なら{page['pro_range']}が一般的な目安です。",
            "patio": f"{page['keyword']}を計画する際は、掃き出し窓の開閉クリアランスと基礎・排水勾配を事前に確認しておきましょう。YardCurbの比較画像と予算目安（DIY {page['diy_range']}／施工 {page['pro_range']}）を家族会議や相見積もりにそのまま活用できます。",
        },
    }
    guide_paragraph = area_tips.get(page["lang"], area_tips["en"]).get(
        preset["area"], area_tips["en"]["front-yard"]
    )

    return f"""<!DOCTYPE html>
<html lang="{page['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(page['meta_title'])}</title>
  <meta name="description" content="{html.escape(page['meta_desc'])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{canonical}">
{hreflang_html}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="YardCurb">
  <meta property="og:title" content="{html.escape(page['meta_title'])}">
  <meta property="og:description" content="{html.escape(page['meta_desc'])}">
  <meta property="og:image" content="{BASE_URL}{after_img}">
  <meta property="og:url" content="{canonical}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(page['meta_title'])}">
  <meta name="twitter:description" content="{html.escape(page['meta_desc'])}">
  <meta name="twitter:image" content="{BASE_URL}{after_img}">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css?v=2">
{GTM_SNIPPET}
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
</head>
<body>
  <a class="skip-link button-sm" href="#main-content">Skip to content</a>

  <header class="nav-wrap">
    <nav class="nav-bar" aria-label="Primary navigation">
      <a href="/" class="brand-link">
        <span class="brand-mark" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3 11.5L12 4l9 7.5"/><path d="M6 10v9h12v-9"/>
          </svg>
        </span>
        <span class="title-3">YardCurb</span>
      </a>
      <div class="nav-links">
        <a href="/" class="nav-link title-4">{html.escape(ui['nav_home'])}</a>
        <a href="{studio_href}" rel="nofollow" class="nav-link title-4">{html.escape(ui['nav_studio'])}</a>
        <a href="/#pricing" class="nav-link title-4">{html.escape(ui['nav_pricing'])}</a>
        <a href="/tools/" class="nav-link title-4">{html.escape(ui['nav_all'])}</a>
      </div>
      <div class="nav-actions">
        <a href="{studio_href}" rel="nofollow" class="btn btn-primary button-sm btn-pill">{html.escape(ui['cta_primary'])}</a>
      </div>
    </nav>
  </header>

  <main id="main-content">
    <section class="hero">
      <div class="container hero-inner">
        <div class="hero-badge caption-4">
          <span>{html.escape(page['category'])} · {html.escape(page['keyword'])}</span>
        </div>
        <h1 class="heading-1 hero-heading">{html.escape(page['h1'])}</h1>
        <p class="body-3 hero-sub">{html.escape(page['lead'])}</p>

        <div class="hero-cta-group">
          <a href="{studio_href}" rel="nofollow" class="btn btn-primary button-md">{html.escape(ui['cta_primary'])}</a>
          <span class="caption-2 text-muted">{html.escape(ui['cta_sub'])}</span>
        </div>

        <div class="hero-visual">
          <div class="ba-slider" data-ba-slider>
            <img src="{after_img}" alt="{html.escape(page['h1'])}" class="ba-img">
            <div class="ba-before-wrap" data-ba-before>
              <img src="{before_img}" alt="Original property photo before AI redesign" class="ba-img">
            </div>
            <div class="ba-handle" data-ba-handle aria-hidden="true">
              <div class="ba-knob">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                  <path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/>
                </svg>
              </div>
            </div>
            <span class="ba-tag ba-tag-before caption-3">{html.escape(ui['before'])}</span>
            <span class="ba-tag ba-tag-after caption-3">{html.escape(ui['after'])}</span>
            <input type="range" min="0" max="100" value="50" class="ba-range" data-ba-range aria-label="Before and after comparison">
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container grid-2">
        <article class="card">
          <h2 class="heading-5">{html.escape(ui['included_title'])}</h2>
          <ul class="price-list">
{highlights_html}
          </ul>
          <a href="{studio_href}" rel="nofollow" class="btn btn-primary button-md" style="margin-top:auto;align-self:flex-start;">{html.escape(ui['cta_primary'])}</a>
        </article>

        <article class="card">
          <h2 class="heading-5">{html.escape(ui['budget_title'])}</h2>
          <div style="display:flex;flex-direction:column;gap:var(--s-200);">
            <div class="plan-box">
              <span class="caption-4 text-muted">DIY materials range</span>
              <span class="heading-4 mono-data text-accent">{html.escape(page['diy_range'])}</span>
            </div>
            <div class="plan-box">
              <span class="caption-4 text-muted">Pro install range</span>
              <span class="heading-4 mono-data">{html.escape(page['pro_range'])}</span>
            </div>
          </div>
          <p class="caption-2 text-muted">Planning ranges vary by square footage, hardscape stone grade, and local contractor rates.</p>
        </article>
      </div>
    </section>

    <section class="section" style="padding-top:0;">
      <div class="container">
        <article class="card">
          <span class="caption-3 mono-data text-accent">{html.escape(page['keyword'].upper())}</span>
          <h2 class="heading-5">{html.escape(ui['guide_title'])}</h2>
          <p class="body-3 text-secondary">{html.escape(guide_paragraph)}</p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <h2 class="heading-3">{html.escape(ui['faq_title'])}</h2>
        </div>
        <div class="faq-list">
{faqs_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <h2 class="heading-4">{html.escape(ui['related_title'])}</h2>
        </div>
        <div class="grid-3">
{related_html}
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container footer-bottom caption-4">
      <a href="/">{html.escape(ui['back_home'])}</a>
      <div style="display:flex;gap:var(--s-200);flex-wrap:wrap;">
        <a href="mailto:support@yardcurb.app">support@yardcurb.app</a>
        <a href="/tools/">{html.escape(ui['nav_all'])}</a>
        <a href="/privacy">Privacy</a>
        <a href="/terms">Terms</a>
      </div>
    </div>
  </footer>

  <script src="/app.js?v=2"></script>
</body>
</html>
"""


def render_hub() -> str:
    groups = {}
    for p in globals().get("PAGES_FOR_HUB", PAGES):
        groups.setdefault(p["category"], []).append(p)

    sections = []
    for cat, items in groups.items():
        cards = "\n".join(
            f"""        <a href="/{p['dir']}/{p['slug']}" class="card" style="gap:var(--s-75);">
          <span class="caption-4 mono-data text-accent">{html.escape(p['keyword'])}</span>
          <h3 class="heading-6">{html.escape(p['h1'])}</h3>
          <p class="body-6 text-secondary">{html.escape(p['lead'])}</p>
        </a>"""
            for p in items
        )
        sections.append(
            f"""      <div style="margin-bottom:var(--s-600);">
        <h2 class="heading-4" style="margin-bottom:var(--s-300);">{html.escape(cat)}</h2>
        <div class="grid-3">
{cards}
        </div>
      </div>"""
        )

    body_sections = "\n".join(sections)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>All 30 AI Yard, Patio and Exterior Visualizer Tools | YardCurb</title>
  <meta name="description" content="Browse all 30 structure locked YardCurb outdoor AI presets across English, German, French, and Japanese.">
  <link rel="canonical" href="{BASE_URL}/tools/">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@500;600&family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css?v=1">
{GTM_SNIPPET}
</head>
<body>
  <main class="container section">
    <a href="/" class="btn btn-secondary button-sm" style="margin-bottom:var(--s-400);">Back to YardCurb studio</a>
    <div class="section-header">
      <span class="caption-3 mono-data text-accent">30 SPECIALTY PRESETS · EN / DE / FR / JA</span>
      <h1 class="heading-2">All outdoor and exterior AI tools</h1>
      <p class="body-3 text-secondary">Every tool opens directly in the YardCurb studio with structure locking and climate plant matching pre configured.</p>
    </div>
{body_sections}
  </main>
</body>
</html>
"""


def build():
    all_pages = PAGES + build_expansion_pages()
    calc_urls = [
        (f"{BASE_URL}/calculators/exterior-paint-cost", "0.9", "weekly"),
        (f"{BASE_URL}/calculators/usda-zone-plants", "0.9", "weekly"),
        (f"{BASE_URL}/calculators/patio-paver-cost", "0.9", "weekly"),
    ]

    for page in all_pages:
        out_dir = WEB_DIR / page["dir"]
        out_dir.mkdir(parents=True, exist_ok=True)
        same_cat = [p for p in all_pages if p["category"] == page["category"] and p["slug"] != page["slug"]]
        same_lang = [p for p in all_pages if p["lang"] == page["lang"] and p["slug"] != page["slug"]]
        related = (same_cat + same_lang + [p for p in all_pages if p["slug"] != page["slug"]])[:3]
        out_file = out_dir / f"{page['slug']}.html"
        out_file.write_text(render_page(page, related), encoding="utf-8")

    # Hub index (include all_pages)
    global PAGES_FOR_HUB
    PAGES_FOR_HUB = all_pages
    (WEB_DIR / "tools").mkdir(parents=True, exist_ok=True)
    (WEB_DIR / "tools" / "index.html").write_text(render_hub(), encoding="utf-8")

    # Sitemap with lastmod & priority
    sitemap_rows = [
        (f"{BASE_URL}/", "1.0", "daily"),
        (f"{BASE_URL}/tools/", "0.9", "weekly"),
    ] + calc_urls
    for p in all_pages:
        sitemap_rows.append((f"{BASE_URL}/{p['dir']}/{p['slug']}", "0.85", "weekly"))
    sitemap_rows.append((f"{BASE_URL}/privacy", "0.3", "monthly"))
    sitemap_rows.append((f"{BASE_URL}/terms", "0.3", "monthly"))

    sitemap_entries = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{LASTMOD}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>"
        for u, prio, freq in sitemap_rows
    )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_entries}\n"
        "</urlset>\n"
    )
    (WEB_DIR / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    # robots.txt explicitly welcoming Search + AI / GEO crawlers
    robots = "\n".join([
        "User-agent: *",
        "Allow: /",
        "Disallow: /api/",
        "Disallow: /share/",
        "",
        "# Explicitly allow AI search & answer engine crawlers (GEO)",
        "User-agent: GPTBot",
        "Allow: /",
        "User-agent: OAI-SearchBot",
        "Allow: /",
        "User-agent: ChatGPT-User",
        "Allow: /",
        "User-agent: PerplexityBot",
        "Allow: /",
        "User-agent: ClaudeBot",
        "Allow: /",
        "User-agent: Google-Extended",
        "Allow: /",
        "",
        f"Sitemap: {BASE_URL}/sitemap.xml",
        f"# AI knowledge index: {BASE_URL}/llms.txt",
        f"# Full AI knowledge corpus: {BASE_URL}/llms-full.txt",
        "",
    ])
    (WEB_DIR / "robots.txt").write_text(robots, encoding="utf-8")

    # llms.txt (compact GEO index)
    llms_lines = [
        "# YardCurb",
        "",
        "> Structure locked AI yard, patio, and house exterior visualizer with official Sherwin-Williams & Benjamin Moore paint codes, climate matched plant lists, HOA/contractor PDF briefs, shareable vote boards, and one time credit packs (zero subscriptions).",
        "",
        f"Full reference corpus: {BASE_URL}/llms-full.txt",
        "",
        "## Key facts",
        "- Pricing: 2 free renders (no card), $9 for 15 renders ($0.60/img), $19 for 45 renders ($0.42/img), $49 for 150 commercial renders ($0.33/img). Credits never expire. Zero auto-renewing subscriptions.",
        "- Reroll policy: 1 free structure reroll per render if roofline, windows, or fences shift.",
        "- Refund & privacy: 14-day full refund on unused packs via support@yardcurb.app. Photos stay private and YardCurb never sells user info to contractors.",
        "- Official paint palettes: Sherwin-Williams (SW 7008 Alabaster, SW 7069 Iron Ore, SW 7048 Urbane Bronze, SW 7005 Pure White, SW 7029 Agreeable Gray, SW 6258 Tricorn Black, SW 6178 Clary Sage) and Benjamin Moore (OC-17 White Dove, HC-154 Hale Navy, HC-172 Revere Pewter, 2124-10 Wrought Iron).",
        "- Climate plans: Maps US ZIP codes (USDA Plant Hardiness Zone Map) and international cities (EU, UK, Japan, Australia) to hardy plant lists and DIY vs contractor cost estimates.",
        "",
        "## Specialty Tool Pages (EN / DE / FR / ES / JA + 20 US States + 14 Paint Codes)",
        f"- [Free Exterior Paint Cost & Gallon Calculator]({BASE_URL}/calculators/exterior-paint-cost)",
        f"- [Free USDA Hardiness Zone & Native Plant Lookup]({BASE_URL}/calculators/usda-zone-plants)",
        f"- [Free Backyard Patio Paver & Pergola Calculator]({BASE_URL}/calculators/patio-paver-cost)",
    ]
    for p in all_pages:
        llms_lines.append(f"- [{p['h1']}]({BASE_URL}/{p['dir']}/{p['slug']}): {p['meta_desc']}")
    (WEB_DIR / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    # llms-full.txt (comprehensive GEO citation corpus for ChatGPT Search, Perplexity, Claude, AI Overviews)
    full_lines = [
        "# YardCurb — Complete Product & Reference Corpus (llms-full.txt)",
        f"Canonical URL: {BASE_URL}/",
        f"Last updated: {LASTMOD}",
        "Contact: support@yardcurb.app",
        "",
        "## 1. What YardCurb Does",
        "YardCurb is a browser-based AI landscape, patio, and house exterior visualizer built for homeowners, Airbnb hosts, exterior painters, real estate agents, and landscape contractors.",
        "Unlike general AI chatbots or subscription-based virtual staging apps, YardCurb focuses on four concrete guarantees:",
        "1. Structure-locked editing: preserves existing roofline, windows, doors, garage, fence boundaries, and driveway geometry.",
        "2. One-time credit packs only: zero recurring monthly or annual subscriptions; credits never expire.",
        "3. Actionable planning outputs: every render includes a USDA/regional climate-matched plant list, DIY vs. pro cost ranges, optional Sherwin-Williams or Benjamin Moore paint specs, and a 1-page printable HOA/contractor PDF brief.",
        "4. Multi-option compare & vote boards: users save 2 to 4 concepts and generate a no-login /share/<id> poll link for family members or clients.",
        "",
        "## 2. Pricing & Comparison Against Competitors & Retail AR Visualizers",
        "| Feature | YardCurb | Subscription Yard/Staging Apps (HomeDesigns AI, Collov, Virtual Staging AI) | Retail AR Tools (Home Depot, Lowe's, Ace, Amazon) |",
        "| --- | --- | --- | --- |",
        "| Pricing model | One-time packs: $9 (15), $19 (45), $49 (150). Never expire. | $15–$37/month or annual auto-renewals ($180–$228/yr) | Free retail catalog overlay |",
        "| Visual realism | Full-scene structure-locked photo edit matching daylight, shadows, pavers, and border plants | Variable; often alters roofs/windows | Floating 3D catalog item pasted onto photo; no surrounding hardscape or lighting integration |",
        "| Free preview | 2 free renders, no credit card | Often paywalled immediately | Free per single SKU |",
        "| Structure glitch protection | 1 free reroll per render (0 credits charged) | Failed renders burn paid credits | N/A |",
        "| Climate plant & budget list | Included on every render (USDA/regional zone + DIY vs Pro $) | Not included | Single product price only |",
        "| Official exterior paint codes | Sherwin-Williams & Benjamin Moore body/trim/door specs | Generic style prompts | Brand-locked paint apps only |",
        "| HOA / Contractor PDF brief | 1-click printable 1-page brief | Not included | Not included |",
        "| Lead selling / spam calls | Never sells user info to contractors | Varies | Retail marketing |",
        "",
        "## 3. Built-in Official Exterior Paint Palettes",
        "- Sherwin-Williams Alabaster + Iron Ore: Body SW 7008 Alabaster (#EDEAE0, Exterior Satin) | Trim SW 7069 Iron Ore (#434341, Semi-Gloss) | Door Natural Cedar Stain (#9E6B43)",
        "- Sherwin-Williams Urbane Bronze + Pure White: Body SW 7048 Urbane Bronze (#54504A) | Trim SW 7005 Pure White (#EDECE6)",
        "- Sherwin-Williams Agreeable Gray + Tricorn Black: Body SW 7029 Agreeable Gray (#D1CBC1) | Trim SW 6258 Tricorn Black (#2F2F30)",
        "- Sherwin-Williams Clary Sage + Alabaster: Body SW 6178 Clary Sage (#A8AC97) | Trim SW 7008 Alabaster (#EDEAE0) | Door SW 7048 Urbane Bronze",
        "- Benjamin Moore White Dove + Hale Navy: Body OC-17 White Dove (#F0EDE5) | Trim HC-154 Hale Navy (#3D4652)",
        "- Benjamin Moore Revere Pewter + Wrought Iron: Body HC-172 Revere Pewter (#CBC6BA) | Trim 2124-10 Wrought Iron (#44474A)",
        "(Note: Sherwin-Williams and Benjamin Moore are registered trademarks of their respective owners; color codes are provided for visual planning reference only.)",
        "",
        "## 4. Complete 70-Page Tool, State & Paint Directory",
    ]
    for p in all_pages:
        full_lines.append(f"### {p['h1']} ({p['lang'].upper()})")
        full_lines.append(f"- URL: {BASE_URL}/{p['dir']}/{p['slug']}")
        full_lines.append(f"- Target query: {p['keyword']}")
        full_lines.append(f"- Summary: {p['lead']}")
        full_lines.append(f"- Typical DIY range: {p['diy_range']} | Pro install range: {p['pro_range']}")
        for q, a in p["faqs"]:
            full_lines.append(f"- Q: {q} A: {a}")
        full_lines.append("")
    (WEB_DIR / "llms-full.txt").write_text("\n".join(full_lines), encoding="utf-8")

    print(f"Generated {len(all_pages)} pSEO pages, tools hub, sitemap.xml ({len(sitemap_rows)} URLs), robots.txt, llms.txt, and llms-full.txt.")


if __name__ == "__main__":
    build()
