# Market Efficiency Report: Nifty 50

Data: daily closes, 17 Sep 2007 to 07 Dec 2026 (4,714 returns, Yahoo Finance).

## 1. Autocorrelation

Lag-1 autocorrelation **0.0365**; 95% band for a random walk ±0.0285. Lags outside the band: [1, 6, 7].
Ljung-Box Q(10) = 37.97, p = 0.0000.

## 2. Variance ratios

|        |   Variance ratio |   z (robust) |   p-value |
|:-------|-----------------:|-------------:|----------:|
| q = 2  |           1.0368 |       1.3113 |    0.1898 |
| q = 5  |           1.0231 |       0.3554 |    0.7223 |
| q = 10 |           1.0064 |       0.064  |    0.949  |
| q = 20 |           1.0737 |       0.5081 |    0.6114 |

## 3. Runs test

Observed runs 2,207 vs 2,347.6 expected; z = -4.11, p = 0.0000.

## 4. Sub-periods

| Period    |   Lag-1 autocorr |   Ljung-Box p |   VR(5) |   VR(5) p |   Runs test p |
|:----------|-----------------:|--------------:|--------:|----------:|--------------:|
| 2007–2014 |           0.0747 |        0.0031 |  1.036  |    0.6831 |        0.3888 |
| 2014–2020 |          -0.0312 |        0      |  1.0145 |    0.9225 |        0.0324 |
| 2020–2026 |          -0.0011 |        0.5291 |  1.0037 |    0.9609 |        0.0001 |

## 5. Trading rule (after 0.10% per trade, 24 switches)

|                     |   CAGR % |   Volatility % |   Sharpe (rf=0) |   Max drawdown % |
|:--------------------|---------:|---------------:|----------------:|-----------------:|
| Buy and hold        |    10.95 |          19.51 |            0.63 |           -45.37 |
| 50/200 MA crossover |     4.92 |          12.69 |            0.44 |           -42.21 |
