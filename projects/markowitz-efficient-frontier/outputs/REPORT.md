# Efficient Frontier Report

Data: daily adjusted prices, 14 Dec 2021 to 11 Dec 2026 (Yahoo Finance). Risk-free rate assumed at 6.5%.

## In-sample portfolios (full period)

|              |   return_pct |   volatility_pct |   sharpe |
|:-------------|-------------:|-----------------:|---------:|
| min_variance |        10.35 |            12.29 |     0.31 |
| max_sharpe   |        21.08 |            15.69 |     0.93 |
| equal_weight |         8.5  |            13.06 |     0.15 |

Average volatility of a single stock: **22.32%**. Volatility of an equal-weight mix of the same ten: **13.06%**.

## Weights (%)

|               |   Minimum variance |   Maximum Sharpe |   Equal weight |
|:--------------|-------------------:|-----------------:|---------------:|
| Reliance      |                4   |              0   |             10 |
| HDFC Bank     |               12   |              0   |             10 |
| Infosys       |                0   |              0   |             10 |
| TCS           |               11.6 |              0   |             10 |
| ITC           |               17.4 |              0   |             10 |
| HUL           |               13.8 |              0   |             10 |
| L&T           |                0   |              9.1 |             10 |
| Sun Pharma    |               22   |             43.8 |             10 |
| Maruti        |                7.2 |              0   |             10 |
| Bharti Airtel |               11.9 |             47.1 |             10 |

## Out-of-sample year (weights from earlier data, held from 03 Dec 2025)

|                  |   return_pct |   volatility_pct |   max_drawdown_pct |
|:-----------------|-------------:|-----------------:|-------------------:|
| Minimum variance |        -7.09 |            14.38 |             -22.54 |
| Maximum Sharpe   |        -3.47 |            15.22 |             -16.46 |
| Equal weight     |        -7.74 |            14.74 |             -23.33 |
| Nifty 50         |        -0.42 |            14.74 |             -15.56 |
