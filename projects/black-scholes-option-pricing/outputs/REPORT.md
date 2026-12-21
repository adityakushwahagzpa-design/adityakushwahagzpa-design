# Black-Scholes Report: Nifty 50 options

As of 21 Dec 2026: Nifty 50 at **25,562.55**, strike 25,550 (30 days), 1-year historical volatility **14.73%**.
Assumed risk-free rate 6.5% and dividend yield 1.2%.

## Prices and Greeks

|               |     Call |      Put |
|:--------------|---------:|---------:|
| price         | 493.732  | 370.245  |
| delta         |   0.5535 |  -0.4455 |
| gamma         |   0.0004 |   0.0004 |
| vega_per_1pct |  28.9394 |  28.9394 |
| theta_per_day |  -9.0713 |  -5.3851 |
| rho_per_1pct  |  11.2235 |  -9.6646 |

## Checks

| Check | Result |
|:--|:--|
| Put-call parity gap | 1.82e-12 points |
| Binomial tree, 1,000 steps | 493.7517 (error +0.0201) |
| Monte Carlo, 500,000 paths | 493.0247 ± 1.9007 |
| Implied volatility recovered | 14.7302% (input 14.7302%) |

## Are returns normal? (492 daily returns)

Skewness 0.119, excess kurtosis 2.133, Jarque-Bera 94.5 (p = 3.06e-21).
Days beyond ±3 standard deviations: **5**, against **1.3** expected under a normal distribution.

## Strike ladder

|   Strike |    Call |     Put |   Call delta |   Gamma |
|---------:|--------:|--------:|-------------:|--------:|
|    24050 | 1642.92 |   27.42 |         0.94 |       0 |
|    24300 | 1414.32 |   47.5  |         0.91 |       0 |
|    24550 | 1196.39 |   78.23 |         0.86 |       0 |
|    24800 |  992.39 |  122.9  |         0.8  |       0 |
|    25050 |  805.56 |  184.74 |         0.73 |       0 |
|    25300 |  638.69 |  266.54 |         0.64 |       0 |
|    25550 |  493.73 |  370.24 |         0.55 |       0 |
|    25800 |  371.56 |  496.74 |         0.46 |       0 |
|    26050 |  271.84 |  645.69 |         0.37 |       0 |
|    26300 |  193.13 |  815.65 |         0.29 |       0 |
|    26550 |  133.13 | 1004.32 |         0.22 |       0 |
|    26800 |   88.98 | 1208.83 |         0.16 |       0 |
|    27050 |   57.63 | 1426.15 |         0.11 |       0 |
