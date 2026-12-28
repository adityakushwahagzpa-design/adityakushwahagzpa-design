# Efficient Frontier Report

Data: daily adjusted prices, 28 Dec 2021 to 28 Dec 2026 (Yahoo Finance). Risk-free rate assumed at 6.5%.

## In-sample portfolios (full period)

|              |   return_pct |   volatility_pct |   sharpe |
|:-------------|-------------:|-----------------:|---------:|
| min_variance |        10.22 |            12.27 |     0.3  |
| max_sharpe   |        21.14 |            15.61 |     0.94 |
| equal_weight |         7.87 |            13.04 |     0.11 |

Average volatility of a single stock: **22.31%**. Volatility of an equal-weight mix of the same ten: **13.04%**.

## Weights (%)

|               |   Minimum variance |   Maximum Sharpe |   Equal weight |
|:--------------|-------------------:|-----------------:|---------------:|
| Reliance      |                4.3 |              0   |             10 |
| HDFC Bank     |               12.1 |              0   |             10 |
| Infosys       |                0   |              0   |             10 |
| TCS           |               11.4 |              0   |             10 |
| ITC           |               17.4 |              0   |             10 |
| HUL           |               13.6 |              0   |             10 |
| L&T           |                0   |              8.8 |             10 |
| Sun Pharma    |               21.8 |             46.7 |             10 |
| Maruti        |                7.2 |              0   |             10 |
| Bharti Airtel |               12.1 |             44.5 |             10 |

## Out-of-sample year (weights from earlier data, held from 17 Dec 2025)

|                  |   return_pct |   volatility_pct |   max_drawdown_pct |
|:-----------------|-------------:|-----------------:|-------------------:|
| Minimum variance |        -6.76 |            14.49 |             -22.1  |
| Maximum Sharpe   |        -5.36 |            15.63 |             -18.79 |
| Equal weight     |        -9.46 |            14.83 |             -23.33 |
| Nifty 50         |        -1.82 |            14.74 |             -15.56 |
