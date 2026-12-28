# Market Efficiency Report: Nifty 50

Data: daily closes, 17 Sep 2007 to 28 Dec 2026 (4,728 returns, Yahoo Finance).

## 1. Autocorrelation

Lag-1 autocorrelation **0.0364**; 95% band for a random walk ±0.0285. Lags outside the band: [1, 6, 7, 10].
Ljung-Box Q(10) = 37.90, p = 0.0000.

## 2. Variance ratios

|        |   Variance ratio |   z (robust) |   p-value |
|:-------|-----------------:|-------------:|----------:|
| q = 2  |           1.0367 |       1.3072 |    0.1912 |
| q = 5  |           1.0229 |       0.3531 |    0.724  |
| q = 10 |           1.0062 |       0.062  |    0.9505 |
| q = 20 |           1.0734 |       0.506  |    0.6129 |

## 3. Runs test

Observed runs 2,215 vs 2,354.6 expected; z = -4.08, p = 0.0000.

## 4. Sub-periods

| Period    |   Lag-1 autocorr |   Ljung-Box p |   VR(5) |   VR(5) p |   Runs test p |
|:----------|-----------------:|--------------:|--------:|----------:|--------------:|
| 2007–2014 |           0.0746 |        0.0031 |  1.0361 |    0.6828 |        0.3777 |
| 2014–2020 |          -0.0316 |        0      |  1.0129 |    0.9305 |        0.0252 |
| 2020–2026 |          -0.0001 |        0.494  |  1.006  |    0.9377 |        0.0001 |

## 5. Trading rule (after 0.10% per trade, 25 switches)

|                     |   CAGR % |   Volatility % |   Sharpe (rf=0) |   Max drawdown % |
|:--------------------|---------:|---------------:|----------------:|-----------------:|
| Buy and hold        |    10.78 |          19.49 |            0.62 |           -45.37 |
| 50/200 MA crossover |     4.78 |          12.68 |            0.43 |           -42.21 |
