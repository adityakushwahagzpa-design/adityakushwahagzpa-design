# News Sentiment Report

Generated 14 Dec 2026. 677 headlines for 10 companies, 15 Sep 2026 to 14 Dec 2026.

## Key Results

- **Headline mix:** 449 positive, 110 neutral, 118 negative.
- **Most positive coverage:** BHARTIARTL (avg +0.40); **most negative:** TMPV (avg +0.04).
- **Same-day link:** correlation between daily sentiment and that day's return = **0.37** across 285 company-days.
- **Next-day link:** correlation with the following day's return = **0.14**.
- **Average return on positive-news days:** +0.66%; on negative-news days: -1.30%.

## Sentiment by Company

| Symbol     |   Headlines |   Avg_Sentiment |   Positive_pct |   Negative_pct |
|:-----------|------------:|----------------:|---------------:|---------------:|
| BHARTIARTL |          65 |           0.399 |         80     |          3.077 |
| TCS        |          72 |           0.37  |         77.778 |         13.889 |
| ICICIBANK  |          65 |           0.35  |         72.308 |          7.692 |
| SBIN       |          43 |           0.349 |         69.767 |         11.628 |
| RELIANCE   |          88 |           0.338 |         71.591 |         18.182 |
| HDFCBANK   |          90 |           0.293 |         67.778 |         16.667 |
| ITC        |          54 |           0.261 |         66.667 |         20.37  |
| INFY       |          86 |           0.185 |         58.14  |         32.558 |
| ADANIENT   |          69 |           0.167 |         44.928 |         18.841 |
| TMPV       |          45 |           0.044 |         51.111 |         28.889 |

![By company](chart_sentiment_by_company.png)

![Sentiment vs return](chart_sentiment_vs_return.png)

## Most Positive Headlines

| Symbol     | Date        | Headline                                                                                                                 |   Sentiment |
|:-----------|:------------|:-------------------------------------------------------------------------------------------------------------------------|------------:|
| SBIN       | 12 Nov 2026 | SBI shares gain 1%, among top Nifty gainers, as brokerages bullish on loan growth, profitability outlook                 |        0.93 |
| BHARTIARTL | 06 Nov 2026 | Airtel shares rally 3% after Q2 profit jumps 31%; 4 brokerages bullish on telecom major, check share price...            |        0.93 |
| ITC        | 03 Nov 2026 | ITC shares jump 3%, top Nifty gainer today; strong FMCG growth offsets cigarette business concerns                       |        0.93 |
| TCS        | 09 Oct 2026 | TCS shares jump over 5% after Q2 results; IT stocks rally, shrug off US visa curbs on AI, growth optimism                |        0.92 |
| RELIANCE   | 02 Nov 2026 | Reliance Industries shares flying! Massive Monday jump for RIL stock - 6% surge strong Q2 results / Book profit or wait? |        0.92 |

## Most Negative Headlines

| Symbol   | Date        | Headline                                                                                                                |   Sentiment |
|:---------|:------------|:------------------------------------------------------------------------------------------------------------------------|------------:|
| TMPV     | 16 Nov 2026 | Tata Motors Passenger Vehicles shares crash over 9% after Rs 5,531 crore quarterly loss, Jaguar Land Rover cuts outlook |       -0.78 |
| INFY     | 26 Oct 2026 | Infosys stock falls after Q2 earnings miss, guidance cut, but pares loss to 1%; brokerages see margin...                |       -0.78 |
| INFY     | 29 Sep 2026 | Infosys, Wipro shares crash to 6-year lows as IT sell-off gathers pace; what is weighing on the sector?                 |       -0.76 |
| TMPV     | 15 Nov 2026 | India's Tata Motors PV falls on JLR outlook cut, weak Chinese demand                                                    |       -0.76 |
| TMPV     | 16 Nov 2026 | Tata Motors PV Shares Crash 9% on Q2 Loss, JLR Outlook                                                                  |       -0.68 |

## Limitations

- Google News RSS returns only recent headlines (about 100 per search), so the sample is small.
- Headlines are often written after the price has moved, so a same-day link does not mean news caused the move.
- VADER is a general-purpose model; the finance word list improves it but it can still misread context.

_For learning purposes only. Not investment advice._