"""
Programmatic SEO Expansion Dataset for YardCurb:
  - 20 Top US States Yard & Climate Guides (/states/<state>-landscaping-ai)
  - 14 Specific Exterior Paint Color & House Style Pages (/paint/<slug>)
  - 6 Spanish Blue-Ocean Outdoor AI Pages (/es/<slug>)
Every entry carries genuine, distinct regional/paint data so pages stay high-value and non-duplicate.
"""

US_STATES_RAW = [
    ("texas", "Texas", "Zones 6b to 9b", "xeriscape", "Texas Sage (Cenizo), Red Yucca, Mexican Feather Grass, Dwarf Yaupon Holly", "Many Texas municipalities (Austin, San Antonio, El Paso) offer $1 to $3 per sq ft turf removal rebates for native xeriscape conversions.", "$1,400 to $3,100", "$5,200 to $11,500"),
    ("california", "California", "Zones 7a to 10b", "xeriscape", "Cleveland Sage, Deer Grass, Westringia (Coast Rosemary), Dwarf Olive", "California water districts frequently offer $2 to $5 per sq ft lawn replacement rebates when you submit a before photo and native plant list.", "$1,600 to $3,600", "$6,200 to $14,000"),
    ("florida", "Florida", "Zones 8a to 11a", "modern-native", "Dwarf Palmetto, Firebush, Sunshine Ligustrum, Coontie Palm", "Florida-Friendly Landscaping (FFL) standards favor salt tolerant, storm resilient evergreens that thrive in humid 95°F summers without heavy fertilizer.", "$1,350 to $2,900", "$4,800 to $10,500"),
    ("arizona", "Arizona", "Zones 7b to 10a", "xeriscape", "Desert Spoon, Parry's Agave, Red Yucca, Fairy Duster", "Phoenix, Tucson, and Scottsdale HOA boards expect decomposed granite beds, boulder accents, and drip irrigated desert natives.", "$1,300 to $2,800", "$4,900 to $10,800"),
    ("georgia", "Georgia", "Zones 7a to 8b", "modern-native", "Distylium Vintage Jade, Pink Muhly Grass, Oakleaf Hydrangea, Encore Azalea", "Georgia red clay rewards raised mulch beds, amended foundation soil, and heat tolerant broadleaf evergreens that stay green all winter.", "$1,250 to $2,600", "$4,500 to $9,600"),
    ("north-carolina", "North Carolina", "Zones 6b to 8b", "modern-native", "Dwarf Yaupon Holly, Little Lime Hydrangea, Karl Foerster Grass, Autumn Fern", "North Carolina Piedmont yards benefit from layered four season evergreens paired with deer resistant ornamental grasses.", "$1,250 to $2,650", "$4,600 to $9,800"),
    ("ohio", "Ohio", "Zones 5b to 6b", "modern-native", "Green Velvet Boxwood, Little Quick Fire Hydrangea, Prairie Dropseed, Ninebark Tiny Wine", "Ohio freeze thaw cycles require hardy Zone 5 perennials and deeply compacted gravel paver bases to prevent winter heaving.", "$1,200 to $2,500", "$4,400 to $9,200"),
    ("pennsylvania", "Pennsylvania", "Zones 5b to 7a", "modern-native", "Inkberry Holly Shamrock, May Night Salvia, Northwind Switchgrass, Oakleaf Hydrangea", "Pennsylvania suburban homes look sharpest with structured evergreen borders and deer resistant native perennials along stone walkways.", "$1,300 to $2,700", "$4,800 to $10,200"),
    ("illinois", "Illinois", "Zones 5a to 6b", "modern-native", "Bobo Panicle Hydrangea, Karl Foerster Feather Reed Grass, Allium Millenium, Prairie Dropseed", "Illinois clay soils and harsh winter winds favor cold hardy Midwest prairie grasses and snow tolerant compact hydrangeas.", "$1,250 to $2,600", "$4,600 to $9,800"),
    ("michigan", "Michigan", "Zones 4b to 6b", "modern-native", "Techny Arborvitae, Bobo Hydrangea, Sedum Autumn Joy, Cat's Pajamas Nepeta", "Michigan yards need salt tolerant curb beds along plowed driveways and winter burn resistant evergreens.", "$1,200 to $2,500", "$4,400 to $9,400"),
    ("virginia", "Virginia", "Zones 6a to 8a", "modern-native", "Little Henry Sweetspire, Green Mountain Boxwood, Purple Coneflower, Pink Muhly Grass", "Northern and Central Virginia colonial homes pair naturally with formal boxwood edging, flagstone walkways, and warm brass path lights.", "$1,350 to $2,850", "$5,000 to $10,800"),
    ("washington", "Washington", "Zones 6b to 9a", "japanese-zen", "Japanese Maple, Sword Fern, Oregon Grape, English Lavender", "Pacific Northwest properties shine with lush evergreen ferns, sculpted maples, dark basalt stone paths, and well drained gravel patios.", "$1,400 to $3,000", "$5,400 to $11,800"),
    ("colorado", "Colorado", "Zones 4b to 6b", "xeriscape", "Russian Sage, Blue Oat Grass, Apache Plume, Little Bluestem", "Front Range Colorado cities actively incentivize low water xeric yards built for alkaline soil, high altitude sun, and rapid spring freezes.", "$1,350 to $2,950", "$5,100 to $11,200"),
    ("new-york", "New York", "Zones 4b to 7b", "modern-native", "Green Velvet Boxwood, Little Lime Hydrangea, Walker's Low Catmint, Inkberry Holly", "Upstate and suburban New York yards reward clean bluestone walkways, salt hardy front borders, and low maintenance evergreen structure.", "$1,450 to $3,100", "$5,600 to $12,400"),
    ("new-jersey", "New Jersey", "Zones 6b to 7b", "modern-native", "Green Mountain Boxwood, Endless Summer Hydrangea, May Night Salvia, Switchgrass", "New Jersey suburban colonials and split levels gain immediate curb appeal from curved granite edging, dark mulch, and uplighting.", "$1,400 to $3,000", "$5,400 to $11,800"),
    ("tennessee", "Tennessee", "Zones 6b to 8a", "modern-native", "Distylium, Oakleaf Hydrangea, Black Eyed Susan, Pink Muhly Grass", "Tennessee limestone soils and warm summers pair well with native pollinator beds, flagstone fire pit circles, and cedar pergolas.", "$1,250 to $2,600", "$4,500 to $9,600"),
    ("indiana", "Indiana", "Zones 5b to 6b", "modern-native", "Little Quick Fire Hydrangea, Prairie Dropseed, Ninebark, Coneflower", "Indiana front yards stay crisp year round using simple evergreen foundation anchors and low upkeep native prairie borders.", "$1,150 to $2,400", "$4,200 to $8,900"),
    ("missouri", "Missouri", "Zones 5b to 7a", "modern-native", "Little Bluestem, Purple Coneflower, Boxwood, Panicle Hydrangea", "Missouri yards face both humid 95°F summers and subzero winters, making native prairie grasses and hardy panicle hydrangeas ideal.", "$1,150 to $2,450", "$4,300 to $9,100"),
    ("maryland", "Maryland", "Zones 6b to 7b", "modern-native", "Inkberry Holly, Sweetspire, Black Eyed Susan, Feather Reed Grass", "Chesapeake Bay friendly Maryland landscaping emphasizes permeable flagstone paths and native perennials that filter stormwater runoff.", "$1,350 to $2,850", "$5,100 to $10,900"),
    ("utah", "Utah", "Zones 5a to 8b", "xeriscape", "Russian Sage, Blue Fescue, Dwarf Rabbitbrush, Artichoke Agave", "Utah water conservation programs offer substantial cash incentives for replacing front park strip turf with drip irrigated xeric beds.", "$1,300 to $2,800", "$4,900 to $10,600"),
]

PAINT_PAGES_RAW = [
    ("sw-7008-alabaster-exterior", "Sherwin-Williams SW 7008 Alabaster exterior visualizer", "SW 7008 Alabaster (#EDEAE0, LRV 82) is one of the most popular warm exterior whites because it softens bright afternoon glare without turning yellow.", "Pair SW 7008 Alabaster satin body siding with SW 7069 Iron Ore or SW 6258 Tricorn Black window trim and a natural cedar front door.", "sw-alabaster-iron"),
    ("sw-7069-iron-ore-exterior", "Sherwin-Williams SW 7069 Iron Ore exterior visualizer", "SW 7069 Iron Ore (#434341, LRV 6) delivers a rich, architectural soft charcoal look that feels warmer and less harsh than pure jet black.", "Use SW 7069 Iron Ore as dramatic dark siding with warm cedar porch posts, or as crisp window and gutter trim against SW 7008 Alabaster.", "sw-alabaster-iron"),
    ("sw-7048-urbane-bronze-exterior", "Sherwin-Williams SW 7048 Urbane Bronze exterior visualizer", "SW 7048 Urbane Bronze (#54504A, LRV 8) blends deep charcoal with warm bronze undertones that harmonize effortlessly with stone, brick, and wood.", "Pair SW 7048 Urbane Bronze body siding with SW 7005 Pure White trim and bright green evergreen boxwood foundation beds.", "sw-urbane-pure"),
    ("sw-7029-agreeable-gray-exterior", "Sherwin-Williams SW 7029 Agreeable Gray exterior visualizer", "SW 7029 Agreeable Gray (#D1CBC1, LRV 60) is the benchmark warm greige exterior color for HOA friendly neighborhoods and resale curb appeal.", "Pair SW 7029 Agreeable Gray with SW 6258 Tricorn Black shutters and crisp white fascia to modernize beige suburban siding.", "sw-agreeable-tricorn"),
    ("sw-6178-clary-sage-exterior", "Sherwin-Williams SW 6178 Clary Sage exterior visualizer", "SW 6178 Clary Sage (#A8AC97, LRV 41) brings a calm, organic earthy green to craftsman, cottage, and wooded suburban elevations.", "Pair SW 6178 Clary Sage siding with SW 7008 Alabaster trim and SW 7048 Urbane Bronze front doors.", "sw-clary-alabaster"),
    ("sw-6258-tricorn-black-trim", "Sherwin-Williams SW 6258 Tricorn Black trim visualizer", "SW 6258 Tricorn Black (#2F2F30, LRV 3) is a true neutral black with zero blue or purple cast in bright sunlight.", "Preview SW 6258 Tricorn Black on window frames, shutters, garage hardware, and front doors against Alabaster or Agreeable Gray siding.", "sw-agreeable-tricorn"),
    ("bm-oc-17-white-dove-exterior", "Benjamin Moore OC-17 White Dove exterior visualizer", "Benjamin Moore OC-17 White Dove (#F0EDE5, LRV 83) is a timeless creamy off white that resists looking chalky on sunny front elevations.", "Pair OC-17 White Dove low lustre siding with HC-154 Hale Navy shutters or matte dark bronze window trim.", "bm-whitedove-halenavy"),
    ("bm-hc-154-hale-navy-exterior", "Benjamin Moore HC-154 Hale Navy exterior visualizer", "Benjamin Moore HC-154 Hale Navy (#3D4652, LRV 8) is a deeply saturated classic navy built for coastal, colonial, and craftsman homes.", "Preview HC-154 Hale Navy on siding, front doors, or shutters balanced by OC-17 White Dove trim and white hydrangeas.", "bm-whitedove-halenavy"),
    ("bm-hc-172-revere-pewter-exterior", "Benjamin Moore HC-172 Revere Pewter exterior visualizer", "Benjamin Moore HC-172 Revere Pewter (#CBC6BA, LRV 55) bridges warm beige and cool gray so it works smoothly with existing brown roofs and red brick.", "Pair HC-172 Revere Pewter siding with 2124-10 Wrought Iron trim and natural wood porch accents.", "bm-revere-wroughtiron"),
    ("sw-7008-alabaster-brick-house", "SW 7008 Alabaster painted brick house visualizer", "See how warm off white painted brick or limewash updates a dated 1980s or 1990s red or orange brick elevation before picking up a brush.", "Combines SW 7008 Alabaster masonry paint with SW 7069 Iron Ore gutters, black carriage lights, and dark mulch beds.", "sw-alabaster-iron"),
    ("sw-7048-urbane-bronze-ranch-house", "Urbane Bronze ranch house exterior visualizer", "One story ranch homes come alive in moody SW 7048 Urbane Bronze paired with natural cedar porch posts and warm pathway lighting.", "Highlights horizontal ranch rooflines cleanly while keeping roof shingles and window cutouts locked.", "sw-urbane-pure"),
    ("bm-white-dove-colonial-house", "White Dove colonial house exterior visualizer", "Preview classic Benjamin Moore OC-17 White Dove with HC-154 Hale Navy or black shutters on a two story colonial elevation.", "Preserves symmetrical colonial window spacing, brick steps, and front portico columns accurately.", "bm-whitedove-halenavy"),
    ("dark-charcoal-trim-white-house", "White house with dark charcoal trim visualizer", "Test high contrast warm white siding paired with matte charcoal window trim, fascia, and modern black exterior sconces.", "Compare Alabaster + Iron Ore versus White Dove + Hale Navy side by side on a shareable family vote board.", "sw-alabaster-iron"),
    ("sage-green-house-exterior", "Sage green house exterior paint visualizer", "Explore muted organic sage green siding (SW 6178 Clary Sage) paired with creamy off white trim and natural stone borders.", "Ideal for wooded lots, craftsman porches, and homeowners moving away from plain beige siding.", "sw-clary-alabaster"),
]

SPANISH_PAGES = [
    {
        "dir": "es", "slug": "diseno-jardines-ia", "lang": "es", "category": "Español",
        "keyword": "diseño de jardines ia",
        "h1": "Diseño de jardines con IA desde tu foto sin suscripción",
        "meta_title": "Diseño de Jardines IA Gratis con Foto y Plantas (Sin Suscripción) | YardCurb",
        "meta_desc": "Sube una foto de tu jardín y genera un diseño paisajístico realista con IA sin deformar tu casa. Incluye lista de plantas según tu clima y presupuesto estimado.",
        "lead": "Visualiza caminos de piedra, plantas de bajo mantenimiento e iluminación cálida sobre tu jardín real en 15 segundos, sin pagos mensuales.",
        "preset": {"area": "backyard", "style": "modern-native", "elements": "pathway,lighting"},
        "diy_range": "$1,200 a $2,600", "pro_range": "$4,500 a $9,200",
        "highlights": [
            "Mantiene intactos la fachada, ventanas, tejado y muros de tu propiedad.",
            "Incluye lista de plantas resistentes a tu clima y presupuesto orientativo DIY vs profesional.",
            "2 pruebas gratis sin tarjeta y paquetes únicos desde $9 sin renovación automática.",
        ],
        "faqs": [
            ("¿Me cobrarán una suscripción mensual?", "No. YardCurb solo ofrece paquetes de pago único y los créditos nunca caducan."),
            ("¿Qué pasa si la IA altera una pared o ventana?", "Cada diseño incluye un reintento gratuito (Free reroll) sin descontar créditos."),
            ("¿Funciona en móvil sin descargar app?", "Sí, funciona directamente desde el navegador de tu teléfono o computadora."),
        ],
    },
    {
        "dir": "es", "slug": "simulador-pintura-fachada-gratis", "lang": "es", "category": "Español",
        "keyword": "simulador pintura fachada gratis",
        "h1": "Simulador de pintura de fachada gratis con tu foto real",
        "meta_title": "Simulador Pintura Fachada Gratis IA (Sherwin-Williams y BM) | YardCurb",
        "meta_desc": "Prueba colores de pintura exterior gratis (2 diseños sin tarjeta) sobre la foto real de tu casa: blanco cálido, gris piedra, marcos oscuros y madera.",
        "lead": "Compara tonos de fachada, marcos gris carbón y puertas de madera sobre tu casa real antes de comprar pintura o pedir presupuestos.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim"},
        "diy_range": "$550 a $1,200", "pro_range": "$3,600 a $7,800",
        "highlights": [
            "Paletas oficiales Sherwin-Williams y Benjamin Moore integradas con códigos reales.",
            "Conserva exactamente tus ventanas, techo y estructura sin distorsiones.",
            "Compara antes y después con deslizador interactivo y descarga limpia.",
        ],
        "faqs": [
            ("¿Realmente puedo probarlo gratis sin tarjeta?", "Sí, tienes 2 diseños gratuitos al iniciar sesión con tu correo."),
            ("¿Sirve para casas de ladrillo o estuco?", "Sí, mantiene la textura real del ladrillo o revoco cambiando solo el color."),
            ("¿Puedo compartir opciones con mi familia?", "Sí, guarda 2 a 4 colores en un tablero de votación y comparte el enlace."),
        ],
    },
    {
        "dir": "es", "slug": "diseno-patio-trasero-ia", "lang": "es", "category": "Español",
        "keyword": "diseño patio trasero ia",
        "h1": "Diseño de patio trasero con IA: pérgola, fogón y piedra",
        "meta_title": "Diseño Patio Trasero IA con Foto, Pérgola y Fogón | YardCurb",
        "meta_desc": "Transforma un patio trasero vacío en una zona de estar con fogón de piedra, pérgola de cedro, adoquines e iluminación cálida usando tu propia foto.",
        "lead": "Convierte césped irregular o concreto simple en un patio acogedor con pérgola, fogón de piedra y presupuesto estimado al instante.",
        "preset": {"area": "backyard", "style": "mediterranean", "elements": "fire-pit,pergola,lighting"},
        "diy_range": "$1,600 a $3,500", "pro_range": "$5,500 a $12,000",
        "highlights": [
            "Respeta tus cercas, puerta trasera y árboles existentes a escala real.",
            "Calcula rangos estimados de materiales para fogón, pérgola y piso.",
            "Exporta un resumen PDF listo para mostrar a tu contratista.",
        ],
        "faqs": [
            ("¿Incluye presupuesto aproximado para pérgola y fogón?", "Sí, al activar esos elementos se añaden automáticamente al desglose de costos."),
            ("¿Necesito conocimientos de diseño 3D?", "No, solo sube una foto diurna y elige el estilo con un clic."),
            ("¿Los créditos caducan?", "Nunca caducan y no hay cuotas mensuales."),
        ],
    },
    {
        "dir": "es", "slug": "jardin-bajo-mantenimiento-ia", "lang": "es", "category": "Español",
        "keyword": "jardín bajo mantenimiento ia",
        "h1": "Jardín de bajo mantenimiento con IA y plantas resistentes",
        "meta_title": "Jardín Bajo Mantenimiento IA y Xeriscape con Foto | YardCurb",
        "meta_desc": "Reemplaza césped costoso por grava, lavanda, gramíneas y suculentas de bajo riego sobre tu foto real con lista de plantas adaptadas al clima.",
        "lead": "Reduce el riego y el mantenimiento mensual con senderos de grava, bordes de piedra y especies resistentes a la sequía.",
        "preset": {"area": "front-yard", "style": "xeriscape", "elements": "pathway,native-plants"},
        "diy_range": "$1,100 a $2,500", "pro_range": "$4,200 a $8,800",
        "highlights": [
            "Propone plantas perennes de bajo riego que se adaptan a tu zona climática.",
            "Indica horas estimadas de mantenimiento al mes y costo de materiales.",
            "Ideal para jardines delanteros soleados o zonas secas.",
        ],
        "faqs": [
            ("¿Qué plantas suele recomendar para bajo riego?", "Lavanda, salvia rusa, festuca azul, gramíneas ornamentales y arbustos perennes."),
            ("¿Puedo imprimir la lista para llevar al vivero?", "Sí, con el botón de exportar PDF obtienes una hoja limpia en una página."),
            ("¿Cuántas pruebas gratis incluye?", "2 diseños gratuitos sin registrar tarjeta."),
        ],
    },
    {
        "dir": "es", "slug": "fachada-casa-moderna-ia", "lang": "es", "category": "Español",
        "keyword": "fachada casa moderna ia",
        "h1": "Modernizar fachada de casa con IA respetando tu estructura",
        "meta_title": "Modernizar Fachada de Casa con IA (Pago Único) | YardCurb",
        "meta_desc": "Visualiza cómo modernizar la fachada de tu casa con pintura neutra, detalles en madera, iluminación y jardín frontal sin obras estructurales.",
        "lead": "Renueva una fachada antigua probando contrastes modernos en marcos, puertas de madera y jardineras limpias antes de invertir.",
        "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim,lighting"},
        "diy_range": "$1,000 a $2,300", "pro_range": "$4,600 a $10,200",
        "highlights": [
            "Bloquea la geometría real de puertas, ventanas y techo.",
            "Combina colores exteriores oficiales con iluminación cálida de entrada.",
            "Sin suscripciones ocultas: compra un paquete único solo si lo necesitas.",
        ],
        "faqs": [
            ("¿Cambiará la estructura real de mi casa?", "No, el sistema mantiene las ventanas, techo y entrada en su posición original."),
            ("¿Cuánto tarda cada diseño?", "Aproximadamente 15 segundos."),
            ("¿Mis fotos son privadas?", "Sí, nunca se publican en galerías abiertas."),
        ],
    },
    {
        "dir": "es", "slug": "pergola-terraza-ia", "lang": "es", "category": "Español",
        "keyword": "pérgola terraza ia",
        "h1": "Simulador de pérgola y terraza con IA en tu casa",
        "meta_title": "Simulador Pérgola y Terraza IA con Foto y Presupuesto | YardCurb",
        "meta_desc": "Prueba una pérgola de madera, piso de piedra y luces cálidas sobre la foto real de tu terraza o patio antes de construir.",
        "lead": "Verifica proporciones, sombra y estilo de una pérgola de madera natural directamente sobre tu terraza existente.",
        "preset": {"area": "patio", "style": "modern-native", "elements": "pergola,lighting"},
        "diy_range": "$1,800 a $3,600", "pro_range": "$5,200 a $11,500",
        "highlights": [
            "Ajustado a terrazas pequeñas, patios urbanos y casas unifamiliares.",
            "Desglosa el costo estimado de kit DIY vs instalación profesional.",
            "Descarga en alta resolución sin marca de agua en paquetes de pago.",
        ],
        "faqs": [
            ("¿Puedo ver luces cálidas debajo de la pérgola?", "Sí, activa la opción de iluminación al generar el diseño."),
            ("¿Sirve para patios pequeños?", "Sí, toma la foto desde una esquina abarcando el piso y la pared trasera."),
            ("¿Hay reembolso si no uso mi paquete?", "Sí, los paquetes sin usar tienen reembolso completo durante 14 días."),
        ],
    },
]


def build_expansion_pages() -> list[dict]:
    extra = []

    for slug, state_name, zones, style, plants, rebate_note, diy, pro in US_STATES_RAW:
        extra.append({
            "dir": "states",
            "slug": f"{slug}-landscaping-ai",
            "lang": "en",
            "category": "US State Guides",
            "keyword": f"{state_name.lower()} front yard landscaping ai",
            "h1": f"{state_name} landscaping AI planner ({zones})",
            "meta_title": f"{state_name} Front Yard & Native Landscaping AI Planner ({zones}) | YardCurb",
            "meta_desc": f"Upload a photo of your {state_name} home to preview structure locked landscaping matched to {zones} with hardy native plants ({plants.split(',')[0].strip()}) and DIY budgets.",
            "lead": f"Design a low maintenance {state_name} yard tailored to {zones}. Preview hardy regional plants ({plants}) on your exact lot before buying nursery stock.",
            "preset": {"area": "front-yard", "style": style, "elements": "pathway,native-plants"},
            "diy_range": diy,
            "pro_range": pro,
            "highlights": [
                f"Matched to {state_name} climate conditions ({zones}) with reliable regional species: {plants}.",
                rebate_note,
                "Locks your existing roofline, windows, driveway, and fences with 1 free reroll included.",
            ],
            "faqs": [
                (f"What plants survive best in {state_name} front yards?", f"Reliable low maintenance choices across {state_name} ({zones}) include {plants}. Enter your exact 5 digit ZIP code in the studio to refine further."),
                (f"How much does front yard landscaping cost in {state_name}?", f"Typical DIY materials run {diy}, while full pro landscape installation averages {pro} depending on stone hardscapes."),
                ("Can I print the plan for my HOA?", "Yes. Export a 1 page HOA and contractor PDF brief showing before and after photos plus the named plant schedule."),
            ],
        })

    for slug, title, desc, pairing, palette_id in PAINT_PAGES_RAW:
        extra.append({
            "dir": "paint",
            "slug": slug,
            "lang": "en",
            "category": "Paint Color Visualizers",
            "keyword": title.lower(),
            "h1": title,
            "meta_title": f"{title} (Free Preview on Your House Photo) | YardCurb",
            "meta_desc": f"{desc} Upload a daytime photo of your home for 2 free structure locked previews.",
            "lead": f"{desc} {pairing}",
            "preset": {"area": "exterior", "style": "modern-farmhouse", "elements": "dark-trim", "paint": palette_id},
            "diy_range": "$550 to $1,250",
            "pro_range": "$3,800 to $8,400",
            "highlights": [
                pairing,
                "Outputs an official paint specification card (body satin, trim semi gloss, and accent door finish) for your painter.",
                "2 free renders with no credit card; compare multiple paint codes side by side on a shareable vote board.",
            ],
            "faqs": [
                (f"How can I preview {title.replace(' visualizer', '')} on my actual house?", "Click Open studio with this preset, upload a straight on daytime photo of your elevation, and generate your structure locked preview in 15 seconds."),
                ("Does exterior sunlight change how this paint color looks?", "Yes. Direct outdoor sunlight typically makes exterior paint appear one shade lighter than indoor swatches, which is why testing on your real daytime elevation matters."),
                ("Can I calculate how many gallons I need?", "Use our free Exterior Paint Cost & Gallon Calculator at /calculators/exterior-paint-cost to estimate exact gallons and contractor quotes."),
            ],
        })

    extra.extend(SPANISH_PAGES)
    return extra
