# News Sentiment Report

Generated 30 Nov 2026. 349 headlines for 10 companies, 01 Sep 2026 to 30 Nov 2026.

## Key Results

- **Headline mix:** 216 positive, 70 neutral, 63 negative.
- **Most positive coverage:** RELIANCE (avg +0.44); **most negative:** TCS (avg +0.03).
- **Same-day link:** correlation between daily sentiment and that day's return = **0.44** across 145 company-days.
- **Next-day link:** correlation with the following day's return = **0.07**.
- **Average return on positive-news days:** +0.73%; on negative-news days: -1.26%.

## Sentiment by Company

| Symbol     |   Headlines |   Avg_Sentiment |   Positive_pct |   Negative_pct |
|:-----------|------------:|----------------:|---------------:|---------------:|
| RELIANCE   |          87 |           0.436 |         73.563 |         13.793 |
| HDFCBANK   |          24 |           0.39  |         87.5   |          4.167 |
| SBIN       |          53 |           0.371 |         75.472 |          3.774 |
| BHARTIARTL |          12 |           0.336 |         83.333 |          0     |
| ADANIENT   |          11 |           0.265 |         54.545 |          9.091 |
| ICICIBANK  |          18 |           0.235 |         66.667 |         11.111 |
| TMPV       |          22 |           0.118 |         36.364 |         13.636 |
| INFY       |          76 |           0.087 |         47.368 |         36.842 |
| ITC        |          33 |           0.064 |         48.485 |         33.333 |
| TCS        |          13 |           0.027 |         23.077 |         23.077 |

![By company](chart_sentiment_by_company.png)

![Sentiment vs return](chart_sentiment_vs_return.png)

## Most Positive Headlines

| Symbol   | Date        | Headline                                                                                                                 |   Sentiment |
|:---------|:------------|:-------------------------------------------------------------------------------------------------------------------------|------------:|
| SBIN     | 12 Nov 2026 | SBI shares gain 1%, among top Nifty gainers, as brokerages bullish on loan growth, profitability outlook                 |        0.93 |
| RELIANCE | 02 Nov 2026 | Reliance Industries shares flying! Massive Monday jump for RIL stock - 6% surge strong Q2 results / Book profit or wait? |        0.92 |
| SBIN     | 04 Nov 2026 | SBI shares: Strong NII, improving margins drive analysts' optimism after Q2                                              |        0.9  |
| RELIANCE | 02 Nov 2026 | Reliance Industries m-cap tops Rs 17.5 lakh crore, shares surge nearly 12% after Q2 results; biggest gain in 6 yrs       |        0.89 |
| HDFCBANK | 08 Nov 2026 | HDFC Bank shares jump 2%, rally 12% in a month: Is leadership reset reviving investor confidence?                        |        0.89 |

## Most Negative Headlines

| Symbol   | Date        | Headline                                                                                                        |   Sentiment |
|:---------|:------------|:----------------------------------------------------------------------------------------------------------------|------------:|
| INFY     | 26 Oct 2026 | Infosys stock falls after Q2 earnings miss, guidance cut, but pares loss to 1%; brokerages see margin pressure  |       -0.86 |
| INFY     | 23 Oct 2026 | Infosys Plunges 10% in One Minute, Then Snaps Back: Inside the 10:38 AM Flash Crash                             |       -0.83 |
| INFY     | 26 Oct 2026 | Buy or sell Infosys stock after Q2 earnings miss, guidance cut? UBS sees 23% upside, HSBC flags margin pressure |       -0.7  |
| INFY     | 09 Sep 2026 | IT Stocks Fall Sharply As Nifty IT Drops Nearly 4%; Coforge, Infosys, TCS Among Losers                          |       -0.69 |
| INFY     | 23 Oct 2026 | Infosys shares fall as revenue misses estimates and guidance disappoints                                        |       -0.66 |

## Limitations

- Google News RSS returns only recent headlines (about 100 per search), so the sample is small.
- Headlines are often written after the price has moved, so a same-day link does not mean news caused the move.
- VADER is a general-purpose model; the finance word list improves it but it can still misread context.

_For learning purposes only. Not investment advice._