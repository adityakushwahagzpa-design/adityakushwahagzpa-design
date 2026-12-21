# News Sentiment Report

Generated 21 Dec 2026. 843 headlines for 10 companies, 22 Sep 2026 to 21 Dec 2026.

## Key Results

- **Headline mix:** 505 positive, 175 neutral, 163 negative.
- **Most positive coverage:** ICICIBANK (avg +0.34); **most negative:** TMPV (avg +0.02).
- **Same-day link:** correlation between daily sentiment and that day's return = **0.35** across 308 company-days.
- **Next-day link:** correlation with the following day's return = **0.14**.
- **Average return on positive-news days:** +0.58%; on negative-news days: -1.20%.

## Sentiment by Company

| Symbol     |   Headlines |   Avg_Sentiment |   Positive_pct |   Negative_pct |
|:-----------|------------:|----------------:|---------------:|---------------:|
| ICICIBANK  |          88 |           0.344 |         70.455 |          5.682 |
| RELIANCE   |          94 |           0.33  |         71.277 |         17.021 |
| TCS        |          83 |           0.328 |         72.289 |         13.253 |
| HDFCBANK   |          92 |           0.308 |         66.304 |         14.13  |
| SBIN       |          68 |           0.271 |         58.824 |         14.706 |
| BHARTIARTL |          83 |           0.241 |         61.446 |         13.253 |
| INFY       |          96 |           0.22  |         58.333 |         31.25  |
| ITC        |          76 |           0.198 |         63.158 |         23.684 |
| ADANIENT   |          88 |           0.057 |         34.091 |         30.682 |
| TMPV       |          75 |           0.018 |         40     |         29.333 |

![By company](chart_sentiment_by_company.png)

![Sentiment vs return](chart_sentiment_vs_return.png)

## Most Positive Headlines

| Symbol     | Date        | Headline                                                                                                                 |   Sentiment |
|:-----------|:------------|:-------------------------------------------------------------------------------------------------------------------------|------------:|
| HDFCBANK   | 19 Dec 2026 | HDFC Bank Bonus Shares: Check Bonus History, Ratio Announcement, Record Record & Bonus Date                              |        0.94 |
| SBIN       | 11 Nov 2026 | SBI shares gain 1%, among top Nifty gainers, as brokerages bullish on loan growth, profitability outlook                 |        0.93 |
| BHARTIARTL | 06 Nov 2026 | Airtel shares rally 3% after Q2 profit jumps 31%; 4 brokerages bullish on telecom major, check share price...            |        0.93 |
| ITC        | 04 Nov 2026 | ITC shares jump 3%, top Nifty gainer today; strong FMCG growth offsets cigarette business concerns                       |        0.93 |
| RELIANCE   | 02 Nov 2026 | Reliance Industries shares flying! Massive Monday jump for RIL stock - 6% surge strong Q2 results / Book profit or wait? |        0.92 |

## Most Negative Headlines

| Symbol     | Date        | Headline                                                                                                                |   Sentiment |
|:-----------|:------------|:------------------------------------------------------------------------------------------------------------------------|------------:|
| BHARTIARTL | 21 Dec 2026 | F&O ban list 21 December 2026: Stocks in ban and MWPL watchlist, Bharti Airtel at 934.34%                               |       -0.8  |
| BHARTIARTL | 07 Dec 2026 | F&O ban list 08 December 2026: Stocks in ban and MWPL watchlist, Bharti Airtel at 934.11%                               |       -0.8  |
| TMPV       | 16 Nov 2026 | Tata Motors Passenger Vehicles shares crash over 9% after Rs 5,531 crore quarterly loss, Jaguar Land Rover cuts outlook |       -0.78 |
| INFY       | 26 Oct 2026 | Infosys stock falls after Q2 earnings miss, guidance cut, but pares loss to 1%; brokerages see margin...                |       -0.78 |
| HDFCBANK   | 19 Oct 2026 | HDFC Bank falls 1.5% post Q2 show; analysts say worst over; eyes on new CEO                                             |       -0.76 |

## Limitations

- Google News RSS returns only recent headlines (about 100 per search), so the sample is small.
- Headlines are often written after the price has moved, so a same-day link does not mean news caused the move.
- VADER is a general-purpose model; the finance word list improves it but it can still misread context.

_For learning purposes only. Not investment advice._