"""Shared data for the six SDR sales projects (ClickPost-style logistics SaaS practice projects)."""

# Category RTO bands (average RTO rate ranges), source: Base.com, "Average RTO Rate in India by
# Category: What D2C Brands Are Actually Seeing in 2026"
CATEGORY_BANDS = [
    ("Ethnic wear", 0.30, 0.45),
    ("Fashion & apparel", 0.25, 0.40),
    ("Footwear", 0.20, 0.35),
    ("Activewear", 0.15, 0.28),
    ("Home furnishings", 0.10, 0.25),
    ("Electronics", 0.08, 0.18),
    ("Pet care", 0.08, 0.18),
    ("Health foods & supplements", 0.06, 0.14),
    ("Beauty & personal care", 0.05, 0.15),
    ("Jewellery & accessories", 0.04, 0.12),
]

SCALE_POINTS = [("Large", 30), ("Mid", 22), ("Emerging", 12)]

PERSONAS = {
    "Ethnic wear": ("Head of Supply Chain / Logistics", "Founder or COO"),
    "Fashion & apparel": ("Head of Supply Chain / Logistics", "Head of Customer Experience"),
    "Footwear": ("Head of Operations", "Head of Customer Experience"),
    "Activewear": ("Head of Operations", "Founder"),
    "Home furnishings": ("Head of Supply Chain / Logistics", "Head of Customer Experience"),
    "Electronics": ("Head of Customer Experience", "Head of Supply Chain / Logistics"),
    "Pet care": ("Head of Operations", "Head of Growth / Retention"),
    "Health foods & supplements": ("Head of Operations", "Head of Growth / Retention"),
    "Beauty & personal care": ("Head of Operations", "Head of Growth / Retention"),
    "Jewellery & accessories": ("Head of Operations", "Founder"),
}

ANGLES = {
    "Ethnic wear": "Highest COD RTO band (30-45%): NDR follow-up and COD-to-prepaid nudges before dispatch",
    "Fashion & apparel": "COD RTO 25-40%: automated NDR calls, exchanges in place of refunds",
    "Footwear": "Size returns: exchange-first returns portal plus NDR automation",
    "Activewear": "Repeat buyers: branded tracking page with cross-sell, fewer WISMO tickets",
    "Home furnishings": "Large parcels: multi-carrier allocation and delivery-slot updates",
    "Electronics": "Delivery date on product page and proactive delay alerts to cut support calls",
    "Pet care": "Subscription orders: on-time tracking alerts and reorder prompts",
    "Health foods & supplements": "Repeat orders: tracking notifications with reorder links",
    "Beauty & personal care": "Low RTO, so lead with branded tracking and repeat-purchase revenue",
    "Jewellery & accessories": "High-value parcels: secure carrier choice and live exception alerts",
}

# Brand, category, HQ city (estimate), own site, marketplaces, quick commerce, offline stores, scale tier
# Channel and scale fields are estimates from public news; verify before outreach.
# Excludes brands named as ClickPost customers in its job description (Nykaa, Meesho, GIVA, Bluestone, Kapiva).
PROSPECTS = [
    ("Libas", "Ethnic wear", "Delhi NCR", 1, 1, 0, 1, "Large"),
    ("Jaypore", "Ethnic wear", "Gurugram", 1, 1, 0, 1, "Mid"),
    ("Bewakoof", "Fashion & apparel", "Mumbai", 1, 1, 0, 1, "Large"),
    ("The Souled Store", "Fashion & apparel", "Mumbai", 1, 1, 0, 1, "Large"),
    ("Snitch", "Fashion & apparel", "Bengaluru", 1, 1, 1, 1, "Large"),
    ("Rare Rabbit", "Fashion & apparel", "Bengaluru", 1, 1, 0, 1, "Large"),
    ("Bonkers Corner", "Fashion & apparel", "Mumbai", 1, 1, 0, 1, "Mid"),
    ("Powerlook", "Fashion & apparel", "Mumbai", 1, 1, 0, 0, "Mid"),
    ("Neeman's", "Footwear", "Hyderabad", 1, 1, 0, 1, "Mid"),
    ("Bacca Bucci", "Footwear", "Delhi NCR", 1, 1, 0, 0, "Mid"),
    ("BlissClub", "Activewear", "Bengaluru", 1, 1, 0, 0, "Emerging"),
    ("Wakefit", "Home furnishings", "Bengaluru", 1, 1, 0, 1, "Large"),
    ("The Sleep Company", "Home furnishings", "Mumbai", 1, 1, 0, 1, "Large"),
    ("Duroflex", "Home furnishings", "Bengaluru", 1, 1, 0, 1, "Large"),
    ("boAt", "Electronics", "Delhi NCR", 1, 1, 1, 1, "Large"),
    ("Noise", "Electronics", "Gurugram", 1, 1, 1, 1, "Large"),
    ("Atomberg", "Electronics", "Mumbai", 1, 1, 0, 1, "Large"),
    ("Heads Up For Tails", "Pet care", "Delhi NCR", 1, 1, 1, 1, "Mid"),
    ("Supertails", "Pet care", "Bengaluru", 1, 0, 1, 0, "Emerging"),
    ("OZiva", "Health foods & supplements", "Mumbai", 1, 1, 1, 0, "Mid"),
    ("Wellbeing Nutrition", "Health foods & supplements", "Mumbai", 1, 1, 1, 0, "Mid"),
    ("The Whole Truth", "Health foods & supplements", "Mumbai", 1, 1, 1, 0, "Mid"),
    ("Mamaearth", "Beauty & personal care", "Gurugram", 1, 1, 1, 1, "Large"),
    ("SUGAR Cosmetics", "Beauty & personal care", "Mumbai", 1, 1, 1, 1, "Large"),
    ("Plum", "Beauty & personal care", "Mumbai", 1, 1, 1, 1, "Mid"),
    ("Minimalist", "Beauty & personal care", "Jaipur", 1, 1, 1, 0, "Large"),
    ("mCaffeine", "Beauty & personal care", "Mumbai", 1, 1, 1, 0, "Mid"),
    ("Bombay Shaving Company", "Beauty & personal care", "Delhi NCR", 1, 1, 1, 0, "Mid"),
    ("Salty", "Jewellery & accessories", "Mumbai", 1, 1, 0, 0, "Emerging"),
    ("Melorra", "Jewellery & accessories", "Bengaluru", 1, 0, 0, 1, "Mid"),
]


def band_mid(cat):
    for c, lo, hi in CATEGORY_BANDS:
        if c == cat:
            return (lo + hi) / 2
    raise KeyError(cat)


def icp_score(p):
    name, cat, city, site, mkt, qc, off, scale = p
    cat_pts = band_mid(cat) / 0.375 * 40
    scale_pts = dict(SCALE_POINTS)[scale]
    ch_pts = (site + mkt + qc + off) * 7.5
    s = round(cat_pts + scale_pts + ch_pts, 1)
    tier = "A" if s >= 75 else ("B" if s >= 60 else "C")
    return cat_pts, scale_pts, ch_pts, s, tier


# ---------- RTO savings calculator inputs ----------
CALC_INPUTS = [
    # key, label, value, format, source/assumption
    ("orders", "Monthly shipped orders", 30000, "#,##0", "Assumption: a mid-size D2C brand"),
    ("aov", "Average order value (Rs)", 1200, "#,##0", "Assumption; matches the order value in ClickPost's loaded RTO cost example (Upgrowth, RTO cost ecommerce India)"),
    ("cod_share", "COD share of orders", 0.55, "0.0%", "Assumption; COD is 50-60% of orders in tier 2 and 3 cities (Base.com COD return rates 2026 report)"),
    ("cod_rto", "COD RTO rate", 0.30, "0.0%", "Assumption; COD RTO of 25-30% (Razorpay blog) and 37.51% on ClickPost's FY2026 D2C network (ClickPost RTO statistics)"),
    ("pre_rto", "Prepaid RTO rate", 0.04, "0.0%", "Assumption; prepaid RTO of 2-3% (Razorpay) to 5.28% (ClickPost FY2026 D2C network)"),
    ("rto_cost", "Logistics cost per RTO (Rs)", 210, "#,##0", "Midpoint of Rs 180-240 forward + reverse + handling (Amazon Shipping India blog)"),
    ("cod_fee", "COD fee per COD order (Rs)", 30, "#,##0", "Rs 25-30 per COD shipment (Upstox; Amazon Shipping India)"),
    ("cut_cod_rto", "Scenario: cut in COD RTO (percentage points)", 0.05, "0.0%", "Scenario lever: NDR follow-up and address checks"),
    ("shift_prepaid", "Scenario: COD orders moved to prepaid (percentage points)", 0.05, "0.0%", "Scenario lever: COD-to-prepaid nudges"),
]


def calc(v):
    o = v["orders"]
    cod = o * v["cod_share"]
    pre = o - cod
    rto_b = cod * v["cod_rto"] + pre * v["pre_rto"]
    cod2 = o * (v["cod_share"] - v["shift_prepaid"])
    pre2 = o - cod2
    rto_s = cod2 * (v["cod_rto"] - v["cut_cod_rto"]) + pre2 * v["pre_rto"]
    cost_b = rto_b * v["rto_cost"] + cod * v["cod_fee"]
    cost_s = rto_s * v["rto_cost"] + cod2 * v["cod_fee"]
    return dict(cod=cod, pre=pre, rto_b=rto_b, rate_b=rto_b / o, cod2=cod2, pre2=pre2, rto_s=rto_s,
                rate_s=rto_s / o, cost_b=cost_b, cost_s=cost_s, save_m=cost_b - cost_s,
                save_y=(cost_b - cost_s) * 12, extra_delivered=rto_b - rto_s,
                gmv_m=(rto_b - rto_s) * v["aov"])


# ---------- Lead scoring ----------
WEIGHTS = [("Budget", 0.25), ("Authority", 0.25), ("Need", 0.30), ("Timing", 0.20)]
# fictional sample leads: name, category, city, monthly orders band, B, A, N, T (0-5), note
LEADS = [
    ("Fashion brand A", "Fashion & apparel", "Mumbai", "50k+", 4, 5, 5, 4, "COD RTO near 35%; contract with current aggregator ends next quarter"),
    ("Ethnic wear brand B", "Ethnic wear", "Delhi NCR", "20-50k", 4, 4, 5, 5, "Festive season RTO spike; Head of SCM on the call"),
    ("Footwear brand C", "Footwear", "Hyderabad", "10-20k", 3, 4, 4, 3, "Size exchanges handled manually over WhatsApp"),
    ("Beauty brand D", "Beauty & personal care", "Mumbai", "50k+", 4, 3, 2, 2, "Low RTO; interest only in branded tracking"),
    ("Electronics brand E", "Electronics", "Gurugram", "50k+", 5, 4, 4, 4, "Support team flooded with where-is-my-order calls"),
    ("Home brand F", "Home furnishings", "Bengaluru", "5-10k", 3, 5, 4, 3, "Large parcels; 4 carriers managed on spreadsheets"),
    ("Supplement brand G", "Health foods & supplements", "Mumbai", "10-20k", 2, 3, 3, 2, "Happy with current setup; revisit after funding"),
    ("Pet brand H", "Pet care", "Bengaluru", "5-10k", 2, 5, 3, 3, "Founder interested; budget not set"),
    ("Fashion brand I", "Fashion & apparel", "Bengaluru", "20-50k", 4, 2, 5, 4, "Strong need; spoke with a manager, not the decision-maker"),
    ("Jewellery brand J", "Jewellery & accessories", "Mumbai", "under 5k", 1, 5, 2, 1, "Volume too low for now"),
    ("Activewear brand K", "Activewear", "Bengaluru", "5-10k", 3, 4, 3, 4, "Launching own returns policy next month"),
    ("Fashion brand L", "Fashion & apparel", "Mumbai", "50k+", 5, 5, 4, 3, "Evaluating two vendors; wants case studies"),
    ("Beauty brand M", "Beauty & personal care", "Gurugram", "20-50k", 3, 4, 3, 3, "Quick commerce growing; D2C site shipping flat"),
    ("Electronics brand N", "Electronics", "Mumbai", "20-50k", 4, 3, 4, 2, "Budget approved for next financial year"),
    ("Ethnic wear brand O", "Ethnic wear", "Jaipur", "10-20k", 3, 5, 5, 4, "Founder owns logistics; RTO hurting cash flow"),
    ("Home brand P", "Home furnishings", "Mumbai", "10-20k", 4, 4, 3, 2, "Built tracking in-house two years ago"),
    ("Footwear brand Q", "Footwear", "Delhi NCR", "5-10k", 2, 3, 4, 3, "Interested; asked for pricing first"),
    ("Supplement brand R", "Health foods & supplements", "Bengaluru", "20-50k", 3, 4, 3, 4, "Subscriptions launching; wants tracking emails"),
    ("Fashion brand S", "Fashion & apparel", "Kolkata", "10-20k", 2, 2, 4, 2, "Gatekeeper only; no decision-maker reached"),
    ("Beauty brand T", "Beauty & personal care", "Mumbai", "5-10k", 2, 5, 2, 2, "Low pain; not a fit this year"),
    ("Pet brand U", "Pet care", "Delhi NCR", "10-20k", 3, 4, 4, 4, "Same-day delivery promise; needs carrier allocation"),
    ("Electronics brand V", "Electronics", "Bengaluru", "under 5k", 1, 3, 3, 1, "Early stage; ships with one courier"),
    ("Fashion brand W", "Fashion & apparel", "Surat", "20-50k", 4, 4, 5, 3, "COD 70% of orders; open to prepaid nudges"),
    ("Home brand X", "Home furnishings", "Pune", "5-10k", 2, 4, 3, 3, "Interested in delivery-slot SMS only"),
    ("Jewellery brand Y", "Jewellery & accessories", "Bengaluru", "10-20k", 4, 4, 3, 4, "High-value parcels; insurance and exception alerts"),
]


def lead_score(l):
    b, a, n, t = l[4:8]
    s = (b * 0.25 + a * 0.25 + n * 0.30 + t * 0.20) / 5 * 100
    s = round(s, 1)
    d = "SQL - book AE demo" if s >= 70 else ("Nurture" if s >= 50 else "Disqualify")
    return s, d


# ---------- Funnel tracker (synthetic 12-week ramp of one SDR) ----------
FUNNEL_TARGETS = dict(emails=250, linkedin=60, dials=300, connects=36, conversations=24, booked=6, held=5, sql=4)
FUNNEL_WEEKS = [
    # wk, emails, linkedin, dials, connects, conversations, booked, held, sql
    (1, 60, 15, 50, 5, 3, 0, 0, 0),
    (2, 120, 30, 140, 15, 9, 1, 1, 0),
    (3, 180, 40, 210, 23, 14, 3, 2, 1),
    (4, 220, 50, 260, 29, 19, 4, 3, 2),
    (5, 240, 55, 290, 33, 22, 5, 4, 3),
    (6, 255, 60, 305, 36, 24, 6, 5, 4),
    (7, 250, 62, 310, 38, 25, 6, 5, 4),
    (8, 265, 58, 320, 37, 26, 7, 6, 5),
    (9, 260, 65, 315, 40, 27, 7, 6, 4),
    (10, 270, 64, 330, 41, 28, 8, 7, 5),
    (11, 255, 60, 300, 36, 25, 6, 5, 4),
    (12, 275, 66, 335, 43, 29, 8, 7, 6),
]

# ---------- Competitor comparison ----------
COMP_VENDORS = ["ClickPost", "Shiprocket", "Shipway", "AfterShip", "Narvar"]
COMP_ROWS = [
    ("Type of product", ["Post-purchase and multi-carrier logistics SaaS (single API)", "Courier aggregator with shipping, fulfilment and add-ons", "Courier aggregator with tracking, NDR and post-purchase tools", "Global tracking and post-purchase engagement SaaS", "Enterprise post-purchase CX platform (tracking, returns, notifications)"]),
    ("Main market", ["India, APAC, MENA; global brands", "India SMB and D2C", "India D2C, Shopify brands", "Global, cross-border D2C", "US and global enterprise retail"]),
    ("Typical customer", ["Mid-market and enterprise brands with their own carrier contracts", "Small and growing sellers using pre-negotiated courier rates", "Small and mid D2C brands on Shopify", "Mostly small businesses (86.6% of G2 reviewers)", "Large retailers"]),
    ("Carrier contracts", ["Brand keeps its own carrier contracts; 600+ carriers integrated", "Uses the aggregator's courier rates", "Mainly aggregator courier rates", "Tracking connects to the brand's carriers", "Tracking connects to the brand's carriers"]),
    ("RTO / NDR focus", ["Core: NDR automation, AI voice agent for delivery confirmation", "Add-on products for RTO", "NDR management offered", "Limited India COD focus", "Limited India COD focus"]),
    ("Pricing model", ["Custom SaaS quote", "Per-shipment rate card plus add-ons", "Plans plus shipping charges", "Subscription tiers", "Enterprise contract"]),
]
COMP_SOURCES = [
    "ClickPost SDR job description (Dec 2026): 600+ carriers through a single API, 50M+ shipments a month, AI voice agent Parth",
    "ClickPost, '8 Best Shiprocket Alternatives in India 2026' (clickpost.ai/alternatives/shiprocket): ClickPost on custom SaaS quote",
    "Shipway blog, 'Top ClickPost alternatives': Shipway positioned as a courier aggregator; Narvar focused on tracking and post-purchase experience",
    "G2, 'Compare AfterShip and ClickPost': reviewer company size (AfterShip 86.6% small business; ClickPost 60.2% mid-market)",
    "ClickPost eShipz alternatives page: Shiprocket for India SMB/D2C, Shipway for India D2C tracking and NDR",
]
# SDR battlecard: (competitor, when the prospect uses them, what to say)
BATTLECARD = [
    ("Shiprocket", "Growing brand that started on aggregator rates", "Keep your courier rates and add a layer that cuts RTO: NDR follow-up, delivery dates and branded tracking across every carrier."),
    ("Shipway", "Shopify D2C brand with basic NDR tools", "As volume grows past a few carriers, one API with automated exception handling saves ops hours every week."),
    ("AfterShip", "Brand using a global tracking tool", "India-specific COD and NDR workflows matter more here than tracking pages alone."),
    ("Narvar", "Large retailer considering an enterprise CX platform", "Same post-purchase depth with India carrier coverage and COD/RTO focus."),
    ("In-house build", "Brand with its own tracking scripts", "Every new carrier is a new integration to maintain; a single API removes that work."),
]
