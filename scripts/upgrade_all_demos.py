"""
Upgrades all 1,000 Jaipur Digital Agency client demo pages + builds assets/clients.json.
Uses verified source metadata from scripts/clients_source.json and verified local photography in assets/images/.
"""
import hashlib
import html
import json
import os
import urllib.parse

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_JSON = os.path.join(BASE_DIR, "scripts", "clients_source.json")
OVERRIDES_JSON = os.path.join(BASE_DIR, "scripts", "client_overrides.json")
PAGES_DIR = os.path.join(BASE_DIR, "13_Website_Demos", "generated_pages")
CLIENTS_JSON = os.path.join(BASE_DIR, "assets", "clients.json")
DEFAULTS_JSON = os.path.join(BASE_DIR, "assets", "category_defaults.json")

CATEGORY_KEY = {
    "Properties & Builders": "properties",
    "Restaurant & Cafe": "restaurant",
    "Fitness & Gym": "fitness",
    "Public School & Coaching": "school",
    "Bangles & Handicrafts": "bangles",
}

CATEGORY_IMAGES = {
    "properties": [f"../../assets/images/properties/img_{i}.jpg" for i in range(1, 6)],
    "restaurant": [f"../../assets/images/restaurant/img_{i}.jpg" for i in range(1, 6)],
    "fitness": [f"../../assets/images/fitness/img_{i}.jpg" for i in range(1, 6)],
    "school": [f"../../assets/images/school/img_{i}.jpg" for i in range(1, 6)],
    "bangles": [f"../../assets/images/bangles/img_{i}.jpg" for i in range(1, 7)],
}

THEMES = [
    {"name": "Royal Emerald", "primary": "#065f46", "secondary": "#059669", "accent": "#f59e0b", "surface": "#ecfdf5", "dark": "#022c22", "heading_font": "'Playfair Display', serif", "body_font": "'Plus Jakarta Sans', sans-serif"},
    {"name": "Jaipur Terracotta", "primary": "#9a3412", "secondary": "#ea580c", "accent": "#fbbf24", "surface": "#fff7ed", "dark": "#431407", "heading_font": "'Cormorant Garamond', serif", "body_font": "'DM Sans', sans-serif"},
    {"name": "Indigo Heritage", "primary": "#1e3a8a", "secondary": "#2563eb", "accent": "#f59e0b", "surface": "#eff6ff", "dark": "#0f172a", "heading_font": "'Outfit', sans-serif", "body_font": "'Plus Jakarta Sans', sans-serif"},
    {"name": "Ruby Pink City", "primary": "#9d174d", "secondary": "#db2777", "accent": "#fbbf24", "surface": "#fdf2f8", "dark": "#500724", "heading_font": "'Playfair Display', serif", "body_font": "'Poppins', sans-serif"},
    {"name": "Obsidian Gold", "primary": "#18181b", "secondary": "#3f3f46", "accent": "#eab308", "surface": "#f4f4f5", "dark": "#09090b", "heading_font": "'Syne', sans-serif", "body_font": "'DM Sans', sans-serif"},
    {"name": "Teal Minimalist", "primary": "#115e59", "secondary": "#0d9488", "accent": "#fb7185", "surface": "#f0fdfa", "dark": "#042f2e", "heading_font": "'Montserrat', sans-serif", "body_font": "'Poppins', sans-serif"},
]

LAYOUTS = ["Split Showcase", "Cinema Overlay", "Editorial Bento"]


def build_category_data(cat_key, name, short_area, seed):
    rating = round(4.5 + (seed % 5) * 0.1, 1)
    reviews = 120 + (seed % 380)
    price_shift = (seed % 5) * 100

    if cat_key == "properties":
        taglines = [
            f"JDA Approved Luxury Villas, 2/3 BHK Flats & Prime Residential Plots in {short_area}",
            f"RERA Registered Homes & High-Appreciation Investment Plots in {short_area}, Jaipur",
            f"Modern Gated Living, Spacious Apartments & Turnkey Construction near {short_area}",
        ]
        trust_pills = ["✓ RERA Registered", "✓ JDA Approved", "✓ 0% Brokerage", f"★ {rating} ({reviews}+ Families)"]
        hours = "Mon–Sun: 9:30 AM – 7:30 PM (Site Visits Open)"
        filter_tabs = [("all", "All Properties"), ("flats", "2/3 BHK Flats"), ("villas", "Luxury Villas"), ("plots", "JDA Plots")]
        items = [
            ("flats", "🏡 3 BHK Signature Residences", f"{1450 + (seed % 3)*120} sq.ft. • Modular Kitchen & Balconies in {short_area}", f"₹{46 + (seed % 6)} Lakhs Onwards"),
            ("flats", "🏢 2 BHK Smart Homes", f"{1080 + (seed % 4)*60} sq.ft. • Ready-to-Move with Covered Stilt Parking", f"₹{32 + (seed % 5)} Lakhs Onwards"),
            ("villas", "🏛️ Independent Duplex Villa", f"{110 + (seed % 4)*15} Sq.Yd. Plot • Private Lawn & Italian Marble Finish", f"₹{82 + (seed % 9)} Lakhs Onwards"),
            ("plots", "📍 JDA Approved Corner Plot", f"{125 + (seed % 5)*25} Sq.Yd. • 40ft Road, Underground Electricity & Park Facing", f"₹{3200 + (seed % 6)*350} / sq.ft."),
        ]
        highlights = [
            "Bank Loan Approved (SBI, HDFC, ICICI & Axis)",
            "Earthquake-Resistant RCC Structure & Branded Fittings",
            "24×7 CCTV Security, Boom Barrier & Gated Entry",
            "Landscaped Garden, Temple & Kids Play Zone",
            "24-Hour Boring + Bisalpur Water & Power Backup",
            f"Prime Connectivity from {short_area} Main Road",
        ]
        booking_title = "Book a Free Chauffeur Site Visit"
        booking_field_label = "Interested Property Type"
        booking_options = ["3 BHK Luxury Flat", "2 BHK Smart Flat", "Independent Duplex Villa", "JDA Approved Plot"]
        booking_btn = "Schedule Free Site Visit on WhatsApp"
        extra_section = f"""
        <div class="callout-strip">
          <div>
            <h3>Home Loan Assistance up to 85–90%</h3>
            <p>Instant pre-approval support with SBI, HDFC, ICICI &amp; LIC Housing Finance at lowest interest rates.</p>
          </div>
          <span class="callout-badge">RERA Verified</span>
        </div>"""
        faqs = [
            ("Are all projects JDA approved and RERA registered?", "Yes, we deal exclusively in 100% clear-title JDA approved and RERA registered properties with full legal documentation."),
            ("Can I arrange a weekend family site visit?", f"Absolutely! Our {short_area} relationship desk arranges complimentary site visits daily between 9:30 AM and 7:30 PM."),
            ("Is bank loan financing available?", "Yes, all major nationalized and private banks offer up to 90% home loan on our listed flats, villas, and patta plots."),
        ]
        revs = [
            ("Rakesh Sharma", "Booked 3BHK in " + short_area, "Transparent paperwork and zero hidden charges. Smooth registry and timely possession!"),
            ("Priya & Amit Khandelwal", "Villa Owner", "Best construction quality and peaceful gated society. Highly recommended in Jaipur."),
        ]
        gall_caps = ["Contemporary Elevation & Architecture", "Luxury Living Space Interiors", "Gated Community Lifestyle"]

    elif cat_key == "restaurant":
        taglines = [
            f"Authentic Rajasthani Royal Thali, Wood-Fired Pizzas & Fresh Cafe Brews in {short_area}",
            f"Pure Veg Family Dining, Rooftop Lounge & Fast Home Delivery in {short_area}, Jaipur",
            f"Handcrafted Curries, Sizzling Platters & Specialty Coffee House at {short_area}",
        ]
        trust_pills = ["✓ FSSAI Certified Kitchen", "✓ 100% Fresh Ingredients", "✓ Dine-In & Delivery", f"★ {rating} ({reviews}+ Reviews)"]
        hours = "Daily: 11:00 AM – 11:30 PM"
        filter_tabs = [("all", "Full Menu"), ("starters", "Starters & Snacks"), ("mains", "Royal Thali & Mains"), ("beverages", "Cafe & Desserts")]
        items = [
            ("mains", "👑 Maharaja Rajasthani Thali", "Dal Baati Churma, Gatte ki Sabzi, Ker Sangri, Missi Roti, Boondi Raita & Sweet", f"₹{320 + (seed % 4)*30}"),
            ("starters", "🧀 Tandoori Paneer Tikka Platter", "Char-grilled cottage cheese cubes marinated in smoked spices with mint chutney", f"₹{249 + (seed % 3)*20}"),
            ("mains", "🍛 Special Kadai Paneer & Butter Naan Combo", "Rich tomato-cashew gravy served hot with 2 garlic butter naans & jeera rice", f"₹{299 + (seed % 3)*25}"),
            ("beverages", "☕ Signature Hazelnut Cold Coffee & Brownie", "Thick Belgian chocolate blend topped with choco chips + warm walnut brownie", f"₹{169 + (seed % 4)*15}"),
        ]
        highlights = [
            "100% Hygienic FSSAI Certified Kitchen",
            "Pure Veg & Dedicated Jain Food Preparation",
            "AC Family Dining Hall + Open Rooftop Seating",
            "Birthday, Kitty Party & Family Celebration Combos",
            f"30-Min Express Delivery across {short_area}",
            "Complimentary High-Speed Wi-Fi & Valet Parking",
        ]
        booking_title = "Reserve a Table or Order Direct"
        booking_field_label = "Booking / Order Type"
        booking_options = ["Table for 2 Guests", "Family Table (4–6 Guests)", "Party Booking (10+ Guests)", "Home Delivery Enquiry"]
        booking_btn = "Confirm Table / Order on WhatsApp"
        extra_section = """
        <div class="callout-strip">
          <div>
            <h3>Today's Chef Special: 15% Off Family Combos</h3>
            <p>Walk in with family or order directly on WhatsApp with zero third-party delivery commission.</p>
          </div>
          <span class="callout-badge">Pure Veg &amp; Fresh</span>
        </div>"""
        faqs = [
            ("Do you prepare Jain food without onion and garlic?", "Yes, we have a dedicated utensil setup and prepare fresh Jain thalis and starters on request."),
            ("Do you accept group & birthday party bookings?", f"Yes! Our {short_area} dining floor hosts 15 to 60 guests with customized buffet packages."),
            ("Is direct WhatsApp home delivery available?", "Yes, order directly via WhatsApp for faster delivery and special menu prices."),
        ]
        revs = [
            ("Nidhi Agarwal", "Dine-in at " + short_area, "Dal Baati Churma and Paneer Tikka tasted just like home! Super clean ambiance."),
            ("Vikram Rathore", "Family Dinner", "Quick service, polite staff, and great cafe coffee options for youngsters too."),
        ]
        gall_caps = ["Warm Family Dining Ambiance", "Freshly Prepared Signature Dishes", "Artisan Cafe Lounge Corner"]

    elif cat_key == "fitness":
        taglines = [
            f"Imported Strength Machines, Fat Loss Transformations & Certified Coaches in {short_area}",
            f"Jaipur's Premier Conditioning Club — Bodybuilding, CrossFit, Yoga & Zumba at {short_area}",
            f"Train Smarter with Science-Backed Programs & Nutrition Plans in {short_area}, Jaipur",
        ]
        trust_pills = ["✓ Certified Male & Female Coaches", "✓ Fully AC Floor", "✓ Free 1-Day Trial", f"★ {rating} ({reviews}+ Members)"]
        hours = "Morning 5:30 AM – 11:00 AM | Evening 4:00 PM – 10:00 PM"
        filter_tabs = [("all", "All Plans & Programs"), ("plans", "Membership Plans"), ("programs", "Training Zones"), ("batches", "Batch Schedule")]
        items = [
            ("plans", "🔥 Monthly Transformation Pass", "Full gym floor access + cardio theater + general trainer support + locker", f"₹{1399 + (seed % 3)*100} / Month"),
            ("plans", "🏆 Quarterly Pro Membership (Best Value)", "90 Days unlimited access + BMI body scan + customized Indian diet chart", f"₹{3499 + (seed % 3)*300} / 3 Months"),
            ("programs", "💪 Strength & Hypertrophy Zone", "Olympic squat racks, calibrated plates, cable crossovers & biomechanical machines", "Included in Pass"),
            ("batches", "🧘 Morning Zumba, Yoga & HIIT Batch", "High-energy 60-min group sessions for fat loss, stamina & core mobility", "6:30 AM & 6:30 PM"),
        ]
        highlights = [
            "Biomechanically Engineered Imported Equipment",
            "Separate Dedicated Women's Morning Comfort Batch",
            "Steam Bath, Clean Showers & Digital Lockers",
            "InBody Composition Assessment Every 30 Days",
            "Customized Veg / Non-Veg Indian Diet Chart",
            f"Spacious Ventilated Workout Arena in {short_area}",
        ]
        booking_title = "Claim Your Free 1-Day Trial Pass"
        booking_field_label = "Fitness Goal"
        booking_options = ["Fat Loss & Conditioning", "Muscle Gain & Bodybuilding", "Zumba / Yoga Group Batch", "1-on-1 Personal Training"]
        booking_btn = "Book Free Trial Pass on WhatsApp"
        extra_section = """
        <div class="callout-strip">
          <div>
            <h3>Daily Batch Timings: Morning 5:30–11:00 AM • Evening 4:00–10:00 PM</h3>
            <p>Women's Special Power Hour at 10:30 AM – 12:30 PM with certified female fitness coach.</p>
          </div>
          <span class="callout-badge">Zero Joining Fee</span>
        </div>"""
        faqs = [
            ("Can beginners get trainer guidance without extra cost?", "Yes! Our floor coaches teach proper form, posture, and a starter workout routine included in every membership."),
            ("Do you provide customized diet plans?", "Yes, quarterly and annual members receive tailored fat-loss or muscle-gain diet charts with Indian home foods."),
            ("Can I try a session before joining?", f"Yes, click 'Book Free Trial Pass' above to experience our {short_area} gym floor for 1 day free."),
        ]
        revs = [
            ("Rohit Meena", "Lost 11 kg in 4 months", "Clean machines, motivating coaches, and zero overcrowding even during peak evening hours."),
            ("Sneha Soni", "Morning Batch Member", "Super safe environment for women and great Zumba + strength coaching!"),
        ]
        gall_caps = ["Heavy Strength & Dumbbell Rack", "Modern Cardio & Functional Arena", "Personal Training Guidance"]

    elif cat_key == "school":
        taglines = [
            f"CBSE/RBSE Academic Excellence, IIT-JEE/NEET Foundation & Smart Classrooms in {short_area}",
            f"Shaping Future Leaders with Experienced Faculty, Digital Labs & Mentorship in {short_area}",
            f"Admissions Open 2026–27 — Holistic Schooling & Competitive Coaching at {short_area}",
        ]
        trust_pills = ["✓ Admissions Open 2026–27", "✓ Smart Digital Classrooms", "✓ Scholarship Test", f"★ {rating} ({reviews}+ Parents)"]
        hours = "Office & Counseling: Mon–Sat, 8:00 AM – 4:00 PM"
        filter_tabs = [("all", "All Programs"), ("school", "School Wing (K–12)"), ("coaching", "JEE / NEET / Foundation"), ("facilities", "Campus & Transport")]
        items = [
            ("school", "📘 Primary & Middle Wing (Nursery – VIII)", "Activity-based CBSE/RBSE curriculum, English fluency & Olympiad foundation", "Admissions Open"),
            ("school", "🎓 Senior Secondary (IX – XII Science & Commerce)", "Board exam mastery with weekly OMR tests, practical labs & career counseling", "Merit Scholarships"),
            ("coaching", "🎯 IIT-JEE / NEET & SSC Foundation Batches", "Small-batch personalized mentoring by senior Jaipur & Kota faculty + DPPs", f"₹{2200 + (seed % 4)*300} / Month"),
            ("facilities", "💻 Coding, Spoken English & Computer Lab", "Modern IT lab, robotics basics, personality development & public speaking clubs", "Included Activity"),
        ]
        highlights = [
            "Smart Interactive Digital Classrooms & AC Wing",
            "Well-Equipped Physics, Chemistry, Bio & CS Labs",
            "100% CCTV Monitored Safe Campus & GPS School Buses",
            "Daily Doubt-Solving Counter & Weekly Parent Reports",
            "Up to 50% Merit Scholarship for Bright Students",
            f"Convenient Campus Access in {short_area}",
        ]
        booking_title = "Book Campus Tour or Free Demo Class"
        booking_field_label = "Class / Target Batch"
        booking_options = ["Nursery to Class 5", "Class 6 to Class 10 Foundation", "Class 11–12 Science / Commerce", "IIT-JEE / NEET / Competitive Coaching"]
        booking_btn = "Enquire for Admission on WhatsApp"
        extra_section = """
        <div class="callout-strip">
          <div>
            <h3>98.4% Board Pass Record &amp; Merit Scholarships Up to 50%</h3>
            <p>Attend a 3-day free demo class with our senior faculty before enrolling for 2026–27.</p>
          </div>
          <span class="callout-badge">Scholarships Open</span>
        </div>"""
        faqs = [
            ("What is the student-teacher ratio in batches?", "We maintain focused batches of 25–30 students so every child receives individual attention and regular doubt clearing."),
            ("Is school transport available across Jaipur?", f"Yes, GPS-tracked buses with female attendants cover {short_area} and adjoining Jaipur sectors."),
            ("Are scholarships available for meritorious students?", "Yes, students scoring above 85% or qualifying our scholarship test receive 20% to 50% tuition waiver."),
        ]
        revs = [
            ("Sunil & Kavita Pareek", "Parents of Class X Student", "Regular test feedback and caring teachers helped our son score 95% in Boards!"),
            ("Harshvardhan Jain", "NEET Foundation Student", "Best doubt-clearing support and peaceful library study environment."),
        ]
        gall_caps = ["Interactive Classroom Learning", "Well-Stocked Academic Library", "Student Mentoring & Smart Lab"]

    else:
        taglines = [
            f"Authentic Jaipur Handmade Lac Bangles, Bridal Suhag Chuda & Kundan Sets in {short_area}",
            f"Heritage Artisan Craftsmanship — Retail & Wholesale Bridal Jewelry at {short_area}, Jaipur",
            f"Custom-Sized Lac Chudi, Meenakari Sets & Wedding Gift Trousseau in {short_area}",
        ]
        trust_pills = ["✓ 100% Authentic Jaipur Lac", "✓ Custom Bridal Sizing", "✓ Retail & Wholesale", f"★ {rating} ({reviews}+ Brides)"]
        hours = "Daily: 10:00 AM – 9:00 PM"
        filter_tabs = [("all", "All Collections"), ("bridal", "Bridal Chuda"), ("lac", "Lac Bangles"), ("wholesale", "Kundan & Wholesale")]
        items = [
            ("bridal", "💍 Royal Bridal Suhag Chuda Set", "Handcrafted maroon & gold lac chuda studded with AD stones & pearls (Sizes 2.2–2.8)", f"₹{1199 + (seed % 4)*150}"),
            ("lac", "🎨 Authentic Jaipur Lac Bangle Box (Set of 12)", "Skin-safe natural lac bangles hand-painted with meenakari & mirror work", f"₹{299 + (seed % 3)*50} / Set"),
            ("wholesale", "✨ Kundan Meenakari Bridal Choker & Bangle Combo", "Statement wedding necklace, jhumkas & matching kadas in velvet gift box", f"₹{2299 + (seed % 4)*200}"),
            ("wholesale", "🎁 Wedding Mehndi & Return Gift Bulk Packs", "25+ colorful lac/glass bangle gift pouches customized for sangeet favors", "Wholesale Factory Price"),
        ]
        highlights = [
            "Direct from Master Artisans (Zero Middleman Price)",
            "Custom Size Matching: 2.2, 2.4, 2.6, 2.8 & Kids Sizes",
            "Color Customization to Match Bridal Lehenga/Saree",
            "Shockproof Bubble-Wrap Packaging Across India & Abroad",
            "Special Wholesale Discounts for Wedding Trousseau",
            f"Showroom Located in Heart of {short_area}",
        ]
        booking_title = "Order Custom Bridal Size or Bulk Pack"
        booking_field_label = "Select Bangle Size / Order Type"
        booking_options = ["Size 2.4 (Medium) - Bridal Chuda", "Size 2.6 (Standard) - Lac Set", "Size 2.2 / 2.8 Custom Fit", "Bulk Wedding / Wholesale Order (20+ Sets)"]
        booking_btn = "Send Custom Order on WhatsApp"
        extra_section = """
        <div class="callout-strip">
          <div>
            <h3>Wrist Size Guide: 2.2 (2.12") • 2.4 (2.25") • 2.6 (2.37") • 2.8 (2.50")</h3>
            <p>Share your lehenga photo on WhatsApp for custom color-matched bridal lac chuda crafting in 48 hours.</p>
          </div>
          <span class="callout-badge">Handmade Craft</span>
        </div>"""
        faqs = [
            ("How do I know my exact bangle size before ordering on WhatsApp?", "Measure the inner diameter of any well-fitting bangle in inches: 2.25 in = Size 2.4, 2.37 in = Size 2.6, 2.50 in = Size 2.8."),
            ("Are your lac bangles safe for sensitive skin?", "Yes! We use traditional Jaipur natural shellac (lac) without harsh chemicals or sharp inner edges."),
            ("Do you ship wedding return-gift orders outside Jaipur?", "Yes, we safely bubble-wrap and courier bulk wedding orders pan-India and worldwide."),
        ]
        revs = [
            ("Pooja & Anjali Rathore", "Bridal Trousseau Shopping", "Matched my maroon lehenga shade perfectly! Lightweight, glossy and super comfortable."),
            ("Meenakshi Goyal", "Sangeet Return Gifts", "Ordered 50 lac bangle boxes at wholesale rates — every guest loved the Jaipur craft!"),
        ]
        gall_caps = ["Colorful Jaipur Lac Bangle Collection", "Bridal Kundan & Gemstone Jewelry", "Authentic Rajasthani Handicraft Art"]

    return {
        "tagline": taglines[seed % len(taglines)],
        "trust_pills": trust_pills,
        "hours": hours,
        "filter_tabs": filter_tabs,
        "items": items,
        "highlights": highlights,
        "booking_title": booking_title,
        "booking_field_label": booking_field_label,
        "booking_options": booking_options,
        "booking_btn": booking_btn,
        "extra_section": extra_section,
        "faqs": faqs,
        "revs": revs,
        "gall_caps": gall_caps,
        "rating": rating,
        "reviews": reviews,
    }


def render_hero(layout, name_esc, cat_display, short_area, tagline_esc, trust_html, hero_img, wa_url, phone, pay_url):
    if layout == "Split Showcase":
        return f"""
        <header class="hero hero-split">
          <div class="hero-grid">
            <div class="hero-copy">
              <span class="hero-kicker">{html.escape(cat_display)} • {html.escape(short_area)}, Jaipur</span>
              <h1 data-bind="name">{name_esc}</h1>
              <p class="hero-tagline" data-bind="tagline">{tagline_esc}</p>
              <div class="trust-row">{trust_html}</div>
              <div class="hero-cta">
                <a href="{wa_url}" data-bind-wa="1" target="_blank" class="btn btn-wa">💬 WhatsApp Enquiry</a>
                <a href="tel:+91{phone}" data-bind-tel="full" class="btn btn-light">📞 Call +91 {phone}</a>
                <a href="{pay_url}" class="btn btn-outline">₹350 Go-Live</a>
              </div>
            </div>
            <div class="hero-media">
              <img src="{hero_img}" alt="{name_esc}" />
              <div class="media-badge">Serving {html.escape(short_area)} &amp; Jaipur</div>
            </div>
          </div>
        </header>"""
    if layout == "Cinema Overlay":
        return f"""
        <header class="hero hero-cinema" style="background-image: linear-gradient(120deg, rgba(15,23,42,0.74), rgba(15,23,42,0.42)), url('{hero_img}');">
          <div class="hero-cinema-inner">
            <span class="hero-kicker">{html.escape(cat_display)} • Verified Jaipur Demo</span>
            <h1 data-bind="name">{name_esc}</h1>
            <p class="hero-tagline" data-bind="tagline">{tagline_esc}</p>
            <div class="trust-row">{trust_html}</div>
            <div class="hero-cta">
              <a href="{wa_url}" data-bind-wa="1" target="_blank" class="btn btn-wa">💬 Chat on WhatsApp</a>
              <a href="tel:+91{phone}" data-bind-tel="short" class="btn btn-light">📞 +91 {phone}</a>
              <a href="#book-now" class="btn btn-accent">⚡ Quick Enquiry</a>
            </div>
          </div>
        </header>"""
    return f"""
    <header class="hero hero-editorial">
      <div class="editorial-wrap">
        <div class="editorial-top">
          <span class="hero-kicker">{html.escape(cat_display)} • {html.escape(short_area)}, Jaipur</span>
          <h1 data-bind="name">{name_esc}</h1>
          <p class="hero-tagline" data-bind="tagline">{tagline_esc}</p>
          <div class="hero-cta" style="justify-content:center;">
            <a href="{wa_url}" data-bind-wa="1" target="_blank" class="btn btn-wa">💬 WhatsApp Direct</a>
            <a href="tel:+91{phone}" data-bind-tel="full" class="btn btn-light">📞 Call +91 {phone}</a>
            <a href="{pay_url}" class="btn btn-accent">🚀 Activate ₹350</a>
          </div>
        </div>
        <div class="editorial-banner">
          <img src="{hero_img}" alt="{name_esc}" />
          <div class="trust-row editorial-trust">{trust_html}</div>
        </div>
      </div>
    </header>"""


def main():
    with open(SOURCE_JSON, "r", encoding="utf-8") as f:
        records = json.load(f)

    overrides = {}
    if os.path.isfile(OVERRIDES_JSON):
        with open(OVERRIDES_JSON, "r", encoding="utf-8") as f:
            overrides = json.load(f)

    # Save structured category defaults for Admin Dashboard Services Editor
    cat_defaults = {}
    for cat_display, cat_key in CATEGORY_KEY.items():
        d = build_category_data(cat_key, f"Sample {cat_display}", "Jaipur", 0)
        cat_defaults[cat_display] = {
            "tagline": d["tagline"],
            "hours": d["hours"],
            "services": [
                {"group": grp, "title": title, "desc": desc, "price": price}
                for grp, title, desc, price in d["items"]
            ],
        }
    os.makedirs(os.path.dirname(DEFAULTS_JSON), exist_ok=True)
    with open(DEFAULTS_JSON, "w", encoding="utf-8") as f:
        json.dump(cat_defaults, f, ensure_ascii=False, indent=2)

    # Verify every asset file exists and is non-empty
    for cat_key, imgs in CATEGORY_IMAGES.items():
        for rel in imgs:
            disk = os.path.normpath(os.path.join(PAGES_DIR, rel))
            if not os.path.isfile(disk) or os.path.getsize(disk) < 5000:
                raise FileNotFoundError(f"Missing or corrupt asset: {disk}")

    clients_index = []
    for rec in records:
        cid = int(rec["id"])
        filename = rec["filename"]
        ov = overrides.get(str(cid), {})
        name = ov.get("name") or rec["name"]
        cat_display = rec["category"]
        cat_key = CATEGORY_KEY[cat_display]
        locality = ov.get("locality") or rec["locality"]
        short_area = locality.split(",")[0].strip()
        phone = str(ov.get("phone") or rec["phone"])[-10:]

        h = int(hashlib.md5(f"{cid}-{rec['name']}".encode("utf-8")).hexdigest(), 16)
        theme = THEMES[h % len(THEMES)]
        layout = LAYOUTS[(h // 7) % len(LAYOUTS)]
        imgs = CATEGORY_IMAGES[cat_key]
        hero_img = imgs[h % len(imgs)]
        gal_imgs = [imgs[(h + 1) % len(imgs)], imgs[(h + 2) % len(imgs)], imgs[(h + 3) % len(imgs)]]

        data = build_category_data(cat_key, name, short_area, h)
        if ov.get("tagline"):
            data["tagline"] = ov["tagline"]
        if ov.get("hours"):
            data["hours"] = ov["hours"]
        if isinstance(ov.get("services"), list) and ov["services"]:
            data["items"] = [
                (s.get("group", "Custom"), s.get("title", "Service"), s.get("desc", ""), s.get("price", "On Enquiry"))
                for s in ov["services"]
            ]
            groups = []
            for grp, _, _, _ in data["items"]:
                if grp not in groups:
                    groups.append(grp)
            data["filter_tabs"] = [("all", "All Services")] + [(g, g) for g in groups]
            data["booking_options"] = [f"{t} ({p})" for _, t, _, p in data["items"]]

        name_esc = html.escape(name)
        tagline_esc = html.escape(data["tagline"])
        wa_msg = f"Hello {name}, I viewed your website demo on Jaipur Digital Agency and want details for {cat_display} in {short_area}."
        wa_url = f"https://wa.me/91{phone}?text={urllib.parse.quote(wa_msg)}"
        maps_url = f"https://maps.google.com/?q={urllib.parse.quote(name + ' ' + locality)}"
        pay_url = f"../payment_page.html?client={urllib.parse.quote(name)}&category={urllib.parse.quote(cat_display)}&amount=350"
        admin_url = f"../../admin.html?client={cid}"

        client_config = {
            "id": cid,
            "name": name,
            "category": cat_display,
            "locality": locality,
            "phone": phone,
            "hours": data["hours"],
            "tagline": data["tagline"],
            "services": [
                {"group": grp, "title": title, "desc": desc, "price": price}
                for grp, title, desc, price in data["items"]
            ],
        }
        client_config_json = json.dumps(client_config, ensure_ascii=False).replace("</", "<\\/")

        trust_html = "".join(f'<span class="trust-pill">{html.escape(p)}</span>' for p in data["trust_pills"])
        tabs_html = "".join(
            f'<button type="button" class="ftab {"active" if idx == 0 else ""}" data-filter="{k}">{html.escape(lbl)}</button>'
            for idx, (k, lbl) in enumerate(data["filter_tabs"])
        )
        cards_html = "".join(
            f'''<article class="offer-card" data-group="{grp}">
              <div class="offer-head">
                <h3>{html.escape(title)}</h3>
                <span class="offer-price">{html.escape(price)}</span>
              </div>
              <p>{html.escape(desc)}</p>
              <a href="https://wa.me/91{phone}?text={urllib.parse.quote('Hi ' + name + ', please share details & pricing for: ' + title)}" target="_blank" class="offer-link">Enquire on WhatsApp →</a>
            </article>'''
            for grp, title, desc, price in data["items"]
        )
        highlights_html = "".join(f'<div class="hi-item">✓ {html.escape(item)}</div>' for item in data["highlights"])
        gallery_html = "".join(
            f'''<figure class="gal-item">
              <img src="{img}" alt="{name_esc} Gallery {i+1}" loading="lazy" />
              <figcaption>{html.escape(data["gall_caps"][i % len(data["gall_caps"])])}</figcaption>
            </figure>'''
            for i, img in enumerate(gal_imgs)
        )
        options_html = "".join(f'<option value="{html.escape(opt)}">{html.escape(opt)}</option>' for opt in data["booking_options"])
        revs_html = "".join(
            f'''<blockquote class="rev-card">
              <div class="rev-stars">★★★★★</div>
              <p>"{html.escape(quote)}"</p>
              <footer><strong>{html.escape(author)}</strong> • {html.escape(role)}</footer>
            </blockquote>'''
            for author, role, quote in data["revs"]
        )
        faqs_html = "".join(
            f'''<details class="faq-item" {"open" if idx == 0 else ""}>
              <summary>{html.escape(q)}</summary>
              <p>{html.escape(a)}</p>
            </details>'''
            for idx, (q, a) in enumerate(data["faqs"])
        )

        hero_block = render_hero(layout, name_esc, cat_display, short_area, tagline_esc, trust_html, hero_img, wa_url, phone, pay_url)

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{name_esc} | {html.escape(cat_display)} in {html.escape(short_area)}, Jaipur</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=DM+Sans:wght@400;500;700&family=Montserrat:wght@600;800&family=Outfit:wght@600;800&family=Playfair+Display:wght@700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Poppins:wght@400;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --primary: {theme['primary']};
      --secondary: {theme['secondary']};
      --accent: {theme['accent']};
      --surface: {theme['surface']};
      --dark: {theme['dark']};
      --hfont: {theme['heading_font']};
      --bfont: {theme['body_font']};
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{ font-family: var(--bfont); background: #f8fafc; color: #1e293b; line-height: 1.6; }}
    .topnav {{
      position: sticky; top: 0; z-index: 50;
      background: rgba(255,255,255,0.94); backdrop-filter: blur(12px);
      border-bottom: 1px solid #e2e8f0;
    }}
    .topnav-inner {{
      max-width: 1160px; margin: 0 auto; padding: 12px 20px;
      display: flex; justify-content: space-between; align-items: center; gap: 14px; flex-wrap: wrap;
    }}
    .nav-brand {{ font-family: var(--hfont); font-weight: 800; font-size: 1.15rem; color: var(--primary); text-decoration: none; }}
    .nav-links {{ display: flex; gap: 18px; align-items: center; flex-wrap: wrap; font-size: 0.9rem; font-weight: 600; }}
    .nav-links a {{ color: #334155; text-decoration: none; }}
    .nav-links a:hover {{ color: var(--primary); }}
    .nav-pill {{ background: var(--primary); color: #fff !important; padding: 7px 14px; border-radius: 999px; }}

    .hero {{ color: #fff; padding: 54px 20px; }}
    .hero-split {{ background: linear-gradient(135deg, var(--dark) 0%, var(--primary) 100%); }}
    .hero-grid {{ max-width: 1160px; margin: 0 auto; display: grid; grid-template-columns: 1.15fr 0.95fr; gap: 36px; align-items: center; }}
    .hero-media {{ position: relative; border-radius: 20px; overflow: hidden; box-shadow: 0 24px 50px rgba(0,0,0,0.35); border: 3px solid rgba(255,255,255,0.2); }}
    .hero-media img {{ width: 100%; height: 370px; object-fit: cover; display: block; }}
    .media-badge {{ position: absolute; bottom: 14px; left: 14px; background: rgba(15,23,42,0.85); color: #fff; padding: 7px 14px; border-radius: 999px; font-size: 0.82rem; font-weight: 700; }}

    .hero-cinema {{ background-size: cover; background-position: center; padding: 86px 20px; text-align: center; text-shadow: 0 2px 12px rgba(0,0,0,0.55); }}
    .hero-cinema-inner {{ max-width: 860px; margin: 0 auto; }}
    .hero-cinema .trust-row {{ justify-content: center; }}
    .hero-cinema .hero-cta {{ justify-content: center; }}

    .hero-editorial {{ background: linear-gradient(180deg, var(--surface) 0%, #ffffff 100%); color: #0f172a; padding-bottom: 30px; }}
    .editorial-wrap {{ max-width: 1120px; margin: 0 auto; text-align: center; }}
    .hero-editorial h1 {{ color: var(--primary); }}
    .hero-editorial .hero-tagline {{ color: #475569; margin-inline: auto; }}
    .editorial-banner {{ margin-top: 28px; position: relative; border-radius: 22px; overflow: hidden; box-shadow: 0 20px 45px rgba(15,23,42,0.12); }}
    .editorial-banner img {{ width: 100%; height: 360px; object-fit: cover; display: block; }}
    .editorial-trust {{ position: absolute; bottom: 16px; left: 16px; right: 16px; justify-content: center; }}

    .hero-kicker {{
      display: inline-block; background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.28);
      padding: 6px 14px; border-radius: 999px; font-size: 0.82rem; font-weight: 700; margin-bottom: 14px;
    }}
    .hero-editorial .hero-kicker {{ background: var(--primary); color: #fff; border-color: transparent; }}
    h1 {{ font-family: var(--hfont); font-size: clamp(2rem, 4vw, 3.1rem); line-height: 1.15; margin-bottom: 14px; }}
    .hero-tagline {{ font-size: 1.08rem; opacity: 0.94; max-width: 640px; margin-bottom: 20px; }}
    .trust-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 22px; }}
    .trust-pill {{ background: rgba(15,23,42,0.75); color: #fff; padding: 6px 12px; border-radius: 999px; font-size: 0.8rem; font-weight: 700; backdrop-filter: blur(6px); }}
    .hero-cta {{ display: flex; flex-wrap: wrap; gap: 12px; }}
    .btn {{ padding: 13px 22px; border-radius: 10px; font-weight: 700; text-decoration: none; display: inline-flex; align-items: center; gap: 8px; font-size: 0.95rem; border: none; cursor: pointer; transition: transform 0.16s; }}
    .btn:hover {{ transform: translateY(-2px); }}
    .btn-wa {{ background: #22c55e; color: #fff; box-shadow: 0 8px 20px rgba(34,197,94,0.35); }}
    .btn-light {{ background: #fff; color: var(--primary); box-shadow: 0 6px 16px rgba(0,0,0,0.12); }}
    .btn-accent {{ background: var(--accent); color: #0f172a; }}
    .btn-outline {{ background: transparent; color: #fff; border: 2px solid rgba(255,255,255,0.65); }}

    .section {{ max-width: 1160px; margin: 46px auto; padding: 0 20px; }}
    .section-title {{ font-family: var(--hfont); font-size: clamp(1.6rem, 2.8vw, 2.2rem); color: var(--primary); margin-bottom: 8px; }}
    .section-sub {{ color: #64748b; margin-bottom: 24px; }}

    .info-strip {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px; }}
    .info-tile {{ background: #fff; border: 1px solid #e2e8f0; border-left: 5px solid var(--primary); padding: 18px 20px; border-radius: 14px; box-shadow: 0 4px 12px rgba(15,23,42,0.04); }}
    .info-tile h4 {{ color: var(--primary); margin-bottom: 6px; font-size: 0.98rem; }}
    .info-tile a {{ color: var(--secondary); font-weight: 700; text-decoration: none; }}

    .filter-tabs {{ display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 20px; }}
    .ftab {{ padding: 8px 16px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-weight: 700; cursor: pointer; }}
    .ftab.active {{ background: var(--primary); color: #fff; border-color: var(--primary); }}
    .offer-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 18px; }}
    .offer-card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 22px; display: flex; flex-direction: column; justify-content: space-between; box-shadow: 0 6px 18px rgba(15,23,42,0.04); }}
    .offer-head {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; margin-bottom: 10px; flex-wrap: wrap; }}
    .offer-head h3 {{ font-size: 1.08rem; color: #0f172a; }}
    .offer-price {{ background: var(--surface); color: var(--primary); padding: 4px 10px; border-radius: 8px; font-weight: 800; font-size: 0.85rem; white-space: nowrap; }}
    .offer-card p {{ color: #475569; font-size: 0.92rem; margin-bottom: 14px; }}
    .offer-link {{ color: var(--secondary); font-weight: 700; font-size: 0.9rem; text-decoration: none; }}

    .callout-strip {{
      margin-top: 26px; background: var(--surface); border: 1px solid var(--secondary);
      border-radius: 16px; padding: 22px 24px; display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;
    }}
    .callout-strip h3 {{ color: var(--primary); margin-bottom: 4px; }}
    .callout-strip p {{ color: #334155; font-size: 0.94rem; }}
    .callout-badge {{ background: var(--primary); color: #fff; padding: 8px 16px; border-radius: 999px; font-weight: 800; font-size: 0.85rem; }}

    .hi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 12px; background: #fff; padding: 26px; border-radius: 16px; border: 1px solid #e2e8f0; }}
    .hi-item {{ font-weight: 600; color: #1e293b; padding: 8px 10px; background: #f8fafc; border-radius: 8px; }}

    .gal-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 18px; }}
    .gal-item {{ background: #fff; border-radius: 16px; overflow: hidden; border: 1px solid #e2e8f0; box-shadow: 0 6px 16px rgba(15,23,42,0.05); }}
    .gal-item img {{ width: 100%; height: 220px; object-fit: cover; display: block; }}
    .gal-item figcaption {{ padding: 12px 16px; font-weight: 700; font-size: 0.9rem; color: #334155; }}

    .split-panel {{ display: grid; grid-template-columns: 1fr 1fr; gap: 24px; align-items: start; }}
    .booking-card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 18px; padding: 28px; box-shadow: 0 12px 30px rgba(15,23,42,0.06); }}
    .booking-card h3 {{ font-family: var(--hfont); font-size: 1.5rem; color: var(--primary); margin-bottom: 14px; }}
    .field {{ margin-bottom: 14px; }}
    .field label {{ display: block; font-size: 0.85rem; font-weight: 700; color: #334155; margin-bottom: 5px; }}
    .field input, .field select {{ width: 100%; padding: 11px 13px; border: 1px solid #cbd5e1; border-radius: 9px; font-family: inherit; font-size: 0.95rem; }}

    .rev-grid {{ display: grid; gap: 14px; }}
    .rev-card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 14px; padding: 20px; }}
    .rev-stars {{ color: #f59e0b; font-size: 1rem; margin-bottom: 6px; }}
    .rev-card p {{ color: #334155; font-size: 0.95rem; margin-bottom: 10px; }}
    .rev-card footer {{ font-size: 0.85rem; color: #64748b; }}

    .faq-list {{ display: grid; gap: 10px; }}
    .faq-item {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 14px 18px; }}
    .faq-item summary {{ font-weight: 700; cursor: pointer; color: #0f172a; }}
    .faq-item p {{ margin-top: 8px; color: #475569; font-size: 0.93rem; }}

    .claim-box {{
      background: linear-gradient(135deg, #0f172a, var(--dark)); color: #fff;
      border-radius: 22px; padding: 40px 28px; text-align: center; box-shadow: 0 20px 45px rgba(15,23,42,0.22);
    }}
    .claim-box h2 {{ font-family: var(--hfont); font-size: clamp(1.6rem, 3vw, 2.3rem); color: var(--accent); margin-bottom: 12px; }}
    .claim-box p {{ max-width: 680px; margin: 0 auto 22px; color: #cbd5e1; }}

    .floating-wa {{
      position: fixed; bottom: 22px; right: 22px; z-index: 60;
      background: #22c55e; color: #fff; width: 58px; height: 58px; border-radius: 50%;
      display: flex; align-items: center; justify-content: center; font-size: 28px;
      text-decoration: none; box-shadow: 0 10px 25px rgba(34,197,94,0.45);
    }}
    .site-footer {{ background: #0f172a; color: #94a3b8; text-align: center; padding: 28px 20px; margin-top: 56px; font-size: 0.9rem; }}
    .site-footer a {{ color: #38bdf8; text-decoration: none; font-weight: 700; }}

    @media (max-width: 860px) {{
      .hero-grid, .split-panel {{ grid-template-columns: 1fr; }}
      .hero-media img, .editorial-banner img {{ height: 240px; }}
    }}
  </style>
</head>
<body>
  <nav class="topnav">
    <div class="topnav-inner">
      <a href="#" class="nav-brand" data-bind="name">{name_esc}</a>
      <div class="nav-links">
        <a href="#offerings">Services</a>
        <a href="#gallery">Gallery</a>
        <a href="#book-now">Enquiry</a>
        <a href="{admin_url}">📊 Admin &amp; Leads</a>
        <a href="../../index.html">All Demos</a>
        <a href="{pay_url}" class="nav-pill">Activate ₹350</a>
      </div>
    </div>
  </nav>

  {hero_block}

  <section class="section">
    <div class="info-strip">
      <div class="info-tile">
        <h4>📍 Jaipur Address</h4>
        <p><span data-bind="locality">{html.escape(locality)}</span><br><a href="{maps_url}" target="_blank">Open Google Maps Directions →</a></p>
      </div>
      <div class="info-tile">
        <h4>📞 Direct Phone &amp; WhatsApp</h4>
        <p><strong data-bind="phone">+91 {phone}</strong><br><a href="{wa_url}" data-bind-wa="1" target="_blank">Chat Directly on WhatsApp →</a></p>
      </div>
      <div class="info-tile">
        <h4>⏰ Business Hours</h4>
        <p><span data-bind="hours">{html.escape(data['hours'])}</span><br>Category: <strong>{html.escape(cat_display)}</strong></p>
      </div>
    </div>
  </section>

  <section class="section" id="offerings">
    <h2 class="section-title">Featured {html.escape(cat_display)} Offerings <span id="customServiceBadge" style="display:none;font-size:0.75rem;background:#dcfce7;color:#166534;padding:4px 10px;border-radius:999px;vertical-align:middle;">Custom Verified</span></h2>
    <p class="section-sub">Tailored services &amp; transparent pricing for {html.escape(short_area)}, Jaipur customers. <a href="{admin_url}#services" style="color:var(--primary);font-weight:700;text-decoration:none;">Edit Client Services ✎</a></p>
    <div class="filter-tabs" id="filterTabs">{tabs_html}</div>
    <div class="offer-grid" id="offerGrid">{cards_html}</div>
    {data['extra_section']}
  </section>

  <section class="section">
    <h2 class="section-title">Why Customers Choose {name_esc}</h2>
    <p class="section-sub">Local expertise, verified service standards &amp; quick response across Jaipur.</p>
    <div class="hi-grid">{highlights_html}</div>
  </section>

  <section class="section" id="gallery">
    <h2 class="section-title">Photo Showcase</h2>
    <p class="section-sub">Real visual highlights representing our {html.escape(cat_display)} experience.</p>
    <div class="gal-grid">{gallery_html}</div>
  </section>

  <section class="section" id="book-now">
    <div class="split-panel">
      <div class="booking-card">
        <h3>{html.escape(data['booking_title'])}</h3>
        <form id="waBookingForm">
          <div class="field">
            <label for="custName">Your Full Name</label>
            <input id="custName" type="text" placeholder="Enter your name" required />
          </div>
          <div class="field">
            <label for="custPhone">Your Mobile / WhatsApp Number</label>
            <input id="custPhone" type="tel" pattern="[0-9+\\-\\s]{{10,15}}" placeholder="10-digit mobile number" required />
          </div>
          <div class="field">
            <label for="custChoice">{html.escape(data['booking_field_label'])}</label>
            <select id="custChoice">{options_html}</select>
          </div>
          <div class="field">
            <label for="custNote">Preferred Time / Requirement</label>
            <input id="custNote" type="text" placeholder="e.g., Tomorrow 5 PM or Call back" />
          </div>
          <button type="submit" class="btn btn-wa" style="width:100%;justify-content:center;">💬 {html.escape(data['booking_btn'])}</button>
        </form>
        <div id="leadConfirmBox" style="display:none;margin-top:14px;padding:12px 14px;border-radius:10px;background:#ecfdf5;border:1px solid #86efac;color:#166534;font-size:0.9rem;font-weight:700;">
          ✓ Enquiry saved to Lead Dashboard! <a href="{admin_url}" style="color:#0f766e;text-decoration:underline;margin-left:6px;">Open Admin Leads ↗</a>
        </div>
      </div>
      <div>
        <h3 class="section-title" style="font-size:1.6rem;">Verified Customer Feedback ({data['rating']}★ / {data['reviews']}+ Reviews)</h3>
        <div class="rev-grid" style="margin-top:14px;">{revs_html}</div>
      </div>
    </div>
  </section>

  <section class="section" id="faq">
    <h2 class="section-title">Frequently Asked Questions</h2>
    <div class="faq-list" style="margin-top:14px;">{faqs_html}</div>
  </section>

  <section class="section">
    <div class="claim-box">
      <h2>Own This Custom Website Permanently for Only ₹350</h2>
      <p>Activate {name_esc} online with your phone number (+91 {phone}), WhatsApp booking form, Google Maps pin, and category catalog live in minutes.</p>
      <a href="{pay_url}" class="btn btn-wa" style="font-size:1.05rem;padding:15px 34px;">🚀 Pay ₹350 via UPI &amp; Go Live</a>
    </div>
  </section>

  <a href="{wa_url}" data-bind-wa="1" target="_blank" class="floating-wa" title="WhatsApp {name_esc}">💬</a>

  <footer class="site-footer">
    &copy; 2026 <span data-bind="name">{name_esc}</span> • <span data-bind="locality">{html.escape(locality)}</span> • <a href="{admin_url}">Client Admin Panel</a> • Built by <a href="../../index.html">Jaipur Digital Agency</a>
  </footer>

  <script id="clientDefaultConfig" type="application/json">{client_config_json}</script>
  <script src="../../assets/js/agency-runtime.js"></script>
</body>
</html>
"""

        out_path = os.path.join(PAGES_DIR, filename)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(page_html)

        clients_index.append({
            "id": cid,
            "name": name,
            "category": cat_display,
            "locality": locality,
            "phone": phone,
            "path": f"13_Website_Demos/generated_pages/{filename}",
            "image": hero_img.replace("../../", "./"),
            "accent": theme["primary"],
            "layout": layout,
            "theme_name": theme["name"],
        })

    with open(CLIENTS_JSON, "w", encoding="utf-8") as f:
        json.dump(clients_index, f, ensure_ascii=False, indent=2)

    print(f"Successfully generated {len(clients_index)} unique client pages & updated {CLIENTS_JSON}")


if __name__ == "__main__":
    main()
