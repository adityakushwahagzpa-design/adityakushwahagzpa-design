# Efficient Frontier Report

Data: daily adjusted prices, 21 Dec 2021 to 21 Dec 2026 (Yahoo Finance). Risk-free rate assumed at 6.5%.

## In-sample portfolios (full period)

|              |   return_pct |   volatility_pct |   sharpe |
|:-------------|-------------:|-----------------:|---------:|
| min_variance |        11.04 |            12.25 |     0.37 |
| max_sharpe   |        22.17 |            15.6  |     1    |
| equal_weight |         8.75 |            13.03 |     0.17 |

Average volatility of a single stock: **22.3%**. Volatility of an equal-weight mix of the same ten: **13.03%**.

## Weights (%)

|               |   Minimum variance |   Maximum Sharpe |   Equal weight |
|:--------------|-------------------:|-----------------:|---------------:|
| Reliance      |                4.1 |              0   |             10 |
| HDFC Bank     |               12.1 |              0   |             10 |
| Infosys       |                0   |              0   |             10 |
| TCS           |               11.4 |              0   |             10 |
| ITC           |               17.5 |              0   |             10 |
| HUL           |               13.8 |              0   |             10 |
| L&T           |                0   |              9.7 |             10 |
| Sun Pharma    |               21.6 |             46   |             10 |
| Maruti        |                7.2 |              0   |             10 |
| Bharti Airtel |               12.2 |             44.2 |             10 |

## Out-of-sample year (weights from earlier data, held from 11 Dec 2025)

|                  |   return_pct |   volatility_pct |   max_drawdown_pct |
|:-----------------|-------------:|-----------------:|-------------------:|
| Minimum variance |        -5.21 |            14.4  |             -22.16 |
| Maximum Sharpe   |        -2.08 |            15.45 |             -18.4  |
| Equal weight     |        -7.42 |            14.75 |             -23.33 |
| Nifty 50         |        -0.76 |            14.73 |             -15.56 |
