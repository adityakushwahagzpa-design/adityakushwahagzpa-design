"""Builds the Excel workbooks for the six SDR sales projects. Run: python build_xlsx.py OUTDIR"""
import os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.worksheet.datavalidation import DataValidation
from data import *

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
F = "Arial"
NAVY = "1F3864"
HDR = PatternFill("solid", fgColor=NAVY)
INFILL = PatternFill("solid", fgColor="FFF2CC")
BAND = PatternFill("solid", fgColor="F2F2F2")
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
BLUE = Font(name=F, size=10, color="0000FF")
BLACK = Font(name=F, size=10)
GREEN = Font(name=F, size=10, color="008000")
BOLD = Font(name=F, size=10, bold=True)


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = Font(name=F, size=14, bold=True, color=NAVY)
    if sub:
        ws["A2"] = sub
        ws["A2"].font = Font(name=F, size=9, italic=True, color="595959")


def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = Font(name=F, size=10, bold=True, color="FFFFFF")
        cell.fill = HDR
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = BOX
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w


def cellw(ws, r, c, v, font=BLACK, fmt=None, wrap=False, fill=None):
    cell = ws.cell(row=r, column=c, value=v)
    cell.font = font
    cell.border = BOX
    cell.alignment = Alignment(wrap_text=wrap, vertical="top")
    if fmt:
        cell.number_format = fmt
    if fill:
        cell.fill = fill
    return cell


def save(wb, folder, name):
    d = os.path.join(OUT, folder)
    os.makedirs(d, exist_ok=True)
    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
    wb.save(os.path.join(d, name))


# ------------------------------------------------------------------ 1. Prospect list & ICP
def prospects():
    wb = Workbook()
    ws = wb.active
    ws.title = "ICP Criteria"
    title(ws, "Ideal Customer Profile (ICP) - Indian D2C brands for a post-purchase logistics SaaS",
          "Practice project. Scoring weights are the editable blue inputs; brand data are estimates from public information.")
    header(ws, 4, ["Category", "Avg RTO low", "Avg RTO high", "Band midpoint", "Category points (max 40)"], [30, 13, 13, 14, 22])
    for i, (c, lo, hi) in enumerate(CATEGORY_BANDS):
        r = 5 + i
        cellw(ws, r, 1, c)
        cellw(ws, r, 2, lo, BLUE, "0%")
        cellw(ws, r, 3, hi, BLUE, "0%")
        cellw(ws, r, 4, f"=AVERAGE(B{r}:C{r})", BLACK, "0.0%")
        cellw(ws, r, 5, f"=ROUND(D{r}/$B$19*$B$18,1)", BLACK, "0.0")
    last_cat = 4 + len(CATEGORY_BANDS)
    ws.cell(row=last_cat + 1, column=1, value="Source: Base.com, 'Average RTO Rate in India by Category: What D2C Brands Are Actually Seeing in 2026'.").font = Font(name=F, size=8, italic=True)
    ws["A17"] = "Scoring weights"; ws["A17"].font = BOLD
    rows = [("Max category points", 40, "0"), ("Highest band midpoint (scales points)", 0.375, "0.0%"),
            ("Points per sales channel", 7.5, "0.0"), ("Tier A cut-off (score >=)", 75, "0"), ("Tier B cut-off (score >=)", 60, "0")]
    for i, (lab, v, fmt) in enumerate(rows):
        cellw(ws, 18 + i, 1, lab); cellw(ws, 18 + i, 2, v, BLUE, fmt, fill=INFILL)
    ws["D17"] = "Scale tier points"; ws["D17"].font = BOLD
    for i, (s, p) in enumerate(SCALE_POINTS):
        cellw(ws, 18 + i, 4, s); cellw(ws, 18 + i, 5, p, BLUE, "0", fill=INFILL)
    ws["A24"] = "ICP score = category points (higher RTO = more pain ClickPost solves) + scale points + 7.5 points per sales channel (own site, marketplaces, quick commerce, offline stores)."
    ws["A24"].font = Font(name=F, size=9, italic=True)

    pl = wb.create_sheet("Prospect List")
    title(pl, "Target account list - 30 Indian D2C brands",
          "1 = brand sells on that channel (estimate). Brands named as ClickPost customers in its job description are excluded. Check the CRM before outreach.")
    cols = ["#", "Brand", "Category", "HQ city (est.)", "Own site", "Market-places", "Quick commerce", "Offline stores", "Scale tier",
            "RTO band mid", "Category pts", "Scale pts", "Channel pts", "ICP score", "Tier", "Primary persona", "Secondary persona", "Outreach angle", "Status"]
    header(pl, 4, cols, [4, 22, 24, 13, 8, 9, 9, 9, 10, 10, 10, 9, 9, 9, 6, 30, 28, 60, 14])
    pl.row_dimensions[4].height = 30
    dv = DataValidation(type="list", formula1='"Not contacted,In sequence,Meeting booked,Nurture,Disqualified"', allow_blank=True)
    pl.add_data_validation(dv)
    for i, p in enumerate(PROSPECTS):
        r = 5 + i
        name, cat, city, site, mkt, qc, off, scale = p
        fill = BAND if i % 2 else None
        cellw(pl, r, 1, i + 1, fill=fill)
        cellw(pl, r, 2, name, BOLD, fill=fill)
        cellw(pl, r, 3, cat, fill=fill)
        cellw(pl, r, 4, city, fill=fill)
        for j, v in enumerate([site, mkt, qc, off]):
            cellw(pl, r, 5 + j, v, BLUE, "0", fill=fill).alignment = Alignment(horizontal="center")
        cellw(pl, r, 9, scale, BLUE, fill=fill)
        cellw(pl, r, 10, f"=INDEX('ICP Criteria'!$D$5:$D${last_cat},MATCH(C{r},'ICP Criteria'!$A$5:$A${last_cat},0))", GREEN, "0.0%", fill=fill)
        cellw(pl, r, 11, f"=INDEX('ICP Criteria'!$E$5:$E${last_cat},MATCH(C{r},'ICP Criteria'!$A$5:$A${last_cat},0))", GREEN, "0.0", fill=fill)
        cellw(pl, r, 12, f"=INDEX('ICP Criteria'!$E$18:$E$20,MATCH(I{r},'ICP Criteria'!$D$18:$D$20,0))", GREEN, "0", fill=fill)
        cellw(pl, r, 13, f"=SUM(E{r}:H{r})*'ICP Criteria'!$B$20", BLACK, "0.0", fill=fill)
        cellw(pl, r, 14, f"=ROUND(K{r}+L{r}+M{r},1)", BOLD, "0.0", fill=fill)
        cellw(pl, r, 15, f"=IF(N{r}>='ICP Criteria'!$B$21,\"A\",IF(N{r}>='ICP Criteria'!$B$22,\"B\",\"C\"))", BOLD, fill=fill).alignment = Alignment(horizontal="center")
        p1, p2 = PERSONAS[cat]
        cellw(pl, r, 16, p1, fill=fill); cellw(pl, r, 17, p2, fill=fill)
        cellw(pl, r, 18, ANGLES[cat], wrap=True, fill=fill)
        cellw(pl, r, 19, "Not contacted", BLUE, fill=fill); dv.add(f"S{r}")
    pl.freeze_panes = "C5"
    pl.auto_filter.ref = f"A4:S{4 + len(PROSPECTS)}"
    end = 4 + len(PROSPECTS)

    sm = wb.create_sheet("Summary")
    title(sm, "Account summary", "Updates automatically from the Prospect List.")
    header(sm, 4, ["Tier", "Accounts", "Share", "Average ICP score"], [30, 12, 10, 18])
    for i, t in enumerate(["A", "B", "C"]):
        r = 5 + i
        cellw(sm, r, 1, f"Tier {t}")
        cellw(sm, r, 2, f"=COUNTIF('Prospect List'!$O$5:$O${end},\"{t}\")", GREEN, "0")
        cellw(sm, r, 3, f"=B{r}/SUM($B$5:$B$7)", BLACK, "0%")
        cellw(sm, r, 4, f"=IFERROR(AVERAGEIF('Prospect List'!$O$5:$O${end},\"{t}\",'Prospect List'!$N$5:$N${end}),0)", GREEN, "0.0")
    cellw(sm, 8, 1, "Total", BOLD); cellw(sm, 8, 2, "=SUM(B5:B7)", BOLD, "0")
    header(sm, 10, ["Category", "Accounts", "Average ICP score", "Tier A accounts"])
    for i, (c, lo, hi) in enumerate(CATEGORY_BANDS):
        r = 11 + i
        cellw(sm, r, 1, c)
        cellw(sm, r, 2, f"=COUNTIF('Prospect List'!$C$5:$C${end},A{r})", GREEN, "0")
        cellw(sm, r, 3, f"=IFERROR(AVERAGEIF('Prospect List'!$C$5:$C${end},A{r},'Prospect List'!$N$5:$N${end}),0)", GREEN, "0.0")
        cellw(sm, r, 4, f"=COUNTIFS('Prospect List'!$C$5:$C${end},A{r},'Prospect List'!$O$5:$O${end},\"A\")", GREEN, "0")
    # top 10 call list (sorted in Python, values pulled by formula)
    ranked = sorted(enumerate(PROSPECTS), key=lambda x: -icp_score(x[1])[3])[:10]
    header(sm, 23, ["Week 1 call list (top 10 by ICP score)", "ICP score", "Tier", "Primary persona"])
    for k, (idx, p) in enumerate(ranked):
        r = 24 + k; src = 5 + idx
        cellw(sm, r, 1, f"='Prospect List'!B{src}", GREEN)
        cellw(sm, r, 2, f"='Prospect List'!N{src}", GREEN, "0.0")
        cellw(sm, r, 3, f"='Prospect List'!O{src}", GREEN)
        cellw(sm, r, 4, f"='Prospect List'!P{src}", GREEN)
    sm.column_dimensions["D"].width = 34
    ch = BarChart(); ch.type = "bar"; ch.title = "Average ICP score by category"
    ch.add_data(Reference(sm, min_col=3, min_row=10, max_row=10 + len(CATEGORY_BANDS)), titles_from_data=True)
    ch.set_categories(Reference(sm, min_col=1, min_row=11, max_row=10 + len(CATEGORY_BANDS)))
    ch.roundedCorners = False; ch.legend = None; ch.x_axis.delete = False; ch.y_axis.delete = False
    ch.title.overlay = False; ch.height = 8; ch.width = 16
    sm.add_chart(ch, "F4")
    save(wb, "d2c-prospect-list-icp", "D2C_Prospect_List_ICP.xlsx")


# ------------------------------------------------------------------ 2. Outreach plan
SEQ = [
    (1, "Email", "E1 - Opening email", "Primary", "Name the RTO problem for their category; ask for 15 minutes"),
    (1, "LinkedIn", "L1 - Connection request (no pitch)", "Primary", "Get connected"),
    (2, "Call", "C1 - First call", "Primary", "Discovery: COD share, RTO rate, carriers used"),
    (4, "Email", "E2 - Category data point", "Primary", "Share the category RTO band and one fix"),
    (5, "LinkedIn", "L2 - Message after accepting", "Primary", "Short note referencing their channels"),
    (7, "Call", "C2 - Second call + voicemail", "Primary", "Ask for the right person if not them"),
    (8, "Email", "E3 - Savings estimate", "Secondary", "Bring in the second persona with a rupee estimate"),
    (11, "Call", "C3 - Third call", "Secondary", "Book the demo"),
    (14, "Email", "E4 - Customer-style example", "Primary", "Show how an exchange-first flow keeps revenue"),
    (17, "LinkedIn", "L3 - Comment or voice note", "Primary", "Stay visible without pitching"),
    (19, "Call", "C4 - Final call", "Primary", "Last attempt to book"),
    (21, "Email", "E5 - Break-up email", "Primary", "Close the loop politely; leave the door open"),
]
TEMPLATES = [
    ("E1", "Email", "{Brand}'s COD returns", "Hi {First name},\n\n{Category} brands in India often see 25-40% of COD orders come back as RTO, and each one costs about Rs 180-240 in shipping alone.\n\nWe help D2C brands cut that with automated follow-up on failed deliveries, delivery dates on the product page and COD-to-prepaid nudges, across every courier they already use.\n\nWould 15 minutes next week be useful to see where {Brand} stands?\n\n{My name}"),
    ("E2", "Email", "One number from {Category}", "Hi {First name},\n\nOne pattern from {Category}: most RTO comes from a small set of pincodes and first-time COD buyers. Brands that confirm the address and nudge these buyers to prepaid before dispatch see fewer failed deliveries.\n\nHappy to share how this would look on {Brand}'s orders. Does Thursday or Friday work?"),
    ("E3", "Email", "Rough RTO cost for {Brand}", "Hi {First name},\n\nI ran a rough estimate: at {orders} orders a month and a {cod}% COD share, cutting COD RTO by 5 points would save about Rs {saving} a month in shipping and COD fees.\n\nThe calculator is here: {link}. Worth a 20-minute walkthrough with your team?"),
    ("E4", "Email", "Exchanges instead of refunds", "Hi {First name},\n\nFor {Category}, size and fit drive many returns. An exchange-first returns portal keeps that revenue instead of refunding it, and customers get live updates on WhatsApp and SMS.\n\nShould I set up a short demo?"),
    ("E5", "Email", "Closing the loop", "Hi {First name},\n\nI haven't heard back, so I'll assume RTO isn't a priority right now. If that changes before the festive season, just reply to this email and I'll send a 2-minute summary.\n\nThanks, {My name}"),
    ("L1", "LinkedIn", "", "Hi {First name}, I work with D2C operations leaders on delivery and returns. Would be glad to connect."),
    ("L2", "LinkedIn", "", "Thanks for connecting, {First name}. Saw {Brand} now sells on {channels}. Shipping across that many channels usually means more carriers to manage. How are you handling failed deliveries today?"),
    ("L3", "LinkedIn", "", "Short comment on their post, or a 30-second voice note: one useful idea on RTO for their category, no pitch."),
]
CALL_SCRIPT = [
    ("Opener (10 sec)", "Hi {First name}, this is {My name} from ClickPost. I know I'm calling out of the blue. Can I take 30 seconds to say why, and then you decide if we keep talking?"),
    ("Reason for call", "We work with D2C brands like Nykaa and Meesho on post-purchase: tracking, failed deliveries and returns. I'm calling because {Category} brands usually lose a lot to COD RTO."),
    ("Discovery question 1", "Roughly what share of your orders are cash on delivery?"),
    ("Discovery question 2", "And of those, how many come back undelivered? Do you track it by pincode or courier?"),
    ("Discovery question 3", "How many couriers do you use today, and how does your team follow up when a delivery fails?"),
    ("Pain check", "If that RTO number dropped by a few points, what would it mean for your team this quarter?"),
    ("Ask", "It sounds worth a proper look. Can I book 30 minutes with our solutions team to go through your numbers? Does Tuesday at 11 work?"),
    ("If not the right person", "Who looks after delivery and returns at {Brand}? Would you mind if I mention you suggested I reach out?"),
]
OBJECTIONS = [
    ("We already use Shiprocket / an aggregator.", "Great, you can keep your courier rates. We sit on top of the couriers you use and focus on cutting RTO and support tickets. Would it help to see the difference on your own data?"),
    ("No budget right now.", "Understood. Most teams look at it as a cost saving: RTO costs about Rs 180-240 per order in shipping alone. If the savings cover the cost, would it be worth a look next quarter?"),
    ("Send me an email.", "Happy to. So I send something useful, what matters more to you right now: RTO, support calls or returns?"),
    ("We built tracking in-house.", "That's a strong team. The hard part is usually keeping up with each courier's changes. How many couriers does your team maintain today?"),
    ("RTO isn't a big problem for us.", "That's good to hear. Then the bigger win may be repeat purchases from your tracking page. What do customers see after they order today?"),
    ("Call me after the festive season.", "Makes sense. Most brands set this up before peak so it pays off during it. Could we do 20 minutes now and plan the timing together?"),
    ("Who else uses you?", "Nykaa, Meesho, GIVA and Bluestone are among our customers in India, and we process over 50 million shipments a month."),
    ("I'm not the right person.", "Thanks for telling me. Who handles delivery and returns? Would you be comfortable introducing us?"),
]


def outreach():
    wb = Workbook()
    ws = wb.active; ws.title = "Sequence"
    title(ws, "3-week outbound sequence - logistics SaaS for D2C brands",
          "12 touches over 21 days across email, LinkedIn and calls. Template IDs link to the Templates sheet.")
    header(ws, 4, ["Day", "Channel", "Step", "Persona", "Objective"], [7, 11, 36, 12, 60])
    for i, s in enumerate(SEQ):
        for j, v in enumerate(s):
            cellw(ws, 5 + i, j + 1, v, wrap=(j == 4), fill=BAND if i % 2 else None)
    e = 4 + len(SEQ)
    header(ws, e + 2, ["Channel", "Touches per contact"])
    for k, ch in enumerate(["Email", "LinkedIn", "Call"]):
        cellw(ws, e + 3 + k, 1, ch); cellw(ws, e + 3 + k, 2, f"=COUNTIF($B$5:$B${e},A{e + 3 + k})", BLACK, "0")
    cellw(ws, e + 6, 1, "Total", BOLD); cellw(ws, e + 6, 2, f"=SUM(B{e + 3}:B{e + 5})", BOLD, "0")

    tp = wb.create_sheet("Templates")
    title(tp, "Message templates", "Fill the {placeholders} for each account from the prospect list.")
    header(tp, 4, ["ID", "Channel", "Subject", "Message"], [6, 10, 30, 100])
    for i, t in enumerate(TEMPLATES):
        for j, v in enumerate(t):
            cellw(tp, 5 + i, j + 1, v, wrap=True)
        tp.row_dimensions[5 + i].height = 140 if t[1] == "Email" else 45

    cs = wb.create_sheet("Call Script")
    title(cs, "Cold call script", "Aim: a booked meeting, not a full pitch on the first call.")
    header(cs, 4, ["Stage", "What to say"], [24, 110])
    for i, t in enumerate(CALL_SCRIPT):
        cellw(cs, 5 + i, 1, t[0], BOLD); cellw(cs, 5 + i, 2, t[1], wrap=True)

    ob = wb.create_sheet("Objection Handling")
    title(ob, "Objection handling", "Acknowledge, ask a question, then move to the next step.")
    header(ob, 4, ["Objection", "Response"], [40, 110])
    for i, t in enumerate(OBJECTIONS):
        cellw(ob, 5 + i, 1, t[0], BOLD, wrap=True); cellw(ob, 5 + i, 2, t[1], wrap=True)

    ap = wb.create_sheet("Activity Plan")
    title(ap, "Activity plan for one sequence wave", "Blue cells are inputs.")
    rows = [("Target accounts", 30, "0", None), ("Contacts per account", 2, "0", None),
            ("Contacts in sequence", "=B4*B5", "0", None), ("Touches per contact", "=Sequence!B%d" % (e + 6), "0", None),
            ("Total touches over 3 weeks", "=B6*B7", "#,##0", None), ("Touches per working day (15 days)", "=B8/15", "0.0", None),
            ("Expected reply or meeting rate", 0.08, "0.0%", None), ("Expected meetings from the wave", "=ROUND(B6*B10,0)", "0", None)]
    for i, (lab, v, fmt, _) in enumerate(rows):
        r = 4 + i
        cellw(ap, r, 1, lab)
        isin = not (isinstance(v, str) and v.startswith("="))
        cellw(ap, r, 2, v, BLUE if isin else (GREEN if "Sequence" in str(v) else BLACK), fmt, fill=INFILL if isin else None)
    ap["A13"] = "Meeting rate is an assumption for planning; replace it with the team's real rate after the first wave."
    ap["A13"].font = Font(name=F, size=8, italic=True)
    ap.column_dimensions["A"].width = 38; ap.column_dimensions["B"].width = 12
    save(wb, "logistics-saas-outreach-plan", "Logistics_SaaS_Outreach_Plan.xlsx")


# ------------------------------------------------------------------ 3. RTO savings calculator
def calculator():
    wb = Workbook()
    ws = wb.active; ws.title = "Calculator"
    title(ws, "RTO savings calculator - D2C brand", "Change the yellow inputs. All results are formulas. Figures are an illustration, not a quote.")
    header(ws, 4, ["Input", "Value", "Source / assumption"], [48, 14, 110])
    ref = {}
    for i, (k, lab, v, fmt, src) in enumerate(CALC_INPUTS):
        r = 5 + i
        cellw(ws, r, 1, lab); cellw(ws, r, 2, v, BLUE, fmt, fill=INFILL); cellw(ws, r, 3, src, wrap=True)
        ref[k] = f"$B${r}"
    R = ref
    base = 5 + len(CALC_INPUTS) + 1
    header(ws, base, ["Result", "Today", "After changes", "Change"])
    ws.column_dimensions["D"].width = 16
    lines = [
        ("COD orders", f"={R['orders']}*{R['cod_share']}", f"={R['orders']}*({R['cod_share']}-{R['shift_prepaid']})", "#,##0"),
        ("Prepaid orders", f"={R['orders']}-B{base+1}", f"={R['orders']}-C{base+1}", "#,##0"),
        ("RTO orders", f"=B{base+1}*{R['cod_rto']}+B{base+2}*{R['pre_rto']}", f"=C{base+1}*({R['cod_rto']}-{R['cut_cod_rto']})+C{base+2}*{R['pre_rto']}", "#,##0"),
        ("Blended RTO rate", f"=B{base+3}/{R['orders']}", f"=C{base+3}/{R['orders']}", "0.0%"),
        ("RTO logistics cost (Rs a month)", f"=B{base+3}*{R['rto_cost']}", f"=C{base+3}*{R['rto_cost']}", "#,##0"),
        ("COD fees (Rs a month)", f"=B{base+1}*{R['cod_fee']}", f"=C{base+1}*{R['cod_fee']}", "#,##0"),
        ("Total cost (Rs a month)", f"=B{base+5}+B{base+6}", f"=C{base+5}+C{base+6}", "#,##0"),
        ("Total cost (Rs a year)", f"=B{base+7}*12", f"=C{base+7}*12", "#,##0"),
        ("Orders delivered", f"={R['orders']}-B{base+3}", f"={R['orders']}-C{base+3}", "#,##0"),
        ("Delivered sales value (Rs a month)", f"=B{base+9}*{R['aov']}", f"=C{base+9}*{R['aov']}", "#,##0"),
    ]
    for i, (lab, b, c, fmt) in enumerate(lines):
        r = base + 1 + i
        bold = BOLD if "Total" in lab else BLACK
        cellw(ws, r, 1, lab, bold); cellw(ws, r, 2, b, bold, fmt); cellw(ws, r, 3, c, bold, fmt)
        cellw(ws, r, 4, f"=C{r}-B{r}", bold, ("0.0%" if "%" in fmt else "#,##0;(#,##0);-"))
    k = base + 12
    ws.cell(row=k, column=1, value="Headline").font = BOLD
    cellw(ws, k + 1, 1, "Monthly saving (Rs)", BOLD); cellw(ws, k + 1, 2, f"=B{base+7}-C{base+7}", BOLD, "#,##0")
    cellw(ws, k + 2, 1, "Annual saving (Rs)", BOLD); cellw(ws, k + 2, 2, f"=B{base+8}-C{base+8}", BOLD, "#,##0")
    cellw(ws, k + 3, 1, "Extra orders delivered a month"); cellw(ws, k + 3, 2, f"=C{base+9}-B{base+9}", BLACK, "#,##0")
    cellw(ws, k + 4, 1, "Extra delivered sales value a month (Rs)"); cellw(ws, k + 4, 2, f"=C{base+10}-B{base+10}", BLACK, "#,##0")
    cellw(ws, k + 5, 1, "Cost per delivered order, today (Rs)"); cellw(ws, k + 5, 2, f"=B{base+7}/B{base+9}", BLACK, "0.0")
    cellw(ws, k + 6, 1, "Cost per delivered order, after (Rs)"); cellw(ws, k + 6, 2, f"=C{base+7}/C{base+9}", BLACK, "0.0")
    ws.cell(row=k + 8, column=1, value="Scope: counts shipping on RTO orders and COD fees only. It leaves out lost margin, blocked stock, repacking beyond the handling cost, and the software fee.").font = Font(name=F, size=8, italic=True)

    sn = wb.create_sheet("Sensitivity")
    title(sn, "Annual saving (Rs lakh) by COD RTO cut and prepaid shift", "Uses the order volume, rates and costs on the Calculator sheet.")
    cuts = [0.02, 0.04, 0.06, 0.08, 0.10]; shifts = [0, 0.05, 0.10, 0.15]
    cellw(sn, 4, 1, "COD RTO cut (pts) / prepaid shift (pts)", BOLD)
    sn.column_dimensions["A"].width = 38
    for j, s in enumerate(shifts):
        cellw(sn, 4, 2 + j, s, BLUE, "0%", fill=INFILL); sn.column_dimensions[get_column_letter(2 + j)].width = 12
    C = "Calculator!"
    for i, cu in enumerate(cuts):
        r = 5 + i
        cellw(sn, r, 1, cu, BLUE, "0%", fill=INFILL)
        for j in range(len(shifts)):
            col = get_column_letter(2 + j)
            o, cs, cr, pr, rc, cf = (C + R[x] for x in ["orders", "cod_share", "cod_rto", "pre_rto", "rto_cost", "cod_fee"])
            today = f"({o}*{cs}*{cr}+{o}*(1-{cs})*{pr})*{rc}+{o}*{cs}*{cf}"
            after = f"({o}*({cs}-{col}$4)*({cr}-$A{r})+{o}*(1-{cs}+{col}$4)*{pr})*{rc}+{o}*({cs}-{col}$4)*{cf}"
            cellw(sn, r, 2 + j, f"=({today}-({after}))*12/100000", GREEN, "0.0")
    save(wb, "rto-savings-calculator", "RTO_Savings_Calculator.xlsx")


# ------------------------------------------------------------------ 4. Discovery & lead scoring
QUESTIONS = [
    ("Need", "Roughly what share of your orders are cash on delivery?"),
    ("Need", "What share of COD orders come back undelivered? Is it tracked by pincode or courier?"),
    ("Need", "How does the team follow up when a delivery fails today?"),
    ("Need", "How many support tickets a week are 'where is my order' questions?"),
    ("Need", "How are returns and exchanges handled: portal, email or WhatsApp?"),
    ("Need", "How many couriers do you use, and who chooses the courier for each order?"),
    ("Authority", "Who else would be involved in choosing a tool like this?"),
    ("Authority", "Who owns the RTO number: operations, supply chain or finance?"),
    ("Budget", "Is there a budget for logistics or CX tools this year, or would savings need to fund it?"),
    ("Budget", "What do you pay today for tracking, NDR or returns tools?"),
    ("Timing", "When does your current courier or tool contract renew?"),
    ("Timing", "Is there an event that sets the timeline, like the festive season or a funding round?"),
]
RUBRIC = [
    ("Budget", "0: no budget, no savings case | 3: budget possible if savings shown | 5: budget set aside this year"),
    ("Authority", "0: no contact with influence | 3: influencer who can bring the decision-maker | 5: decision-maker on the call"),
    ("Need", "0: no RTO or CX pain | 3: clear pain, not measured | 5: measured, costly pain the team wants fixed"),
    ("Timing", "0: no timeline | 3: within 6 months | 5: within this quarter or before peak season"),
]


def leadscoring():
    wb = Workbook()
    ws = wb.active; ws.title = "Discovery Questions"
    title(ws, "Discovery call guide - post-purchase logistics SaaS", "12 questions mapped to BANT. Ask need questions first; budget comes last.")
    header(ws, 4, ["#", "BANT area", "Question"], [5, 12, 100])
    for i, (a, q) in enumerate(QUESTIONS):
        cellw(ws, 5 + i, 1, i + 1); cellw(ws, 5 + i, 2, a, BOLD); cellw(ws, 5 + i, 3, q, wrap=True)

    rs = wb.create_sheet("Scoring Rules")
    title(rs, "Lead scoring rules (BANT, 0-5 scale)", "Weights are blue inputs and must add up to 100%.")
    header(rs, 4, ["Criterion", "Weight", "How to score 0-5"], [14, 10, 100])
    for i, (c, w) in enumerate(WEIGHTS):
        cellw(rs, 5 + i, 1, c, BOLD); cellw(rs, 5 + i, 2, w, BLUE, "0%", fill=INFILL); cellw(rs, 5 + i, 3, RUBRIC[i][1], wrap=True)
    cellw(rs, 9, 1, "Total", BOLD); cellw(rs, 9, 2, "=SUM(B5:B8)", BOLD, "0%")
    cellw(rs, 11, 1, "SQL cut-off"); cellw(rs, 11, 2, 70, BLUE, "0", fill=INFILL); cellw(rs, 11, 3, "Score >= cut-off: pass to the Account Executive and book a demo")
    cellw(rs, 12, 1, "Nurture cut-off"); cellw(rs, 12, 2, 50, BLUE, "0", fill=INFILL); cellw(rs, 12, 3, "Score between the two cut-offs: nurture sequence; below: disqualify for now")

    ls = wb.create_sheet("Lead Scores")
    title(ls, "Lead scores - 25 sample leads", "Fictional leads with sample discovery notes. Enter 0-5 scores in the blue cells.")
    cols = ["#", "Lead (fictional)", "Category", "City", "Monthly orders", "Budget", "Authority", "Need", "Timing", "Score (0-100)", "Decision", "Discovery note"]
    header(ls, 4, cols, [4, 22, 24, 11, 12, 8, 9, 7, 8, 11, 20, 70])
    for i, l in enumerate(LEADS):
        r = 5 + i; fill = BAND if i % 2 else None
        cellw(ls, r, 1, i + 1, fill=fill); cellw(ls, r, 2, l[0], BOLD, fill=fill)
        for j, v in enumerate(l[1:4]):
            cellw(ls, r, 3 + j, v, fill=fill)
        for j, v in enumerate(l[4:8]):
            cellw(ls, r, 6 + j, v, BLUE, "0", fill=fill)
        cellw(ls, r, 10, f"=ROUND((F{r}*'Scoring Rules'!$B$5+G{r}*'Scoring Rules'!$B$6+H{r}*'Scoring Rules'!$B$7+I{r}*'Scoring Rules'!$B$8)/5*100,1)", BOLD, "0.0", fill=fill)
        cellw(ls, r, 11, f"=IF(J{r}>='Scoring Rules'!$B$11,\"SQL - book AE demo\",IF(J{r}>='Scoring Rules'!$B$12,\"Nurture\",\"Disqualify\"))", BOLD, fill=fill)
        cellw(ls, r, 12, l[8], wrap=True, fill=fill)
    end = 4 + len(LEADS)
    ls.freeze_panes = "C5"; ls.auto_filter.ref = f"A4:L{end}"
    s = end + 2
    header(ls, s, ["", "Decision", "Leads", "", "", "Share"])
    for k, d in enumerate(["SQL - book AE demo", "Nurture", "Disqualify"]):
        r = s + 1 + k
        cellw(ls, r, 2, d, BOLD); cellw(ls, r, 3, f"=COUNTIF($K$5:$K${end},B{r})", BLACK, "0")
        cellw(ls, r, 6, f"=C{r}/COUNTA($B$5:$B${end})", BLACK, "0%")
    save(wb, "discovery-lead-scoring-bant", "Discovery_Lead_Scoring_BANT.xlsx")


# ------------------------------------------------------------------ 5. Funnel tracker
def funnel():
    wb = Workbook()
    ws = wb.active; ws.title = "Weekly Activity"
    title(ws, "SDR activity and pipeline tracker - first 12 weeks", "Synthetic data for one SDR ramping up. Blue cells are entries; targets are on row 5.")
    cols = ["Week", "Emails", "LinkedIn", "Dials", "Connects", "Conversations", "Meetings booked", "Meetings held", "SQLs accepted",
            "Connect rate", "Dial to meeting", "Show rate", "Meeting to SQL", "Meetings vs target"]
    header(ws, 4, cols, [9, 9, 9, 9, 9, 13, 10, 10, 10, 10, 11, 10, 11, 12])
    ws.row_dimensions[4].height = 30
    keys = ["emails", "linkedin", "dials", "connects", "conversations", "booked", "held", "sql"]
    cellw(ws, 5, 1, "Target", BOLD, fill=INFILL)
    for j, k in enumerate(keys):
        cellw(ws, 5, 2 + j, FUNNEL_TARGETS[k], BLUE, "0", fill=INFILL)
    for i, w in enumerate(FUNNEL_WEEKS):
        r = 6 + i; fill = BAND if i % 2 else None
        cellw(ws, r, 1, f"Week {w[0]}", fill=fill)
        for j, v in enumerate(w[1:]):
            cellw(ws, r, 2 + j, v, BLUE, "0", fill=fill)
        cellw(ws, r, 10, f"=IFERROR(E{r}/D{r},0)", BLACK, "0.0%", fill=fill)
        cellw(ws, r, 11, f"=IFERROR(G{r}/D{r},0)", BLACK, "0.0%", fill=fill)
        cellw(ws, r, 12, f"=IFERROR(H{r}/G{r},0)", BLACK, "0%", fill=fill)
        cellw(ws, r, 13, f"=IFERROR(I{r}/H{r},0)", BLACK, "0%", fill=fill)
        cellw(ws, r, 14, f"=G{r}/$G$5", BLACK, "0%", fill=fill)
    end = 5 + len(FUNNEL_WEEKS)
    t = end + 1
    cellw(ws, t, 1, "Total", BOLD)
    for j in range(8):
        col = get_column_letter(2 + j)
        cellw(ws, t, 2 + j, f"=SUM({col}6:{col}{end})", BOLD, "#,##0")
    for col, f, fmt in [("J", f"=E{t}/D{t}", "0.0%"), ("K", f"=G{t}/D{t}", "0.0%"), ("L", f"=H{t}/G{t}", "0%"), ("M", f"=I{t}/H{t}", "0%")]:
        cellw(ws, t, ord(col) - 64, f, BOLD, fmt)
    cellw(ws, t + 1, 1, "Weeks 7-12", BOLD)
    for j in range(8):
        col = get_column_letter(2 + j)
        cellw(ws, t + 1, 2 + j, f"=SUM({col}12:{col}{end})", BOLD, "#,##0")
    cellw(ws, t + 1, 14, f"=AVERAGE(N12:N{end})", BOLD, "0%")
    ws.cell(row=t + 2, column=1, value="Row 'Weeks 7-12' shows the SDR after ramp-up; column N there is the average of weekly meetings vs target.").font = Font(name=F, size=8, italic=True)

    ch = LineChart(); ch.title = "Meetings booked vs target"
    ch.add_data(Reference(ws, min_col=7, min_row=4, max_row=end), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=6, max_row=end))
    ch.roundedCorners = False; ch.legend.overlay = False; ch.x_axis.delete = False; ch.y_axis.delete = False
    ch.title.overlay = False; ch.height = 7; ch.width = 16
    ws.add_chart(ch, f"A{t + 4}")

    fs = wb.create_sheet("Funnel")
    title(fs, "12-week funnel", "Each stage as a share of dials and of the stage before.")
    header(fs, 4, ["Stage", "Count", "% of dials", "% of previous stage"], [22, 10, 12, 18])
    stages = [("Dials", "D"), ("Connects", "E"), ("Conversations", "F"), ("Meetings booked", "G"), ("Meetings held", "H"), ("SQLs accepted", "I")]
    for i, (s, col) in enumerate(stages):
        r = 5 + i
        cellw(fs, r, 1, s, BOLD); cellw(fs, r, 2, f"='Weekly Activity'!{col}{t}", GREEN, "#,##0")
        cellw(fs, r, 3, f"=B{r}/$B$5", BLACK, "0.0%")
        cellw(fs, r, 4, "" if i == 0 else f"=B{r}/B{r-1}", BLACK, "0.0%")
    bc = BarChart(); bc.type = "bar"; bc.title = "Funnel (12 weeks)"
    bc.add_data(Reference(fs, min_col=2, min_row=4, max_row=10), titles_from_data=True)
    bc.set_categories(Reference(fs, min_col=1, min_row=5, max_row=10))
    bc.roundedCorners = False; bc.legend = None; bc.x_axis.delete = False; bc.y_axis.delete = False
    bc.x_axis.scaling.orientation = "maxMin"; bc.title.overlay = False; bc.height = 7; bc.width = 14
    fs.add_chart(bc, "F4")
    save(wb, "sdr-sales-funnel-tracker", "SDR_Sales_Funnel_Tracker.xlsx")


# ------------------------------------------------------------------ 6. Competitor comparison
SCORES = {  # my assessment for SDR positioning, 1-5
    "India COD / RTO tools": [5, 3, 3, 2, 2],
    "Multi-carrier depth": [5, 3, 3, 4, 4],
    "Enterprise readiness": [5, 2, 2, 3, 5],
    "Fit for brands with own carrier contracts": [5, 2, 3, 4, 4],
    "Fit for very small sellers": [2, 5, 4, 4, 1],
}


def competitors():
    wb = Workbook()
    ws = wb.active; ws.title = "Comparison"
    title(ws, "Post-purchase logistics software - competitor comparison (India focus)", "Public information, Dec 2026. See the Sources sheet.")
    header(ws, 4, ["Area"] + COMP_VENDORS, [20, 34, 30, 30, 30, 30])
    for i, (a, vals) in enumerate(COMP_ROWS):
        r = 5 + i
        cellw(ws, r, 1, a, BOLD)
        for j, v in enumerate(vals):
            cellw(ws, r, 2 + j, v, wrap=True, fill=PatternFill("solid", fgColor="E2EFDA") if j == 0 else None)
        ws.row_dimensions[r].height = 48

    sc = wb.create_sheet("Fit Scores")
    title(sc, "Fit scores for SDR positioning (1-5)", "My assessment from the public sources, not vendor-verified. Blue cells can be changed.")
    header(sc, 4, ["Criterion", "Weight"] + COMP_VENDORS, [40, 9, 12, 12, 12, 12, 12])
    weights = [0.30, 0.20, 0.20, 0.20, 0.10]
    for i, (c, vals) in enumerate(SCORES.items()):
        r = 5 + i
        cellw(sc, r, 1, c); cellw(sc, r, 2, weights[i], BLUE, "0%", fill=INFILL)
        for j, v in enumerate(vals):
            cellw(sc, r, 3 + j, v, BLUE, "0")
    r = 5 + len(SCORES)
    cellw(sc, r, 1, "Weighted score for a mid-size Indian D2C brand", BOLD); cellw(sc, r, 2, f"=SUM(B5:B{r-1})", BOLD, "0%")
    for j in range(len(COMP_VENDORS)):
        col = get_column_letter(3 + j)
        cellw(sc, r, 3 + j, f"=SUMPRODUCT($B$5:$B${r-1},{col}5:{col}{r-1})", BOLD, "0.00")

    bc = wb.create_sheet("Battlecard")
    title(bc, "SDR battlecard", "What to say when a prospect already uses another option.")
    header(bc, 4, ["Prospect uses", "Typical situation", "What to say"], [16, 40, 100])
    for i, b in enumerate(BATTLECARD):
        for j, v in enumerate(b):
            cellw(bc, 5 + i, 1 + j, v, BOLD if j == 0 else BLACK, wrap=True)
        bc.row_dimensions[5 + i].height = 32

    so = wb.create_sheet("Sources")
    title(so, "Sources")
    so.column_dimensions["A"].width = 140
    for i, s in enumerate(COMP_SOURCES):
        cellw(so, 3 + i, 1, s, wrap=True)
    save(wb, "post-purchase-competitor-comparison", "Post_Purchase_Competitor_Comparison.xlsx")


if __name__ == "__main__":
    prospects(); outreach(); calculator(); leadscoring(); funnel(); competitors()
    print("built")
