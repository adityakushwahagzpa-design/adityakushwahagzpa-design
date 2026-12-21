# Market Efficiency Report: Nifty 50

Data: daily closes, 17 Sep 2007 to 21 Dec 2026 (4,724 returns, Yahoo Finance).

## 1. Autocorrelation

Lag-1 autocorrelation **0.0364**; 95% band for a random walk ±0.0285. Lags outside the band: [1, 6, 7].
Ljung-Box Q(10) = 37.94, p = 0.0000.

## 2. Variance ratios

|        |   Variance ratio |   z (robust) |   p-value |
|:-------|-----------------:|-------------:|----------:|
| q = 2  |           1.0367 |       1.3083 |    0.1908 |
| q = 5  |           1.0229 |       0.3522 |    0.7247 |
| q = 10 |           1.0062 |       0.0614 |    0.9511 |
| q = 20 |           1.0735 |       0.5066 |    0.6124 |

## 3. Runs test

Observed runs 2,212 vs 2,352.6 expected; z = -4.11, p = 0.0000.

## 4. Sub-periods

| Period    |   Lag-1 autocorr |   Ljung-Box p |   VR(5) |   VR(5) p |   Runs test p |
|:----------|-----------------:|--------------:|--------:|----------:|--------------:|
| 2007–2014 |           0.0745 |        0.0031 |  1.0359 |    0.6843 |        0.4039 |
| 2014–2020 |          -0.0316 |        0      |  1.012  |    0.9354 |        0.0266 |
| 2020–2026 |           0.0003 |        0.4908 |  1.0053 |    0.9449 |        0.0001 |

## 5. Trading rule (after 0.10% per trade, 25 switches)

|                     |   CAGR % |   Volatility % |   Sharpe (rf=0) |   Max drawdown % |
|:--------------------|---------:|---------------:|----------------:|-----------------:|
| Buy and hold        |    10.84 |          19.49 |            0.63 |           -45.37 |
| 50/200 MA crossover |     4.82 |          12.68 |            0.43 |           -42.21 |
