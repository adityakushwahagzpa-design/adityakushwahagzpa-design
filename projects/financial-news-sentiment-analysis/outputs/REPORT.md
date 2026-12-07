# News Sentiment Report

Generated 07 Dec 2026. 609 headlines for 10 companies, 08 Sep 2026 to 07 Dec 2026.

## Key Results

- **Headline mix:** 388 positive, 105 neutral, 116 negative.
- **Most positive coverage:** TCS (avg +0.43); **most negative:** TMPV (avg +0.06).
- **Same-day link:** correlation between daily sentiment and that day's return = **0.41** across 265 company-days.
- **Next-day link:** correlation with the following day's return = **0.16**.
- **Average return on positive-news days:** +0.72%; on negative-news days: -1.15%.

## Sentiment by Company

| Symbol     |   Headlines |   Avg_Sentiment |   Positive_pct |   Negative_pct |
|:-----------|------------:|----------------:|---------------:|---------------:|
| TCS        |          52 |           0.427 |         78.846 |         11.538 |
| RELIANCE   |          84 |           0.412 |         76.19  |         14.286 |
| ICICIBANK  |          66 |           0.321 |         74.242 |         12.121 |
| BHARTIARTL |          56 |           0.304 |         67.857 |          8.929 |
| SBIN       |          46 |           0.291 |         67.391 |         10.87  |
| HDFCBANK   |          82 |           0.257 |         64.634 |         20.732 |
| ADANIENT   |          54 |           0.238 |         51.852 |         12.963 |
| ITC        |          52 |           0.202 |         53.846 |         26.923 |
| INFY       |          65 |           0.116 |         47.692 |         40     |
| TMPV       |          52 |           0.06  |         48.077 |         30.769 |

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

| Symbol     | Date        | Headline                                                                                                                |   Sentiment |
|:-----------|:------------|:------------------------------------------------------------------------------------------------------------------------|------------:|
| TMPV       | 16 Nov 2026 | Tata Motors Passenger Vehicles shares crash over 9% after Rs 5,531 crore quarterly loss, Jaguar Land Rover cuts outlook |       -0.78 |
| INFY       | 26 Oct 2026 | Infosys stock falls after Q2 earnings miss, guidance cut, but pares loss to 1%; brokerages see margin...                |       -0.78 |
| HDFCBANK   | 19 Oct 2026 | HDFC Bank falls 1.5% post Q2 show; analysts say worst over; eyes on new CEO                                             |       -0.76 |
| BHARTIARTL | 28 Oct 2026 | Bharti Airtel pays ₹2.14 lakh penalty for verification violations                                                       |       -0.75 |
| TMPV       | 16 Nov 2026 | Tata Motors PV shares plunge 7%, top Nifty loser as weak JLR margins, guidance cut weigh on outlook                     |       -0.73 |

## Limitations

- Google News RSS returns only recent headlines (about 100 per search), so the sample is small.
- Headlines are often written after the price has moved, so a same-day link does not mean news caused the move.
- VADER is a general-purpose model; the finance word list improves it but it can still misread context.

_For learning purposes only. Not investment advice._