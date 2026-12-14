# Market Efficiency Report: Nifty 50

Data: daily closes, 17 Sep 2007 to 11 Dec 2026 (4,718 returns, Yahoo Finance).

## 1. Autocorrelation

Lag-1 autocorrelation **0.0364**; 95% band for a random walk ±0.0285. Lags outside the band: [1, 6, 7].
Ljung-Box Q(10) = 37.89, p = 0.0000.

## 2. Variance ratios

|        |   Variance ratio |   z (robust) |   p-value |
|:-------|-----------------:|-------------:|----------:|
| q = 2  |           1.0367 |       1.308  |    0.1909 |
| q = 5  |           1.0229 |       0.3529 |    0.7242 |
| q = 10 |           1.0063 |       0.0627 |    0.95   |
| q = 20 |           1.0736 |       0.5076 |    0.6118 |

## 3. Runs test

Observed runs 2,209 vs 2,349.4 expected; z = -4.11, p = 0.0000.

## 4. Sub-periods

| Period    |   Lag-1 autocorr |   Ljung-Box p |   VR(5) |   VR(5) p |   Runs test p |
|:----------|-----------------:|--------------:|--------:|----------:|--------------:|
| 2007–2014 |           0.0748 |        0.003  |  1.0361 |    0.6827 |        0.3758 |
| 2014–2020 |          -0.0301 |        0      |  1.0147 |    0.9213 |        0.0265 |
| 2020–2026 |           0.0003 |        0.5127 |  1.0049 |    0.949  |        0.0001 |

## 5. Trading rule (after 0.10% per trade, 25 switches)

|                     |   CAGR % |   Volatility % |   Sharpe (rf=0) |   Max drawdown % |
|:--------------------|---------:|---------------:|----------------:|-----------------:|
| Buy and hold        |    10.94 |          19.5  |            0.63 |           -45.37 |
| 50/200 MA crossover |     4.91 |          12.69 |            0.44 |           -42.21 |
