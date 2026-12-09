# SDR Sales Funnel & Pipeline Tracker | Excel

A weekly activity and pipeline tracker for one SDR's first 12 weeks: calls, connects, meetings booked and held, and SQLs accepted by the Account Executive, against weekly targets.

Part of a six-project **SDR sales toolkit** built for a Sales Development Representative role in B2B SaaS (post-purchase logistics for Indian D2C brands).

**Live website:** [SDR Sales Toolkit: SDR Sales Funnel & Pipeline Tracker](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#funnel) · **Workbook:** [SDR_Sales_Funnel_Tracker.xlsx](SDR_Sales_Funnel_Tracker.xlsx) · **All six projects:** [sdr-sales-toolkit](https://github.com/adityakushwahagzpa-design/adityakushwahagzpa-design/tree/main/projects/sdr-sales-toolkit)

| | |
|:--|:--|
| **What was analysed** | 12 weeks of sample activity for a ramping SDR (emails, LinkedIn touches, dials, connects, conversations, meetings booked and held, SQLs) and weekly targets (300 dials, 6 meetings, 4 SQLs). |
| **What was done** | Weekly connect rate, dial-to-meeting rate, show rate, meeting-to-SQL rate and meetings vs target with formulas; totals for all 12 weeks and for weeks 7-12 after ramp-up; a funnel sheet with stage-to-stage conversion; line and bar charts. |
| **Key finding** | 3,165 dials led to 376 connects (11.9%), 61 meetings booked (1.9% of dials), 51 held (84% show rate) and 38 SQLs (75% of meetings held). After ramp-up (weeks 7-12) the SDR averaged 117% of the meeting target. |

![SDR Sales Funnel & Pipeline Tracker](screenshot.png)

## Workbook

- Weekly Activity: entries, rates and charts
- Funnel: stage counts and conversion, funnel chart

Blue text marks inputs, black text formulas and green text links to other sheets. Every result is a formula, so changing an input updates the whole workbook.

## Note

Activity figures are synthetic sample data.

The workbook is built by [`build_xlsx.py`](../sdr-sales-toolkit/build_xlsx.py) from [`data.py`](../sdr-sales-toolkit/data.py).
