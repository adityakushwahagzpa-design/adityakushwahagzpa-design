# SDR Sales Toolkit | Excel + live website

Six practice projects that copy the work of a Sales Development Representative selling a post-purchase logistics platform (ClickPost-style) to Indian D2C brands: finding the right accounts, reaching them, showing the value in rupees, qualifying them, tracking the pipeline and handling competitors.

**Live website (all six tools):** [SDR Sales Toolkit](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo)

| # | Project | Key finding | Live tab |
|:--|:--|:--|:--|
| 1 | **[D2C Prospect List & Ideal Customer Profile](../d2c-prospect-list-icp)** | ['ICP Criteria: category RTO bands, scoring weights (editable)', 'Prospect List: 30 brands, formulas for every score and tier, filter and status drop-down', 'Summary: accounts by tier and category, week 1 call list, chart'] | [Open](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#prospects) |
| 2 | **[Logistics SaaS Outbound Outreach Plan](../logistics-saas-outreach-plan)** | ['Sequence: day, channel, step, persona and objective for each touch', 'Templates: 5 emails and 3 LinkedIn messages', 'Call Script and Objection Handling', 'Activity Plan: touches and expected meetings (editable inputs)'] | [Open](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#outreach) |
| 3 | **[RTO Savings Calculator for D2C Brands](../rto-savings-calculator)** | ['Calculator: 9 yellow inputs with sources, results and headline (all formulas)', 'Sensitivity: annual saving in Rs lakh for 20 combinations'] | [Open](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#calculator) |
| 4 | **[Discovery Call Guide & BANT Lead Scoring](../discovery-lead-scoring-bant)** | ['Discovery Questions: 12 questions by BANT area', 'Scoring Rules: weights and cut-offs (editable)', 'Lead Scores: 25 leads with formulas, filter and summary'] | [Open](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#lead-scoring) |
| 5 | **[SDR Sales Funnel & Pipeline Tracker](../sdr-sales-funnel-tracker)** | ['Weekly Activity: entries, rates and charts', 'Funnel: stage counts and conversion, funnel chart'] | [Open](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#funnel) |
| 6 | **[Post-Purchase Logistics Competitor Comparison](../post-purchase-competitor-comparison)** | ['Comparison: 6 areas x 5 vendors', 'Fit Scores: weighted scores (editable)', 'Battlecard and Sources'] | [Open](https://claude.ai/artifact/C3TXN5kaEaJzobMxTSt4Qo#competitors) |

## Files

- [`data.py`](data.py): all inputs, with sources for market figures
- [`build_xlsx.py`](build_xlsx.py): builds the six Excel workbooks (`python build_xlsx.py OUTDIR`)
- [`build_site.py`](build_site.py): builds [`website.html`](website.html), the live toolkit page

Market figures come from public sources named in each workbook. Brand details are estimates; leads and funnel activity are sample data.
