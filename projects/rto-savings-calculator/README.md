# RTO Savings Calculator for D2C Brands | Excel + live calculator

A calculator an SDR can use on a call to show a D2C brand what failed deliveries (RTO) cost it each month, and what it saves if COD RTO falls and some COD orders move to prepaid.

Part of a six-project **SDR sales toolkit** built for a Sales Development Representative role in B2B SaaS (post-purchase logistics for Indian D2C brands).

**Live website:** [SDR Sales Toolkit: RTO Savings Calculator for D2C Brands](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#calculator) · **Workbook:** [RTO_Savings_Calculator.xlsx](RTO_Savings_Calculator.xlsx) · **All six projects:** [sdr-sales-toolkit](https://github.com/adityakushwahagzpa-design/adityakushwahagzpa-design/tree/main/projects/sdr-sales-toolkit)

| | |
|:--|:--|
| **What was analysed** | A mid-size D2C brand: 30,000 orders a month, Rs 1,200 average order, 55% COD, 30% COD RTO and 4% prepaid RTO, Rs 210 logistics cost per RTO and a Rs 30 COD fee. Each input is sourced (Amazon Shipping India, Razorpay, ClickPost RTO statistics, Base.com, Upstox). |
| **What was done** | Formulas for COD and prepaid orders, RTO orders, blended RTO rate, monthly and annual cost and cost per delivered order, before and after two levers (COD RTO cut by 5 points; 5 points of COD moved to prepaid); a sensitivity table of annual savings for 2-10 point RTO cuts and 0-15 point prepaid shifts. |
| **Key finding** | Blended RTO falls from 18.3% to 14.5% (5,490 to 4,350 returned orders). Saving: Rs 2.84 lakh a month, Rs 34.1 lakh a year; 1,140 more orders delivered a month (Rs 13.7 lakh of sales); cost per delivered order down from Rs 67.2 to Rs 53.2. |

![RTO Savings Calculator for D2C Brands](screenshot.png)

## Workbook

- Calculator: 9 yellow inputs with sources, results and headline (all formulas)
- Sensitivity: annual saving in Rs lakh for 20 combinations

Blue text marks inputs, black text formulas and green text links to other sheets. Every result is a formula, so changing an input updates the whole workbook.

## Note

Counts shipping on RTO orders and COD fees only; lost margin, blocked stock and the software fee are left out. An illustration, not a quote.

The workbook is built by [`build_xlsx.py`](../sdr-sales-toolkit/build_xlsx.py) from [`data.py`](../sdr-sales-toolkit/data.py).
