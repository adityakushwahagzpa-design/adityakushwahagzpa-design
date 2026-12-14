# Fama-French Three-Factor Report

Monthly data, 2004-02 to 2026-10. Factors: Kenneth French data library (latest month 2026-10). ETF prices: Yahoo Finance.

## Regressions (excess returns, % per month)

| ETF   | Style                          |   CAPM beta |   CAPM alpha (%/yr) |   CAPM R² |   FF3 market |   FF3 SMB |   t(SMB) |   FF3 HML |   t(HML) |   FF3 alpha (%/yr) |   t(alpha) |   FF3 R² |
|:------|:-------------------------------|------------:|--------------------:|----------:|-------------:|----------:|---------:|----------:|---------:|-------------------:|-----------:|---------:|
| SPY   | S&P 500 (large blend)          |        0.96 |                0.11 |      0.99 |         0.99 |     -0.14 |   -19.14 |      0.02 |     2.91 |              -0.21 |      -1.01 |     1    |
| IWM   | Russell 2000 (small blend)     |        1.19 |               -3.23 |      0.84 |         1.01 |      0.88 |    47.73 |      0.21 |    15.39 |              -1.03 |      -1.99 |     0.98 |
| IWD   | Russell 1000 Value             |        0.94 |               -1.04 |      0.89 |         0.92 |     -0.05 |    -1.91 |      0.37 |    20.54 |              -0.9  |      -1.32 |     0.96 |
| IWF   | Russell 1000 Growth            |        1.02 |                0.71 |      0.92 |         1.07 |     -0.11 |    -5.22 |     -0.32 |   -21.46 |               0.24 |       0.42 |     0.97 |
| IWN   | Russell 2000 Value             |        1.16 |               -3.19 |      0.77 |         0.96 |      0.82 |    37.43 |      0.53 |    32.42 |              -0.91 |      -1.47 |     0.98 |
| IWO   | Russell 2000 Growth            |        1.23 |               -3.4  |      0.84 |         1.06 |      0.93 |    34.8  |     -0.09 |    -4.6  |              -1.3  |      -1.73 |     0.97 |
| QQQ   | Nasdaq-100 (large tech growth) |        1.1  |                2.81 |      0.82 |         1.14 |     -0.02 |    -0.49 |     -0.44 |   -13.07 |               2.45 |       1.91 |     0.89 |
| RSP   | S&P 500 Equal Weight           |        1.05 |               -0.98 |      0.91 |         1.01 |      0.13 |     4.55 |      0.26 |    11.89 |              -0.49 |      -0.59 |     0.95 |

Average R²: CAPM **0.872**, three-factor **0.962**. Funds with a three-factor alpha significant at |t| > 2: **0 of 8**.

## Factor premia (annualised)

| Factor | 1990–2006 | 2007 onwards |
|:--|--:|--:|
| SMB (small minus big) | 0.96% | -0.95% |
| HML (value minus growth) | 5.2% | -1.74% |
