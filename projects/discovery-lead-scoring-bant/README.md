# Discovery Call Guide & BANT Lead Scoring | Excel

A discovery call guide and a lead scoring sheet that decides whether a lead goes to the Account Executive, gets nurtured or is disqualified.

Part of a six-project **SDR sales toolkit** built for a Sales Development Representative role in B2B SaaS (post-purchase logistics for Indian D2C brands).

**Live website:** [SDR Sales Toolkit: Discovery Call Guide & BANT Lead Scoring](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#lead-scoring) · **Workbook:** [Discovery_Lead_Scoring_BANT.xlsx](Discovery_Lead_Scoring_BANT.xlsx) · **All six projects:** [sdr-sales-toolkit](https://github.com/adityakushwahagzpa-design/adityakushwahagzpa-design/tree/main/projects/sdr-sales-toolkit)

| | |
|:--|:--|
| **What was analysed** | 25 fictional sample leads (Indian D2C brands across 10 categories) with discovery notes, scored 0-5 on Budget, Authority, Need and Timing. |
| **What was done** | 12 discovery questions mapped to BANT (need first, budget last); a 0-5 scoring guide for each criterion; weighted score out of 100 (Budget 25%, Authority 25%, Need 30%, Timing 20%); decision rules (70+ SQL, 50-69 nurture, below 50 disqualify) as editable cut-offs. |
| **Key finding** | 11 of 25 leads (44%) qualify as SQLs for an AE demo, 12 go to nurture and 2 are disqualified. Fashion brand I qualifies (76.0) on need and timing although only a manager was reached, so its handover should include finding the decision-maker. |

![Discovery Call Guide & BANT Lead Scoring](screenshot.png)

## Workbook

- Discovery Questions: 12 questions by BANT area
- Scoring Rules: weights and cut-offs (editable)
- Lead Scores: 25 leads with formulas, filter and summary

Blue text marks inputs, black text formulas and green text links to other sheets. Every result is a formula, so changing an input updates the whole workbook.

## Note

All leads and notes are fictional samples.

The workbook is built by [`build_xlsx.py`](../sdr-sales-toolkit/build_xlsx.py) from [`data.py`](../sdr-sales-toolkit/data.py).
