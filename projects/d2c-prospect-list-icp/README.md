# D2C Prospect List & Ideal Customer Profile | Excel

A scored target account list of 30 Indian D2C brands for a post-purchase logistics SaaS (ClickPost-style), with the person to call first and an opening angle for each.

Part of a six-project **SDR sales toolkit** built for a Sales Development Representative role in B2B SaaS (post-purchase logistics for Indian D2C brands).

**Live website:** [SDR Sales Toolkit: D2C Prospect List & Ideal Customer Profile](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#prospects) · **Workbook:** [D2C_Prospect_List_ICP.xlsx](D2C_Prospect_List_ICP.xlsx) · **All six projects:** [sdr-sales-toolkit](https://github.com/adityakushwahagzpa-design/adityakushwahagzpa-design/tree/main/projects/sdr-sales-toolkit)

| | |
|:--|:--|
| **What was analysed** | 30 Indian D2C brands across 10 categories: category RTO band (Base.com 2026 benchmarks), sales channels (own site, marketplaces, quick commerce, offline stores) and scale. Brands named as ClickPost customers in its job description are left out. |
| **What was done** | An ICP score out of 100: category RTO points (max 40, scaled to the highest band midpoint of 37.5%), scale points (Large 30, Mid 22, Emerging 12) and 7.5 points per sales channel; tiers by cut-off (A 75+, B 60-74.9); primary and secondary persona and an opening angle by category; a status drop-down for the sequence. |
| **Key finding** | 7 Tier A, 14 Tier B and 9 Tier C accounts. All 7 Tier A brands are in fashion and ethnic wear, where COD RTO runs 25-45%: Snitch (94.7), Libas (92.5), Bewakoof, The Souled Store and Rare Rabbit (87.2 each) make the week 1 call list. |

![D2C Prospect List & Ideal Customer Profile](screenshot.png)

## Workbook

- ICP Criteria: category RTO bands, scoring weights (editable)
- Prospect List: 30 brands, formulas for every score and tier, filter and status drop-down
- Summary: accounts by tier and category, week 1 call list, chart

Blue text marks inputs, black text formulas and green text links to other sheets. Every result is a formula, so changing an input updates the whole workbook.

## Note

Channel and scale fields are estimates from public news, and HQ cities are approximate; verify before outreach and check the CRM for existing customers.

The workbook is built by [`build_xlsx.py`](../sdr-sales-toolkit/build_xlsx.py) from [`data.py`](../sdr-sales-toolkit/data.py).
