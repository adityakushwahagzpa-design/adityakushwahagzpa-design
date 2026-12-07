# Efficient Frontier Report

Data: daily adjusted prices, 07 Dec 2021 to 07 Dec 2026 (Yahoo Finance). Risk-free rate assumed at 6.5%.

## In-sample portfolios (full period)

|              |   return_pct |   volatility_pct |   sharpe |
|:-------------|-------------:|-----------------:|---------:|
| min_variance |        10.59 |            12.31 |     0.33 |
| max_sharpe   |        21.19 |            15.63 |     0.94 |
| equal_weight |         8.91 |            13.08 |     0.18 |

Average volatility of a single stock: **22.33%**. Volatility of an equal-weight mix of the same ten: **13.08%**.

## Weights (%)

|               |   Minimum variance |   Maximum Sharpe |   Equal weight |
|:--------------|-------------------:|-----------------:|---------------:|
| Reliance      |                4   |              0   |             10 |
| HDFC Bank     |               12.1 |              0   |             10 |
| Infosys       |                0   |              0   |             10 |
| TCS           |               11.7 |              0   |             10 |
| ITC           |               17   |              0   |             10 |
| HUL           |               14   |              0   |             10 |
| L&T           |                0   |             10.9 |             10 |
| Sun Pharma    |               22.1 |             43.3 |             10 |
| Maruti        |                7.1 |              0   |             10 |
| Bharti Airtel |               11.9 |             45.8 |             10 |

## Out-of-sample year (weights from earlier data, held from 27 Nov 2025)

|                  |   return_pct |   volatility_pct |   max_drawdown_pct |
|:-----------------|-------------:|-----------------:|-------------------:|
| Minimum variance |        -7.01 |            14.36 |             -22.51 |
| Maximum Sharpe   |        -4    |            15.06 |             -16.68 |
| Equal weight     |        -7.43 |            14.71 |             -23.33 |
| Nifty 50         |        -1.08 |            14.7  |             -15.56 |
