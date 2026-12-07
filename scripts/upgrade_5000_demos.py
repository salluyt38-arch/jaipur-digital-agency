"""
Builds 5,000 next-level Jaipur Contractor & All-Category websites using shared showcase.css + agency-runtime.js.
Outputs:
- 5,000 HTML pages in 13_Website_Demos/generated_pages/
- assets/clients.json
- assets/category_defaults.json
- clients_5000_list.csv
"""
import csv
import hashlib
import html
import json
import os
import urllib.parse

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_JSON = os.path.join(BASE_DIR, "scripts", "clients_5000_source.json")
OVERRIDES_JSON = os.path.join(BASE_DIR, "scripts", "client_overrides.json")
PAGES_DIR = os.path.join(BASE_DIR, "13_Website_Demos", "generated_pages")
CLIENTS_JSON = os.path.join(BASE_DIR, "assets", "clients.json")
DEFAULTS_JSON = os.path.join(BASE_DIR, "assets", "category_defaults.json")
CSV_OUT = os.path.join(BASE_DIR, "clients_5000_list.csv")
LIVE_BASE = "https://salluyt38-arch.github.io/jaipur-digital-agency/"

CATEGORY_GALLERIES = {
    "contractors": ["../../assets/images/contractors/contractors_1.jpg", "../../assets/images/contractors/contractors_2.jpg", "../../assets/images/contractors/contractors_3.jpg"],
    "interiors": ["../../assets/images/interiors/interiors_1.jpg", "../../assets/images/properties/img_2.jpg", "../../assets/images/kitchen/kitchen_1.jpg"],
    "electrical": ["../../assets/images/electrical/electrical_1.jpg", "../../assets/images/solar/solar_1.jpg", "../../assets/images/hardware/hardware_1.jpg"],
    "plumbing": ["../../assets/images/plumbing/plumbing_1.jpg", "../../assets/images/hardware/hardware_1.jpg", "../../assets/images/interiors/interiors_1.jpg"],
    "painting": ["../../assets/images/painting/painting_1.jpg", "../../assets/images/interiors/interiors_1.jpg", "../../assets/images/contractors/contractors_2.jpg"],
    "solar": ["../../assets/images/solar/solar_1.jpg", "../../assets/images/solar/solar_2.jpg", "../../assets/images/solar/solar_3.jpg"],
    "fabrication": ["../../assets/images/fabrication/fabrication_1.jpg", "../../assets/images/contractors/contractors_2.jpg", "../../assets/images/hardware/hardware_1.jpg"],
    "kitchen": ["../../assets/images/kitchen/kitchen_1.jpg", "../../assets/images/interiors/interiors_1.jpg", "../../assets/images/properties/img_4.jpg"],
    "properties": [f"../../assets/images/properties/img_{i}.jpg" for i in range(1, 6)],
    "restaurant": [f"../../assets/images/restaurant/img_{i}.jpg" for i in range(1, 6)],
    "fitness": [f"../../assets/images/fitness/img_{i}.jpg" for i in range(1, 6)],
    "school": [f"../../assets/images/school/img_{i}.jpg" for i in range(1, 6)],
    "bangles": [f"../../assets/images/bangles/img_{i}.jpg" for i in range(1, 7)],
    "clinics": ["../../assets/images/clinics/clinics_1.jpg", "../../assets/images/school/img_3.jpg", "../../assets/images/salons/salons_1.jpg"],
    "salons": ["../../assets/images/salons/salons_1.jpg", "../../assets/images/boutiques/boutiques_1.jpg", "../../assets/images/bangles/img_2.jpg"],
    "boutiques": ["../../assets/images/boutiques/boutiques_1.jpg", "../../assets/images/bangles/img_1.jpg", "../../assets/images/bangles/img_3.jpg"],
    "autocare": ["../../assets/images/autocare/autocare_3.jpg", "../../assets/images/hardware/hardware_1.jpg", "../../assets/images/electrical/electrical_1.jpg"],
    "travel": ["../../assets/images/travel/travel_1.jpg", "../../assets/images/properties/img_1.jpg", "../../assets/images/restaurant/img_1.jpg"],
    "hardware": ["../../assets/images/hardware/hardware_1.jpg", "../../assets/images/plumbing/plumbing_1.jpg", "../../assets/images/electrical/electrical_1.jpg"],
}

THEMES = [
    {"name": "Royal Emerald", "primary": "#065f46", "secondary": "#059669", "accent": "#f59e0b", "surface": "#ecfdf5", "dark": "#022c22", "hfont": "'Playfair Display', serif", "bfont": "'Plus Jakarta Sans', sans-serif"},
    {"name": "Jaipur Terracotta", "primary": "#9a3412", "secondary": "#ea580c", "accent": "#fbbf24", "surface": "#fff7ed", "dark": "#431407", "hfont": "'Cormorant Garamond', serif", "bfont": "'DM Sans', sans-serif"},
    {"name": "Indigo Heritage", "primary": "#1e3a8a", "secondary": "#2563eb", "accent": "#f59e0b", "surface": "#eff6ff", "dark": "#0f172a", "hfont": "'Outfit', sans-serif", "bfont": "'Plus Jakarta Sans', sans-serif"},
    {"name": "Ruby Pink City", "primary": "#9d174d", "secondary": "#db2777", "accent": "#fbbf24", "surface": "#fdf2f8", "dark": "#500724", "hfont": "'Playfair Display', serif", "bfont": "'Poppins', sans-serif"},
    {"name": "Obsidian Gold", "primary": "#18181b", "secondary": "#3f3f46", "accent": "#eab308", "surface": "#f4f4f5", "dark": "#09090b", "hfont": "'Syne', sans-serif", "bfont": "'DM Sans', sans-serif"},
    {"name": "Teal Minimalist", "primary": "#115e59", "secondary": "#0d9488", "accent": "#fb7185", "surface": "#f0fdfa", "dark": "#042f2e", "hfont": "'Montserrat', sans-serif", "bfont": "'Poppins', sans-serif"},
    {"name": "Saffron Amber", "primary": "#b45309", "secondary": "#d97706", "accent": "#10b981", "surface": "#fffbeb", "dark": "#451a03", "hfont": "'Outfit', sans-serif", "bfont": "'DM Sans', sans-serif"},
    {"name": "Cobalt Slate", "primary": "#0f172a", "secondary": "#0284c7", "accent": "#f59e0b", "surface": "#f0f9ff", "dark": "#020617", "hfont": "'Montserrat', sans-serif", "bfont": "'Plus Jakarta Sans', sans-serif"},
    {"name": "Forest Bronze", "primary": "#365314", "secondary": "#65a30d", "accent": "#facc15", "surface": "#f7fee7", "dark": "#1a2e05", "hfont": "'Playfair Display', serif", "bfont": "'Poppins', sans-serif"},
    {"name": "Maroon Sandstone", "primary": "#7f1d1d", "secondary": "#dc2626", "accent": "#fde047", "surface": "#fef2f2", "dark": "#450a0a", "hfont": "'Cormorant Garamond', serif", "bfont": "'Plus Jakarta Sans', sans-serif"},
]

LAYOUTS = ["Split Luxe", "Cinema Glass", "Editorial Bento", "Architectural Grid"]

SPECS = {
    "contractors": {
        "calc": ("Turnkey Construction Cost Estimator", "Built-Up Area (Sq. Ft.)", [("1350", "Basic Structure (₹1,350 / sq.ft)"), ("1650", "Standard Turnkey (₹1,650 / sq.ft)"), ("2100", "Luxury Villa Finish (₹2,100 / sq.ft)")]),
        "hours": "Mon–Sat: 9:00 AM – 7:30 PM",
        "services": [
            ("Turnkey", "🏗️ With-Material House Construction", "Complete RCC structure, brickwork, plaster, wiring & flooring with branded cement/steel.", "₹1,650 / sq.ft"),
            ("Structure", "🧱 Grey Structure / Labour Contract", "Accurate engineering layout, shuttering, bar bending & curing by skilled masons.", "₹260 / sq.ft"),
            ("Renovation", "🔨 Home Remodeling & Extension", "Structural floor additions, balcony remodeling & reinforcement across Jaipur.", "Custom Quote"),
            ("Commercial", "🏢 Commercial Showrooms & Offices", "Fast-track structural and elevation execution with JDA/municipal compliance.", "₹1,450 / sq.ft"),
        ],
        "highlights": ["ISI Certified UltraTech/ACC & Jindal Steel", "Written Fixed-Timeline Milestone Agreement", "Daily WhatsApp Site Progress Photos", "5-Year Structural & Leakage Warranty", "Dedicated Civil Engineer Supervision", "Zero Hidden Escalation Charges"],
    },
    "interiors": {
        "calc": ("Interior & False Ceiling Cost Estimator", "Carpet Area (Sq. Ft.)", [("850", "Essential Flat Package (₹850 / sq.ft)"), ("1250", "Designer 3BHK Interior (₹1,250 / sq.ft)"), ("1750", "Luxury Villa Bespoke (₹1,750 / sq.ft)")]),
        "hours": "Daily: 10:00 AM – 8:00 PM",
        "services": [
            ("Ceilings", "✨ Gypsum & POP False Ceiling + LED", "Acoustic Saint-Gobain gypsum boards with concealed cove profile lighting.", "₹95 / sq.ft"),
            ("Turnkey", "🛋️ Complete 2BHK/3BHK Home Interior", "Wardrobes, TV console, beds, wall paneling & curtains customized to space.", "₹4.8L Onwards"),
            ("Woodwork", "🪵 Custom Wardrobes & TV Units", "BWP Marine Ply with HDHMR shutters & Hettich soft-close hardware.", "₹1,350 / sq.ft"),
            ("Design", "📐 3D Interior Renders & Layout Plan", "Photorealistic 3D walkthroughs before carpenter or civil work starts.", "₹15,000 / Flat"),
        ],
        "highlights": ["Free 3D Visualization with Turnkey Orders", "BWP Waterproof Marine Plywood Only", "45-Day Guaranteed Handover", "10-Year Hardware & Laminate Warranty", "Clean On-Site Factory Edge-Banding", "Transparent Itemized BOQ"],
    },
    "electrical": {
        "calc": ("House Wiring & Panel Estimator", "Floor Area (Sq. Ft.)", [("120", "Standard Concealed Wiring (₹120 / sq.ft)"), ("165", "Modular Smart Switches (₹165 / sq.ft)"), ("220", "Commercial 3-Phase Load (₹220 / sq.ft)")]),
        "hours": "Daily: 8:30 AM – 9:00 PM (Emergency Support)",
        "services": [
            ("Wiring", "⚡ Complete Concealed House Rewiring", "Havells/Finolex FR-LSH copper wiring with proper earthing & MCB distribution.", "₹120 / sq.ft"),
            ("Backup", "🔋 Inverter, Stabilizer & DG Changeover", "Clean dual-load inverter wiring and automatic phase changeover panels.", "₹1,499 Visit"),
            ("Lighting", "💡 Architectural Chandelier & Profile LED", "Indoor cove strips, gate pillar lights, garden bollards & ceiling fans.", "₹250 / Point"),
            ("Maintenance", "🔧 Fault Finding, Earthing & MCB Repair", "Rapid 60-minute electrician dispatch for short-circuits and tripping.", "₹299 Inspection"),
        ],
        "highlights": ["Licensed & Safety-Certified Electricians", "100% Genuine Havells / Polycab / Schneider", "Proper Chemical Copper Earthing", "Neat Phase-Balanced DB Labeling", "60-Minute Rapid Jaipur Dispatch", "1-Year Workmanship Guarantee"],
    },
    "plumbing": {
        "calc": ("Plumbing & Sanitary Work Estimator", "Bathroom / Area Units (Count x100)", [("85", "CPVC Concealed Bathroom (₹85 / unit)"), ("120", "Jaquar/Kohler Luxury Bath (₹120 / unit)"), ("160", "Full House Pipeline + Tank (₹160 / unit)")]),
        "hours": "Daily: 8:00 AM – 9:00 PM",
        "services": [
            ("Pipelines", "🚰 CPVC & UPVC Concealed Piping", "Leak-proof Astral/Ashirvad pipeline installation with 10-bar pressure testing.", "₹85 / sq.ft"),
            ("Sanitary", "🚿 Jaquar / Kohler Sanitary & Diverters", "Wall-hung WC, concealed cistern, rain shower & vanity installation.", "₹799 / Fitting"),
            ("Pumps", "💧 Overhead Tank, RO & Pressure Booster", "Automatic tank level controllers and Grundfos/Crompton pressure pumps.", "₹1,299 Setup"),
            ("Repairs", "🔍 Thermal Leakage & Waterproof Grouting", "Zero-breakage tile joint sealing and seepage blockage repair.", "₹399 Inspection"),
        ],
        "highlights": ["10-Bar Pressure Tested Pipelines", "Astral & Ashirvad Certified Fitters", "Zero-Damage Core Cutting", "Epoxy Waterproof Tile Grouting", "Emergency Pipe Burst Repair", "Upfront Labour + Fitting Estimate"],
    },
    "painting": {
        "calc": ("Home Painting & Waterproofing Estimator", "Paintable Area (Sq. Ft.)", [("18", "Tractor Emulsion Refresh (₹18 / sq.ft)"), ("28", "Asian Paints Royale Luxury (₹28 / sq.ft)"), ("42", "Exterior Apex + Damp Proof (₹42 / sq.ft)")]),
        "hours": "Mon–Sun: 9:00 AM – 8:00 PM",
        "services": [
            ("Interior", "🎨 Interior Putty, Primer & Royale Finish", "2 coats Birla/JK putty, dust-free sanding & washable luxury emulsion.", "₹26 / sq.ft"),
            ("Exterior", "🏠 Weatherproof Apex Ultima Exterior", "UV & monsoon-resistant exterior coating suited for Jaipur heat.", "₹30 / sq.ft"),
            ("Waterproof", "🛡️ Terrace & Wall Damp-Proofing", "Dr. Fixit / Asian Damp Proof membrane treatment stopping seepage permanently.", "₹42 / sq.ft"),
            ("Textures", "✨ Designer Stencils, Royal Play & Polish", "Accent walls, metallic finishes & wooden door PU melamine polish.", "₹65 / sq.ft"),
        ],
        "highlights": ["100% Sealed Asian / Berger Paint Cans", "Furniture & Floor Masking Protection", "Mechanized Vacuum Sanding", "Moisture Meter Damp Inspection", "On-Time Completion Guarantee", "Free Shade Card Consultation at Home"],
    },
    "solar": {
        "calc": ("Solar Rooftop Cost & Savings Estimator", "Required Capacity (Enter 300 for 3kW, 500 for 5kW)", [("550", "3 kW On-Grid (₹55,000 / kW)"), ("520", "5 kW Home/Office (₹52,000 / kW)"), ("490", "10 kW Commercial (₹49,000 / kW)")]),
        "hours": "Mon–Sat: 9:30 AM – 7:00 PM",
        "services": [
            ("Residential", "☀️ 3 kW On-Grid Home Solar (PM Surya Ghar)", "Mono-PERC / TOPCon bifacial panels + JVVNL net metering & subsidy assistance.", "₹1.65L (Subsidy Eligible)"),
            ("Commercial", "🏭 5 kW – 25 kW Commercial Rooftop", "Cut office/school/factory electricity bills by up to 85% with 3-year ROI.", "₹49,000 / kW"),
            ("Hybrid", "🔋 Hybrid Solar with Lithium Battery", "Seamless power backup for areas with voltage fluctuation or outages.", "₹2.35L Onwards"),
            ("AMC", "🧽 Solar Panel Cleaning & Health Audit", "De-mineralized wash, inverter thermography & generation optimization.", "₹999 / Visit"),
        ],
        "highlights": ["PM Surya Ghar Subsidy Paperwork Included", "JVVNL Net Metering End-to-End Approval", "25-Year Linear Panel Output Warranty", "Hot-Dip Galvanized Elevated Structures", "Real-Time Mobile App Generation Tracking", "Free Rooftop Shadow Analysis in Jaipur"],
    },
    "fabrication": {
        "calc": ("MS/SS Fabrication & Shed Estimator", "Fabrication Area (Sq. Ft.)", [("140", "MS Safety Grill / Window Gate (₹140 / sq.ft)"), ("185", "Roofing Tin / Pergola Shed (₹185 / sq.ft)"), ("320", "SS 304 Glass Railing (₹320 / sq.ft)")]),
        "hours": "Mon–Sat: 9:00 AM – 8:00 PM",
        "services": [
            ("Gates", "🚪 CNC Laser-Cut Main Gates & MS Grills", "Heavy-gauge Tata/Apollo steel designer main gates with red-oxide & PU paint.", "₹160 / sq.ft"),
            ("Railings", "✨ SS 304 Balcony & Toughened Glass Railings", "Rust-proof Jindal SS 304 pipes with 12mm toughened glass fittings.", "₹340 / sq.ft"),
            ("Sheds", "🏗️ Terrace Pergola, Parking & Industrial Sheds", "Color-coated JSW sheets, polycarbonate roofs & structural trusses.", "₹185 / sq.ft"),
            ("Shutters", "🏪 Motorized Rolling Shutters & Collapsible Gates", "High-security heavy channel shop shutters with remote motor options.", "₹190 / sq.ft"),
        ],
        "highlights": ["Genuine Tata & Jindal SS 304 Material", "Rust-Proof Epoxy Primer & Finish", "Precision Laser & CNC Designs", "On-Site Measurement & Fast Welding", "Heavy Wind-Load Tested Roof Trusses", "Transparent Per-Kg / Per-Sq.Ft Billing"],
    },
    "kitchen": {
        "calc": ("Modular Kitchen Budget Estimator", "Kitchen Running Feet (Enter 100 for 10ft)", [("1350", "Acrylic / Laminate Finish (₹1,350 / unit)"), ("1750", "PU Matt BWP Marine Ply (₹1,750 / unit)"), ("2200", "Glass & Tandem Hettich Suite (₹2,200 / unit)")]),
        "hours": "Daily: 10:00 AM – 8:00 PM",
        "services": [
            ("Modular", "🍳 L-Shaped & U-Shaped Modular Kitchen", "Moisture-proof BWP plywood carcass with soft-close Hettich/Hafele channels.", "₹1.35L Onwards"),
            ("Wardrobes", "🚪 Sliding & Hinged Floor-to-Ceiling Wardrobes", "Profile glass doors, sensor LED strips & dedicated locker drawers.", "₹1,450 / sq.ft"),
            ("Hardware", "⚙️ Chimney, Built-in Hob & Pantry Tall Unit", "Elica/Faber ducted chimneys, magic corners & oil pull-outs.", "₹24,999 Bundle"),
            ("Countertop", "🪨 Quartz & Granite Countertop Fabrication", "Stain-proof Kalinga/Nano quartz slabs with undermount sink fitting.", "₹450 / sq.ft"),
        ],
        "highlights": ["Factory-Pressed German Edge Banding", "Termite & Water Resistant BWP Ply", "3D Kitchen Ergonomic Layout Included", "10-Year Soft-Close Hardware Warranty", "30-Day Clean Home Installation", "Free Site Measurement across Jaipur"],
    },
    "properties": {
        "hours": "Mon–Sun: 9:30 AM – 7:30 PM",
        "services": [
            ("Flats", "🏡 3 BHK Signature Residences", "Spacious ready-to-move apartments with modular kitchen & covered parking.", "₹46L Onwards"),
            ("Flats", "🏢 2 BHK JDA Approved Homes", "Prime gated societies with loan approval from SBI, HDFC & ICICI.", "₹32L Onwards"),
            ("Villas", "🏛️ Independent Duplex Villas", "Private lawn, terrace sit-out & Italian marble finish in prime colonies.", "₹82L Onwards"),
            ("Plots", "📍 JDA Patta Residential & Corner Plots", "Clear-title investment plots on wide 40ft/60ft sector roads.", "₹3,400 / sq.ft"),
        ],
        "highlights": ["100% RERA & JDA Clear Title", "0% Hidden Brokerage Desk", "85–90% Bank Loan Assistance", "Chauffeur-Driven Free Site Visits", "24×7 Security & Gated Community", "Transparent Registry Guidance"],
    },
    "restaurant": {
        "hours": "Daily: 11:00 AM – 11:30 PM",
        "services": [
            ("Thali", "👑 Maharaja Rajasthani Royal Thali", "Dal Baati Churma, Gatte ki Sabzi, Ker Sangri, Missi Roti & Chhena Sweet.", "₹349 / Thali"),
            ("Starters", "🧀 Tandoori Paneer Tikka & Platter", "Smoked cottage cheese, hara bhara kabab & crispy starters with mint dip.", "₹259 Onwards"),
            ("Mains", "🍛 Chef Special North Indian & Combos", "Kadai Paneer, Dal Makhani, Garlic Naan & Jeera Rice family combos.", "₹299 / Combo"),
            ("Cafe", "☕ Belgian Cold Coffee & Wood-Fired Pizza", "Fresh stone-baked pizzas, loaded pastas & thick cold brew shakes.", "₹169 Onwards"),
        ],
        "highlights": ["FSSAI Certified Hygienic Kitchen", "Separate Pure Veg & Jain Preparation", "AC Family Hall + Rooftop Seating", "Birthday & Kitty Party Buffets", "30-Min Direct WhatsApp Delivery", "Free High-Speed Wi-Fi"],
    },
    "fitness": {
        "hours": "5:30 AM – 11:00 AM | 4:00 PM – 10:00 PM",
        "services": [
            ("Plans", "🔥 Monthly Transformation Pass", "Unlimited gym floor + cardio theater + general coach guidance + locker.", "₹1,499 / Mo"),
            ("Plans", "🏆 Quarterly Pro Membership (Best Value)", "90 days full access + InBody scan + custom Indian diet chart.", "₹3,699 / Qtr"),
            ("Programs", "💪 Strength, Squat Racks & Free Weights", "Imported biomechanical machines, deadlift platforms & Olympic racks.", "Included"),
            ("Batches", "🧘 Morning Zumba, Yoga & HIIT Studio", "Dedicated women's batch & high-energy evening fat-burn group classes.", "6:30 AM / 6:30 PM"),
        ],
        "highlights": ["Certified Male & Female Trainers", "Free 1-Day Trial Pass Before Joining", "Dedicated Women's Morning Batch", "Steam Bath, Showers & Digital Lockers", "30-Day InBody Composition Tracking", "Spacious Fully Air-Conditioned Floor"],
    },
    "school": {
        "hours": "Mon–Sat: 8:00 AM – 4:00 PM",
        "services": [
            ("School", "📘 Primary & Middle Wing (Nursery – VIII)", "Activity-based CBSE/RBSE curriculum, English fluency & Olympiad prep.", "Admissions Open"),
            ("School", "🎓 Senior Secondary (IX–XII Sci & Comm)", "Weekly OMR tests, practical science labs & career mentoring.", "Merit Scholarships"),
            ("Coaching", "🎯 IIT-JEE / NEET / Foundation Batches", "Small focused batches by senior faculty with daily doubt counters.", "₹2,400 / Mo"),
            ("Skills", "💻 Robotics, Coding & Spoken English", "Modern computer lab, debate clubs & sports academy coaching.", "Included"),
        ],
        "highlights": ["Up to 50% Merit Scholarship Test", "Smart Digital AC Classrooms", "GPS-Tracked Buses across Jaipur", "100% CCTV Monitored Safe Campus", "3-Day Free Demo Classes", "Regular Parent Progress Reports"],
    },
    "bangles": {
        "hours": "Daily: 10:00 AM – 9:00 PM",
        "services": [
            ("Bridal", "💍 Royal Bridal Suhag Chuda Set", "Handcrafted maroon & gold lac chuda with kundan & pearl inlay.", "₹1,299 Onwards"),
            ("Lac", "🎨 Authentic Jaipur Lac Bangle Box (12 Pcs)", "Skin-safe natural shellac bangles hand-painted by Johri Bazar artisans.", "₹299 / Box"),
            ("Kundan", "✨ Kundan Meenakari Bridal Choker & Kada", "Statement wedding jewelry combo in velvet presentation box.", "₹2,499 Onwards"),
            ("Wholesale", "🎁 Sangeet Return Gift & Bulk Packs", "25+ colorful lac & glass bangle potli favors at wholesale pricing.", "Factory Rate"),
        ],
        "highlights": ["100% Handmade Authentic Jaipur Lac", "Custom Sizes: 2.2, 2.4, 2.6, 2.8", "Color-Matched to Bridal Lehenga", "Retail + Worldwide Wholesale Shipping", "Shockproof Bubble-Wrap Packaging", "Direct Artisan Workshop Pricing"],
    },
    "clinics": {
        "hours": "Mon–Sat: 9:30 AM – 2:00 PM | 5:00 PM – 8:30 PM",
        "services": [
            ("Consult", "🩺 Specialist Consultation & Checkup", "Thorough digital diagnosis, vitals check & personalized prescription plan.", "₹300 / Visit"),
            ("Dental", "🦷 Painless RCT, Scaling & Smile Design", "Ultrasonic scaling, ceramic crowns & invisible aligner consultation.", "₹799 Onwards"),
            ("Implants", "🔬 Digital X-Ray & Dental Implants", "Zero-pain implant placement with biocompatible titanium fixtures.", "₹14,999 Onwards"),
            ("Care", "💊 Preventive Health & Family Care Plans", "Annual wellness checkups, child care & senior citizen monitoring.", "₹1,499 / Yr"),
        ],
        "highlights": ["Autoclave Class-B 100% Sterilization", "Zero-Wait Priority Slot Booking", "Senior Experienced Doctors & Dentists", "Digital RVG X-Ray & Intraoral Camera", "Cashless / UPI & Transparent Receipts", "Emergency Walk-In Support"],
    },
    "salons": {
        "hours": "Daily: 10:00 AM – 9:00 PM",
        "services": [
            ("Bridal", "👰 HD & Airbrush Bridal Makeup Package", "Pre-bridal facials, saree draping, hair styling & trial session.", "₹12,999 Onwards"),
            ("Hair", "✂️ Keratin, Smoothening & Global Color", "L'Oréal & Schwarzkopf damage-free smoothing, balayage & haircuts.", "₹2,499 Onwards"),
            ("Skin", "✨ HydraFacial & Detan Glow Rituals", "Instant glass-skin brightening facials & botanical skin therapies.", "₹1,199 / Session"),
            ("Grooming", "💅 Party Makeup, Nails & Groom Styling", "Gel nail extensions, party glam & men's luxury grooming.", "₹699 Onwards"),
        ],
        "highlights": ["Certified Makeup & Hair Artists", "100% Original MAC / L'Oréal / O3+", "Sanitized Single-Use Disposable Kits", "Private Bridal Dressing Suite", "Home Service Option in Jaipur", "Seasonal Festive Combo Discounts"],
    },
    "boutiques": {
        "hours": "Daily: 10:30 AM – 9:00 PM",
        "services": [
            ("Bridal", "👗 Custom Bridal Lehenga & Designer Sarees", "Hand-embroidered gota patti, zardozi & bandhej bridal couture.", "₹8,500 Onwards"),
            ("Stitching", "🧵 Bespoke Designer Blouse & Suit Tailoring", "Perfect fit trial, padding, tassels & 48-hour express delivery.", "₹650 Onwards"),
            ("Ethnic", "✨ Festive Kurtis, Co-ord Sets & Anarkalis", "Pure Jaipur handblock cotton, chanderi & muslin daily/party wear.", "₹1,199 Onwards"),
            ("Bulk", "🎁 Wedding Trousseau & Family Uniform Sets", "Coordinated haldi, mehndi & family outfits custom stitched to measure.", "Wholesale Price"),
        ],
        "highlights": ["Custom Measurements & Free Alteration", "Authentic Jaipur Handblock & Gota Patti", "48-Hour Express Bridal Blouse Fitting", "Video Call Fabric Selection Support", "Pan-India Insured Courier Delivery", "Direct Boutique Designer Consultation"],
    },
    "autocare": {
        "hours": "Daily: 9:00 AM – 8:00 PM",
        "services": [
            ("Service", "🚗 Periodic Car Service & Synthetic Oil", "5W-30/40 Castrol/Mobil oil, genuine filters, 40-point inspection & wash.", "₹2,499 Onwards"),
            ("AC", "❄️ Car AC Gas Refill & Cooling Coil Clean", "R134a genuine refrigerant top-up & compressor health check.", "₹1,199 / Refill"),
            ("Detailing", "✨ 9H Ceramic Coating & Rubbing Polish", "3M interior deep dry-clean, swirl removal & hydrophobic ceramic shield.", "₹1,499 Onwards"),
            ("Body", "🛠️ Denting, Booth Painting & Insurance Cashless", "Computerized color match & battery/towing roadside assistance.", "Free Estimate"),
        ],
        "highlights": ["OEM Genuine Spare Parts Warranty", "Live WhatsApp Old-Part Photos", "60-Min Express Servicing Bay", "24×7 Jaipur Breakdown Jumpstart", "Complimentary Foam Wash on Service", "50% Cheaper Than Authorized Centers"],
    },
    "travel": {
        "hours": "24×7 Booking & Airport Pickup Support",
        "services": [
            ("Cabs", "🚕 Jaipur Local Sightseeing (8 Hr / 80 Km)", "AC Dzire/Etios covering Amer Fort, Hawa Mahal, City Palace & Nahargarh.", "₹1,799 / Day"),
            ("Outstation", "🛣️ Udaipur / Jodhpur / Khatu Shyam / Delhi", "Clean Innova Crysta, Ertiga & Tempo Travellers with polite drivers.", "₹12 / Km Onwards"),
            ("Packages", "🏰 Royal Rajasthan 4N/5D Family Tour", "Jaipur–Ajmer–Pushkar–Udaipur complete hotels + sightseeing cab.", "₹9,999 / Person"),
            ("Airport", "✈️ Fixed-Rate Jaipur Airport Pick & Drop", "Guaranteed on-time pickup with zero surge pricing or night hassles.", "₹499 Flat"),
        ],
        "highlights": ["Well-Maintained AC Fleet (GPS Enabled)", "Verified Hindi & English Speaking Drivers", "Zero Hidden Toll or Driver Surprises", "Instant WhatsApp Cab Confirmation", "24×7 Airport & Railway Pickup", "Corporate & Wedding Fleet Bookings"],
    },
    "hardware": {
        "hours": "Mon–Sat: 9:30 AM – 8:30 PM",
        "services": [
            ("Sanitary", "🚰 Branded Pipes, Taps & Tanks (Wholesale)", "Astral CPVC pipes, Jaquar/Hindware fittings & Sintex water tanks.", "Dealer Rates"),
            ("Tools", "🔩 Power Tools, Fasteners & Plywood", "Bosch drills, angle grinders, locks, hinges & waterproof adhesives.", "GST Billing"),
            ("Electrical", "💡 LED Panels, Wires, Switches & Fans", "Havells, Anchor & Orient bulk contractor supply at wholesale margins.", "Bulk Discounts"),
            ("Delivery", "🚚 Same-Day Jaipur Site Material Dispatch", "Order via WhatsApp list and get direct delivery to your construction site.", "2-Hr Dispatch"),
        ],
        "highlights": ["100% Genuine Branded Materials", "Direct Contractor Wholesale Pricing", "Same-Day Auto/Tempo Site Delivery", "Proper GST Tax Invoice for Builders", "Easy Unused Material Return Policy", "WhatsApp Instant Quotation on List"],
    },
}


def main():
    with open(SOURCE_JSON, "r", encoding="utf-8") as f:
        clients = json.load(f)

    overrides = {}
    if os.path.isfile(OVERRIDES_JSON):
        with open(OVERRIDES_JSON, "r", encoding="utf-8") as f:
            overrides = json.load(f)

    # Clear generated_pages cleanly first
    os.makedirs(PAGES_DIR, exist_ok=True)
    for fn in os.listdir(PAGES_DIR):
        if fn.endswith(".html"):
            os.remove(os.path.join(PAGES_DIR, fn))

    # Build category_defaults.json for all 19 categories (for silent pre-built admin.html)
    cat_defaults = {}
    for c in clients:
        cat = c["category"]
        if cat not in cat_defaults:
            slug = c["category_slug"]
            sp = SPECS[slug]
            cat_defaults[cat] = {
                "tagline": f"Trusted {cat} Experts serving {c['jaipur_area']} & Jaipur with transparent pricing and rapid support.",
                "hours": sp["hours"],
                "services": [{"group": g, "title": t, "desc": d, "price": p} for g, t, d, p in sp["services"]],
            }
    with open(DEFAULTS_JSON, "w", encoding="utf-8") as f:
        json.dump(cat_defaults, f, ensure_ascii=False, indent=2)

    clients_index = []
    csv_rows = [["#", "Business Name", "Mobile Number", "Category", "Jaipur Area", "Source", "Live Website URL"]]

    for rec in clients:
        cid = int(rec["id"])
        slug = rec["category_slug"]
        ov = overrides.get(str(cid), {})
        bname = ov.get("name") or rec["business_name"]
        cat = rec["category"]
        area = ov.get("locality") or rec["jaipur_area"]
        raw_phone = str(ov.get("phone") or rec["mobile_number"])
        digits = "".join(ch for ch in raw_phone if ch.isdigit())[-10:]
        source = rec.get("source", "jaipur_catalog")

        sp = SPECS[slug]
        h = int(hashlib.md5(f"{cid}-{bname}".encode("utf-8")).hexdigest(), 16)
        theme = THEMES[h % len(THEMES)]
        layout = LAYOUTS[(h // 7) % len(LAYOUTS)]
        imgs = CATEGORY_GALLERIES[slug]
        hero_img = imgs[h % len(imgs)]
        gal_imgs = [imgs[(h + i) % len(imgs)] for i in range(3)]

        rating = round(4.5 + (h % 5) * 0.1, 1)
        rev_count = 95 + (h % 340)
        taglines = [
            f"Top-rated {cat} in {area}, Jaipur — transparent pricing, timely delivery & verified workmanship.",
            f"Trusted by {rev_count}+ Jaipur customers around {area} for reliable {cat} solutions.",
            f"Quality-assured {cat} specialist serving {area} & nearby Jaipur localities with instant WhatsApp support.",
        ]
        tagline = ov.get("tagline") or taglines[h % len(taglines)]
        hours = ov.get("hours") or sp["hours"]

        if isinstance(ov.get("services"), list) and ov["services"]:
            services = [(s.get("group", "Featured"), s.get("title", "Service"), s.get("desc", ""), s.get("price", "On Enquiry")) for s in ov["services"]]
        else:
            services = sp["services"]

        groups = []
        for grp, _, _, _ in services:
            if grp not in groups:
                groups.append(grp)
        tabs_html = '<button type="button" class="ftab active" data-filter="all">All Services</button>' + "".join(
            f'<button type="button" class="ftab" data-filter="{html.escape(g)}">{html.escape(g)}</button>' for g in groups
        )
        cards_html = "".join(
            f'''<article class="offer-card" data-group="{html.escape(grp)}">
              <div class="offer-head"><h3>{html.escape(title)}</h3><span class="offer-price">{html.escape(price)}</span></div>
              <p>{html.escape(desc)}</p>
              <a href="https://wa.me/91{digits}?text={urllib.parse.quote('Hi ' + bname + ', please share details for: ' + title)}" target="_blank" class="offer-link">Enquire on WhatsApp →</a>
            </article>'''
            for grp, title, desc, price in services
        )

        options_html = "".join(f'<option value="{html.escape(t)}">{html.escape(t)} ({html.escape(p)})</option>' for _, t, _, p in services)
        hi_html = "".join(f'<div class="hi-item">✓ {html.escape(x)}</div>' for x in sp["highlights"])
        gal_html = "".join(
            f'<figure class="gal-item"><img src="{im}" alt="{html.escape(bname)} {i+1}" loading="lazy"><figcaption>{html.escape(cat)} Showcase • {html.escape(area)}</figcaption></figure>'
            for i, im in enumerate(gal_imgs)
        )

        calc_html = ""
        if "calc" in sp:
            ctitle, clabel, ctiers = sp["calc"]
            tier_opts = "".join(f'<option value="{v}">{html.escape(lbl)}</option>' for v, lbl in ctiers)
            calc_html = f'''
            <div class="calc-box">
              <h3 class="section-title" style="font-size:1.45rem;">{html.escape(ctitle)}</h3>
              <p style="color:#64748b;font-size:0.92rem;">Adjust area/units &amp; finish grade to preview instant Jaipur market estimate.</p>
              <div class="calc-grid">
                <div>
                  <div class="field"><label for="calcArea">{html.escape(clabel)}</label><input id="calcArea" type="number" value="1000" min="10"></div>
                  <div class="field" style="margin-bottom:0;"><label for="calcTier">Quality / Package Grade</label><select id="calcTier">{tier_opts}</select></div>
                </div>
                <div class="calc-result">
                  <span style="font-size:0.82rem;font-weight:700;color:#475569;text-transform:uppercase;">Estimated Budget</span>
                  <strong id="calcResult">₹0</strong>
                  <a href="#book-now" class="btn btn-wa" style="padding:9px 16px;font-size:0.86rem;">Request Final Quote →</a>
                </div>
              </div>
            </div>'''

        b_esc = html.escape(bname)
        cat_esc = html.escape(cat)
        area_esc = html.escape(area)
        tag_esc = html.escape(tagline)
        wa_url = f"https://wa.me/91{digits}?text={urllib.parse.quote(f'Hello {bname}, I saw your Jaipur showcase and want details for {cat} in {area}.')}"
        maps_url = f"https://maps.google.com/?q={urllib.parse.quote(bname + ' ' + area + ' Jaipur')}"
        pay_url = f"../payment_page.html?client={urllib.parse.quote(bname)}&category={urllib.parse.quote(cat)}&amount=350"
        trust_html = (
            f'<span class="trust-pill">✓ Verified {area_esc} Business</span>'
            f'<span class="trust-pill">✓ Direct Owner Contact</span>'
            f'<span class="trust-pill">★ {rating} ({rev_count}+ Reviews)</span>'
        )

        if layout == "Split Luxe":
            hero_html = f'''<header class="hero hero-split"><div class="hero-grid">
              <div><span class="hero-kicker">{cat_esc} • {area_esc}, Jaipur</span><h1 data-bind="name">{b_esc}</h1><p class="hero-tagline" data-bind="tagline">{tag_esc}</p><div class="trust-row">{trust_html}</div>
              <div class="hero-cta"><a href="{wa_url}" data-bind-wa="1" target="_blank" class="btn btn-wa">💬 WhatsApp Enquiry</a><a href="tel:+91{digits}" data-bind-tel="full" class="btn btn-light">📞 Call +91 {digits}</a><a href="{pay_url}" class="btn btn-outline">₹350 Go-Live</a></div></div>
              <div class="hero-media"><img src="{hero_img}" alt="{b_esc}"><div class="media-badge">Serving {area_esc} &amp; Jaipur</div></div>
            </div></header>'''
        elif layout == "Cinema Glass":
            hero_html = f'''<header class="hero hero-cinema" style="background-image:linear-gradient(120deg,rgba(15,23,42,0.78),rgba(15,23,42,0.45)),url('{hero_img}');"><div class="hero-cinema-inner">
              <span class="hero-kicker">{cat_esc} • {area_esc}, Jaipur</span><h1 data-bind="name">{b_esc}</h1><p class="hero-tagline" data-bind="tagline">{tag_esc}</p><div class="trust-row">{trust_html}</div>
              <div class="hero-cta"><a href="{wa_url}" data-bind-wa="1" target="_blank" class="btn btn-wa">💬 Chat on WhatsApp</a><a href="tel:+91{digits}" data-bind-tel="short" class="btn btn-light">📞 +91 {digits}</a><a href="#book-now" class="btn btn-accent">⚡ Get Quote</a></div>
            </div></header>'''
        elif layout == "Editorial Bento":
            hero_html = f'''<header class="hero hero-editorial"><div class="editorial-wrap">
              <span class="hero-kicker">{cat_esc} • {area_esc}, Jaipur</span><h1 data-bind="name">{b_esc}</h1><p class="hero-tagline" data-bind="tagline">{tag_esc}</p>
              <div class="hero-cta" style="justify-content:center;"><a href="{wa_url}" data-bind-wa="1" target="_blank" class="btn btn-wa">💬 WhatsApp Direct</a><a href="tel:+91{digits}" data-bind-tel="full" class="btn btn-light">📞 Call +91 {digits}</a><a href="{pay_url}" class="btn btn-accent">🚀 Activate ₹350</a></div>
              <div class="editorial-banner"><img src="{hero_img}" alt="{b_esc}"><div class="trust-row editorial-trust">{trust_html}</div></div>
            </div></header>'''
        else:
            hero_html = f'''<header class="hero hero-arch"><div class="arch-grid">
              <div class="arch-card"><span class="hero-kicker">{cat_esc} • {area_esc}</span><h1 data-bind="name">{b_esc}</h1><p class="hero-tagline" data-bind="tagline">{tag_esc}</p><div class="trust-row">{trust_html}</div>
              <div class="hero-cta"><a href="{wa_url}" data-bind-wa="1" target="_blank" class="btn btn-wa">💬 WhatsApp Quote</a><a href="tel:+91{digits}" data-bind-tel="short" class="btn btn-accent">📞 +91 {digits}</a></div></div>
              <div class="arch-photos"><img src="{gal_imgs[0]}" alt="{b_esc} 1"><img src="{gal_imgs[1]}" alt="{b_esc} 2"><img src="{gal_imgs[2]}" alt="{b_esc} 3"></div>
            </div></header>'''

        cfg_json = json.dumps({
            "id": cid, "name": bname, "category": cat, "locality": f"{area}, Jaipur, Rajasthan",
            "phone": digits, "hours": hours, "tagline": tagline,
            "services": [{"group": g, "title": t, "desc": d, "price": p} for g, t, d, p in services],
        }, ensure_ascii=False).replace("</", "<\\/")

        rel_file = f"13_Website_Demos/generated_pages/{cid}_{slug}.html"
        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{b_esc} | {cat_esc} in {area_esc}, Jaipur</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=DM+Sans:wght@400;500;700&family=Montserrat:wght@600;800&family=Outfit:wght@600;800&family=Playfair+Display:wght@700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Poppins:wght@400;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../../assets/css/showcase.css" />
  <style>:root{{--primary:{theme['primary']};--secondary:{theme['secondary']};--accent:{theme['accent']};--surface:{theme['surface']};--dark:{theme['dark']};--hfont:{theme['hfont']};--bfont:{theme['bfont']};}}</style>
</head>
<body>
  <div class="topbar"><div class="topbar-inner"><span>📍 {area_esc}, Jaipur, Rajasthan • ⏰ {html.escape(hours)}</span><a href="tel:+91{digits}" data-bind-tel="short">📞 +91 {digits}</a></div></div>
  <nav class="topnav"><div class="topnav-inner"><a href="#" class="nav-brand" data-bind="name">{b_esc}</a><div class="nav-links"><a href="#offerings">Services</a><a href="#gallery">Gallery</a><a href="#book-now">Enquiry</a><a href="#faq">FAQ</a><a href="../../index.html">All 5,000 Demos</a><a href="{pay_url}" class="nav-pill">Activate ₹350</a></div></div></nav>
  {hero_html}
  <section class="section"><div class="info-strip">
    <div class="info-tile"><h4>📍 Location &amp; Service Area</h4><p><span data-bind="locality">{area_esc}, Jaipur, Rajasthan</span><br><a href="{maps_url}" target="_blank">Open Google Maps Directions →</a></p></div>
    <div class="info-tile"><h4>📞 Direct Phone &amp; WhatsApp</h4><p><strong data-bind="phone">+91 {digits}</strong><br><a href="{wa_url}" data-bind-wa="1" target="_blank">Message Directly on WhatsApp →</a></p></div>
    <div class="info-tile"><h4>⏰ Working Hours</h4><p><span data-bind="hours">{html.escape(hours)}</span><br>Category: <strong>{cat_esc}</strong></p></div>
  </div></section>
  <section class="section" id="offerings">
    <h2 class="section-title">{cat_esc} Services &amp; Rates <span id="customServiceBadge" style="display:none;font-size:0.75rem;background:#dcfce7;color:#166534;padding:4px 10px;border-radius:999px;vertical-align:middle;">Verified</span></h2>
    <p class="section-sub">Transparent local rates &amp; dedicated support across {area_esc}, Jaipur.</p>
    <div class="filter-tabs" id="filterTabs">{tabs_html}</div>
    <div class="offer-grid" id="offerGrid">{cards_html}</div>
    {calc_html}
  </section>
  <section class="section"><h2 class="section-title">Why Choose {b_esc}</h2><p class="section-sub">Trusted standards &amp; local Jaipur expertise.</p><div class="hi-grid">{hi_html}</div></section>
  <section class="section" id="gallery"><h2 class="section-title">Work &amp; Business Gallery</h2><p class="section-sub">Visual highlights for {cat_esc} in Jaipur.</p><div class="gal-grid">{gal_html}</div></section>
  <section class="section" id="book-now"><div class="split-panel">
    <div class="booking-card">
      <h3>Request Free Callback / Quote</h3>
      <form id="waBookingForm">
        <div class="field"><label for="custName">Your Full Name</label><input id="custName" type="text" placeholder="Enter your name" required /></div>
        <div class="field"><label for="custPhone">Your Mobile / WhatsApp Number</label><input id="custPhone" type="tel" pattern="[0-9+\\-\\s]{{10,15}}" placeholder="10-digit mobile number" required /></div>
        <div class="field"><label for="custChoice">Select Service Needed</label><select id="custChoice">{options_html}</select></div>
        <div class="field"><label for="custNote">Area / Requirement Details</label><input id="custNote" type="text" placeholder="e.g., {area_esc} visit tomorrow" /></div>
        <button type="submit" class="btn btn-wa" style="width:100%;justify-content:center;">💬 Send Enquiry on WhatsApp</button>
      </form>
      <div id="leadConfirmBox" style="display:none;margin-top:14px;padding:12px 14px;border-radius:10px;background:#ecfdf5;border:1px solid #86efac;color:#166534;font-size:0.9rem;font-weight:700;">✓ Thank you! Your enquiry has been received &amp; WhatsApp is opening now.</div>
    </div>
    <div>
      <h3 class="section-title" style="font-size:1.55rem;">Jaipur Customer Feedback ({rating}★ / {rev_count}+ Reviews)</h3>
      <div class="rev-grid" style="margin-top:14px;">
        <blockquote class="rev-card"><div class="rev-stars">★★★★★</div><p>"Very clear pricing and timely completion in {area_esc}. Responded immediately on WhatsApp!"</p><footer><strong>Rajesh Sharma</strong> • {area_esc}, Jaipur</footer></blockquote>
        <blockquote class="rev-card"><div class="rev-stars">★★★★★</div><p>"Honest communication, neat work, and fair Jaipur local rates. Highly recommended."</p><footer><strong>Anita Khandelwal</strong> • Verified Customer</footer></blockquote>
      </div>
    </div>
  </div></section>
  <section class="section" id="faq"><h2 class="section-title">Frequently Asked Questions</h2><div class="faq-list" style="margin-top:14px;">
    <details class="faq-item" open><summary>Do you serve areas outside {area_esc} in Jaipur?</summary><p>Yes! While our primary hub is {area_esc}, we cover Mansarovar, Vaishali Nagar, Malviya Nagar, C-Scheme, Jagatpura, Sodala &amp; Vidhyadhar Nagar.</p></details>
    <details class="faq-item"><summary>How quickly can I get a quotation or appointment?</summary><p>Submit your mobile number above or message directly on WhatsApp (+91 {digits}) for an instant response within 15 minutes.</p></details>
  </div></section>
  <section class="section"><div class="claim-box">
    <h2>Activate This Website Permanently for Only ₹350</h2>
    <p>Make {b_esc} live with custom phone (+91 {digits}), WhatsApp enquiry alerts, Google Maps directions &amp; category estimator.</p>
    <a href="{pay_url}" class="btn btn-wa" style="font-size:1.04rem;padding:14px 32px;">🚀 Pay ₹350 via UPI &amp; Go Live</a>
  </div></section>
  <a href="{wa_url}" data-bind-wa="1" target="_blank" class="floating-wa" title="WhatsApp {b_esc}">💬</a>
  <footer class="site-footer">&copy; 2026 <span data-bind="name">{b_esc}</span> • <span data-bind="locality">{area_esc}, Jaipur</span> • Built by <a href="../../index.html">Jaipur Digital Agency</a></footer>
  <script id="clientDefaultConfig" type="application/json">{cfg_json}</script>
  <script src="../../assets/js/agency-runtime.js"></script>
</body>
</html>"""

        with open(os.path.join(BASE_DIR, rel_file), "w", encoding="utf-8") as out:
            out.write(page_html)

        clients_index.append({
            "id": cid,
            "name": bname,
            "category": cat,
            "category_slug": slug,
            "locality": f"{area}, Jaipur, Rajasthan",
            "phone": digits,
            "source": source,
            "path": rel_file,
            "image": hero_img.replace("../../", "./"),
            "accent": theme["primary"],
            "layout": layout,
            "theme_name": theme["name"],
        })
        csv_rows.append([cid, bname, f"+91 {digits}", cat, area, source, LIVE_BASE + rel_file])

    with open(CLIENTS_JSON, "w", encoding="utf-8") as f:
        json.dump(clients_index, f, ensure_ascii=False)

    with open(CSV_OUT, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(csv_rows)

    print(f"Built {len(clients_index)} websites, updated clients.json, category_defaults.json & clients_5000_list.csv!")


if __name__ == "__main__":
    main()
