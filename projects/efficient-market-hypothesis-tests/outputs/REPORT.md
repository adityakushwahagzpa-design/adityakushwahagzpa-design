# Market Efficiency Report: Nifty 50

Data: daily closes, 17 Sep 2007 to 30 Nov 2026 (4,709 returns, Yahoo Finance).

## 1. Autocorrelation

Lag-1 autocorrelation **0.0367**; 95% band for a random walk ±0.0286. Lags outside the band: [1, 6, 7].
Ljung-Box Q(10) = 37.96, p = 0.0000.

## 2. Variance ratios

|        |   Variance ratio |   z (robust) |   p-value |
|:-------|-----------------:|-------------:|----------:|
| q = 2  |           1.0368 |       1.3076 |    0.191  |
| q = 5  |           1.0233 |       0.3579 |    0.7204 |
| q = 10 |           1.0067 |       0.0665 |    0.947  |
| q = 20 |           1.0722 |       0.4975 |    0.6188 |

## 3. Runs test

Observed runs 2,205 vs 2,345.0 expected; z = -4.10, p = 0.0000.

## 4. Sub-periods

| Period    |   Lag-1 autocorr |   Ljung-Box p |   VR(5) |   VR(5) p |   Runs test p |
|:----------|-----------------:|--------------:|--------:|----------:|--------------:|
| 2007–2014 |           0.0748 |        0.0031 |  1.0365 |    0.6796 |        0.3873 |
| 2014–2020 |          -0.03   |        0      |  1.0151 |    0.9193 |        0.0294 |
| 2020–2026 |          -0.0011 |        0.5738 |  1.0035 |    0.963  |        0.0001 |

## 5. Trading rule (after 0.10% per trade, 24 switches)

|                     |   CAGR % |   Volatility % |   Sharpe (rf=0) |   Max drawdown % |
|:--------------------|---------:|---------------:|----------------:|-----------------:|
| Buy and hold        |    11.01 |          19.52 |            0.63 |           -45.37 |
| 50/200 MA crossover |     4.93 |          12.7  |            0.44 |           -42.21 |
