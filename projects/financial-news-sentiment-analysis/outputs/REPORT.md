# News Sentiment Report

Generated 28 Dec 2026. 799 headlines for 10 companies, 29 Sep 2026 to 28 Dec 2026.

## Key Results

- **Headline mix:** 496 positive, 143 neutral, 160 negative.
- **Most positive coverage:** RELIANCE (avg +0.37); **most negative:** TMPV (avg +0.02).
- **Same-day link:** correlation between daily sentiment and that day's return = **0.35** across 309 company-days.
- **Next-day link:** correlation with the following day's return = **0.16**.
- **Average return on positive-news days:** +0.56%; on negative-news days: -1.19%.

## Sentiment by Company

| Symbol     |   Headlines |   Avg_Sentiment |   Positive_pct |   Negative_pct |
|:-----------|------------:|----------------:|---------------:|---------------:|
| RELIANCE   |          94 |           0.367 |         76.596 |         13.83  |
| ICICIBANK  |          86 |           0.339 |         69.767 |          8.14  |
| TCS        |          77 |           0.327 |         74.026 |         12.987 |
| HDFCBANK   |          91 |           0.29  |         68.132 |         18.681 |
| BHARTIARTL |          77 |           0.288 |         64.935 |         12.987 |
| SBIN       |          68 |           0.269 |         63.235 |         17.647 |
| ITC        |          71 |           0.237 |         69.014 |         21.127 |
| INFY       |          95 |           0.145 |         52.632 |         35.789 |
| ADANIENT   |          73 |           0.076 |         34.247 |         24.658 |
| TMPV       |          67 |           0.018 |         41.791 |         35.821 |

![By company](chart_sentiment_by_company.png)

![Sentiment vs return](chart_sentiment_vs_return.png)

## Most Positive Headlines

| Symbol     | Date        | Headline                                                                                                                 |   Sentiment |
|:-----------|:------------|:-------------------------------------------------------------------------------------------------------------------------|------------:|
| HDFCBANK   | 22 Dec 2026 | HDFC Bank Bonus Shares: Check Bonus History, Ratio Announcement, Record Record & Bonus Date                              |        0.94 |
| SBIN       | 12 Nov 2026 | SBI shares gain 1%, among top Nifty gainers, as brokerages bullish on loan growth, profitability outlook                 |        0.93 |
| BHARTIARTL | 06 Nov 2026 | Airtel shares rally 3% after Q2 profit jumps 31%; 4 brokerages bullish on telecom major, check share price...            |        0.93 |
| ITC        | 04 Nov 2026 | ITC shares jump 3%, top Nifty gainer today; strong FMCG growth offsets cigarette business concerns                       |        0.93 |
| RELIANCE   | 02 Nov 2026 | Reliance Industries shares flying! Massive Monday jump for RIL stock - 6% surge strong Q2 results / Book profit or wait? |        0.92 |

## Most Negative Headlines

| Symbol   | Date        | Headline                                                                                                                |   Sentiment |
|:---------|:------------|:------------------------------------------------------------------------------------------------------------------------|------------:|
| INFY     | 23 Oct 2026 | Infosys Plunges 10% in One Minute, Then Snaps Back: Inside the 10:38 AM Flash Crash                                     |       -0.83 |
| RELIANCE | 26 Dec 2026 | Worst Nifty losers of 2026: Infosys, HDFC Bank, 8 others that dragged the benchmark lower. See full list                |       -0.8  |
| TMPV     | 26 Dec 2026 | Worst Nifty losers of 2026: Infosys, HDFC Bank, 8 others that dragged the benchmark lower. See full list                |       -0.8  |
| TMPV     | 16 Nov 2026 | Tata Motors Passenger Vehicles shares crash over 9% after Rs 5,531 crore quarterly loss, Jaguar Land Rover cuts outlook |       -0.78 |
| INFY     | 26 Oct 2026 | Infosys stock falls after Q2 earnings miss, guidance cut, but pares loss to 1%; brokerages see margin...                |       -0.78 |

## Limitations

- Google News RSS returns only recent headlines (about 100 per search), so the sample is small.
- Headlines are often written after the price has moved, so a same-day link does not mean news caused the move.
- VADER is a general-purpose model; the finance word list improves it but it can still misread context.

_For learning purposes only. Not investment advice._