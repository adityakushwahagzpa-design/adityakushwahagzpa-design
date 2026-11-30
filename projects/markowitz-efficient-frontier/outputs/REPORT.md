# Efficient Frontier Report

Data: daily adjusted prices, 30 Nov 2021 to 30 Nov 2026 (Yahoo Finance). Risk-free rate assumed at 6.5%.

## In-sample portfolios (full period)

|              |   return_pct |   volatility_pct |   sharpe |
|:-------------|-------------:|-----------------:|---------:|
| min_variance |        10.71 |            12.35 |     0.34 |
| max_sharpe   |        21.33 |            15.53 |     0.95 |
| equal_weight |         9.07 |            13.11 |     0.2  |

Average volatility of a single stock: **22.33%**. Volatility of an equal-weight mix of the same ten: **13.11%**.

## Weights (%)

|               |   Minimum variance |   Maximum Sharpe |   Equal weight |
|:--------------|-------------------:|-----------------:|---------------:|
| Reliance      |                3.8 |              0   |             10 |
| HDFC Bank     |               12.2 |              0   |             10 |
| Infosys       |                0   |              0   |             10 |
| TCS           |               12   |              0   |             10 |
| ITC           |               17.1 |              0   |             10 |
| HUL           |               13.9 |              0   |             10 |
| L&T           |                0   |             12.6 |             10 |
| Sun Pharma    |               22.1 |             43.2 |             10 |
| Maruti        |                6.9 |              0.3 |             10 |
| Bharti Airtel |               12   |             43.9 |             10 |

## Out-of-sample year (weights from earlier data, held from 20 Nov 2025)

|                  |   return_pct |   volatility_pct |   max_drawdown_pct |
|:-----------------|-------------:|-----------------:|-------------------:|
| Minimum variance |        -6.02 |            14.21 |             -22.57 |
| Maximum Sharpe   |        -1.2  |            14.81 |             -16.99 |
| Equal weight     |        -6.06 |            14.57 |             -23.33 |
| Nifty 50         |         0.38 |            14.69 |             -15.56 |
