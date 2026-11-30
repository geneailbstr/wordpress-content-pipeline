# ============================================================
# Trade Configuration
# Maps each trade to its software affiliate links + Amazon products
# The bot uses this to auto-inject the right links per post
# ============================================================

TRADES = {
    "hvac": {
        "label": "HVAC",
        "full_name": "HVAC Contractors",
        "software": ["jobber", "housecall_pro", "fieldpulse"],
        "primary_software": "jobber",
        "pain_points": [
            "managing seasonal scheduling spikes",
            "quoting jobs quickly on-site",
            "tracking technician locations",
            "handling emergency dispatch",
            "sending professional invoices from the truck"
        ],
        "amazon_products": [
            {"name": "Samsung Galaxy Tab Active4 Pro (rugged tablet)", "search": "Samsung Galaxy Tab Active4 Pro rugged"},
            {"name": "UEi Test Instruments Digital Manifold Gauge", "search": "digital manifold gauge HVAC"},
            {"name": "Fluke thermal imaging camera", "search": "Fluke thermal camera HVAC"},
            {"name": "Digital HVAC multimeter", "search": "digital multimeter HVAC contractors"},
            {"name": "Disposable shoe covers (box of 100)", "search": "disposable shoe covers contractors box"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
            {"name": "Portable power bank for field work", "search": "portable power bank high capacity field"},
        ]
    },

    "plumbing": {
        "label": "Plumbing",
        "full_name": "Plumbing Contractors",
        "software": ["jobber", "housecall_pro", "workyard"],
        "primary_software": "jobber",
        "pain_points": [
            "scheduling emergency calls 24/7",
            "tracking parts and inventory",
            "getting paid faster after jobs",
            "managing multiple job sites",
            "sending quotes before the customer calls someone else"
        ],
        "amazon_products": [
            {"name": "Rugged Android tablet for field work", "search": "rugged Android tablet waterproof field"},
            {"name": "Ridgid SeeSnake inspection camera", "search": "Ridgid SeeSnake pipe inspection camera"},
            {"name": "Knee pads for plumbers (heavy duty)", "search": "knee pads plumbers heavy duty"},
            {"name": "Disposable shoe covers (box of 100)", "search": "disposable shoe covers contractors box"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Waterproof work gloves", "search": "waterproof work gloves plumbers"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
            {"name": "Portable Bluetooth label printer", "search": "portable Bluetooth label printer field"},
        ]
    },

    "electrical": {
        "label": "Electrical",
        "full_name": "Electrical Contractors",
        "software": ["jobber", "fieldpulse", "workyard"],
        "primary_software": "jobber",
        "pain_points": [
            "estimating complex jobs accurately",
            "managing permits and inspections",
            "scheduling multiple crews",
            "tracking materials and job costs",
            "invoicing commercial clients efficiently"
        ],
        "amazon_products": [
            {"name": "Fluke 117 Electricians Multimeter", "search": "Fluke 117 electricians multimeter"},
            {"name": "Klein Tools voltage tester", "search": "Klein Tools non-contact voltage tester"},
            {"name": "Rugged tablet for field estimates", "search": "rugged tablet field estimates contractors"},
            {"name": "Heavy duty work gloves electricians", "search": "electrical insulated work gloves"},
            {"name": "Safety glasses ANSI rated", "search": "ANSI safety glasses clear lens contractors"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
            {"name": "Portable power bank", "search": "portable power bank high capacity field"},
        ]
    },

    "roofing": {
        "label": "Roofing",
        "full_name": "Roofing Contractors",
        "software": ["jobber", "jobnimbus", "housecall_pro"],
        "primary_software": "jobnimbus",
        "pain_points": [
            "creating accurate roof estimates fast",
            "managing insurance claims paperwork",
            "scheduling crews across multiple projects",
            "collecting deposits and payments on-site",
            "tracking material orders and deliveries"
        ],
        "amazon_products": [
            {"name": "DJI Mini drone for roof inspection", "search": "DJI Mini drone roof inspection"},
            {"name": "Safety harness fall protection", "search": "safety harness fall protection roofing"},
            {"name": "Hard hat roofing contractor", "search": "hard hat roofing contractor ANSI"},
            {"name": "Heavy duty knee pads roofing", "search": "heavy duty knee pads roofing"},
            {"name": "Rugged tablet for estimates", "search": "rugged tablet field estimates contractors"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Laser distance measure", "search": "laser distance measure Bosch contractors"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
        ]
    },

    "landscaping": {
        "label": "Landscaping",
        "full_name": "Landscaping Contractors",
        "software": ["jobber", "housecall_pro"],
        "primary_software": "jobber",
        "pain_points": [
            "managing recurring weekly client schedules",
            "tracking crew hours across multiple properties",
            "quoting new jobs quickly",
            "handling seasonal billing efficiently",
            "communicating schedule changes to clients"
        ],
        "amazon_products": [
            {"name": "Rugged tablet for field use", "search": "rugged tablet field waterproof contractors"},
            {"name": "Jobsite Bluetooth speaker waterproof", "search": "jobsite Bluetooth speaker waterproof"},
            {"name": "UV protection sun hat contractors", "search": "UV sun protection hat contractors outdoor"},
            {"name": "Work gloves landscaping", "search": "work gloves landscaping thorn resistant"},
            {"name": "Yeti Roadie cooler for long days", "search": "Yeti Roadie cooler truck"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
            {"name": "Portable power bank", "search": "portable power bank high capacity field"},
        ]
    },

    "general_contractor": {
        "label": "General Contractor",
        "full_name": "General Contractors",
        "software": ["jobber", "workyard"],
        "primary_software": "workyard",
        "pain_points": [
            "coordinating multiple subcontractors",
            "tracking project budgets vs actuals",
            "managing change orders efficiently",
            "keeping clients updated on progress",
            "submitting accurate bids fast"
        ],
        "amazon_products": [
            {"name": "Bosch laser distance measure", "search": "Bosch laser distance measure GLM"},
            {"name": "Digital level smart level", "search": "digital smart level contractors"},
            {"name": "Rugged laptop for job site", "search": "rugged laptop job site contractors"},
            {"name": "Truck bed organizer system", "search": "truck bed organizer system contractors"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Portable generator inverter", "search": "portable inverter generator quiet contractors"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
            {"name": "Hard hat contractor ANSI", "search": "hard hat contractor ANSI vented"},
        ]
    },

    "painting": {
        "label": "Painting",
        "full_name": "Painting Contractors",
        "software": ["jobber", "housecall_pro"],
        "primary_software": "jobber",
        "pain_points": [
            "quoting jobs accurately without underselling",
            "scheduling crews around weather",
            "tracking paint and material costs per job",
            "collecting payments at job completion",
            "managing customer communication during multi-day jobs"
        ],
        "amazon_products": [
            {"name": "Disposable shoe covers (box of 100)", "search": "disposable shoe covers contractors box"},
            {"name": "Knee pads for painters", "search": "knee pads painters comfortable heavy duty"},
            {"name": "Respirator mask for paint fumes", "search": "respirator mask paint fumes half face"},
            {"name": "Canvas drop cloths heavy duty", "search": "canvas drop cloths heavy duty painters"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Rugged tablet for estimates", "search": "rugged tablet field estimates contractors"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
            {"name": "Work gloves painters", "search": "nitrile work gloves painters box"},
        ]
    },

    "cleaning": {
        "label": "Cleaning",
        "full_name": "Cleaning Service Businesses",
        "software": ["jobber", "housecall_pro"],
        "primary_software": "housecall_pro",
        "pain_points": [
            "managing recurring client schedules",
            "tracking which cleaners go to which homes",
            "handling last-minute cancellations",
            "collecting payment reliably",
            "communicating with clients between visits"
        ],
        "amazon_products": [
            {"name": "Disposable nitrile gloves (box of 100)", "search": "disposable nitrile gloves box cleaning"},
            {"name": "Microfiber cloths bulk pack", "search": "microfiber cloths bulk pack cleaning"},
            {"name": "Heavy duty contractor trash bags", "search": "heavy duty contractor trash bags"},
            {"name": "Caddy organizer for cleaning supplies", "search": "cleaning supplies caddy organizer"},
            {"name": "Rugged tablet for scheduling", "search": "rugged tablet field waterproof contractors"},
            {"name": "Shoe covers for cleaners", "search": "disposable shoe covers contractors box"},
            {"name": "Portable vacuum handheld", "search": "portable handheld vacuum powerful cordless"},
            {"name": "Truck tablet mount", "search": "truck tablet mount adjustable"},
        ]
    },
}

# --- Content types the bot cycles through per trade ---
CONTENT_TYPES = [
    "best_software",        # "Best Software for [Trade] in 2026"
    "comparison",           # "[Software A] vs [Software B] for [Trade]"
    "review",               # "[Software] Review: Honest Pros and Cons"
    "pain_point",           # "How to Stop [Pain Point] as a [Trade]"
    "tech_setup",           # "Best Tech Setup for [Trade] Contractors"
    "free_tools",           # "Best Free Tools for Solo [Trade] Contractors"
    "how_to",               # "How to Send Professional Quotes as a [Trade]"
    "buyer_guide",          # "Complete Software Buyer's Guide for [Trade]"
]
