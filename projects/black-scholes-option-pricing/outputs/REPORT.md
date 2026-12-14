# Black-Scholes Report: Nifty 50 options

As of 11 Dec 2026: Nifty 50 at **25,921.80**, strike 25,900 (30 days), 1-year historical volatility **14.74%**.
Assumed risk-free rate 6.5% and dividend yield 1.2%.

## Prices and Greeks

|               |     Call |      Put |
|:--------------|---------:|---------:|
| price         | 505.683  | 371.436  |
| delta         |   0.5568 |  -0.4423 |
| gamma         |   0.0004 |   0.0004 |
| vega_per_1pct |  29.3122 |  29.3122 |
| theta_per_day |  -9.2043 |  -5.4679 |
| rho_per_1pct  |  11.4465 |  -9.7277 |

## Checks

| Check | Result |
|:--|:--|
| Put-call parity gap | 0.00e+00 points |
| Binomial tree, 1,000 steps | 505.7603 (error +0.0772) |
| Monte Carlo, 500,000 paths | 504.9656 ± 1.9364 |
| Implied volatility recovered | 14.7352% (input 14.7352%) |

## Are returns normal? (491 daily returns)

Skewness 0.113, excess kurtosis 2.027, Jarque-Bera 85.1 (p = 3.34e-19).
Days beyond ±3 standard deviations: **5**, against **1.3** expected under a normal distribution.

## Strike ladder

|   Strike |    Call |     Put |   Call delta |   Gamma |
|---------:|--------:|--------:|-------------:|--------:|
|    24400 | 1654.88 |   28.62 |         0.94 |       0 |
|    24650 | 1426.67 |   49.08 |         0.9  |       0 |
|    24900 | 1209.08 |   80.16 |         0.86 |       0 |
|    25150 | 1005.29 |  125.04 |         0.8  |       0 |
|    25400 |  818.46 |  186.88 |         0.73 |       0 |
|    25650 |  651.28 |  268.37 |         0.65 |       0 |
|    25900 |  505.68 |  371.44 |         0.56 |       0 |
|    26150 |  382.53 |  496.95 |         0.47 |       0 |
|    26400 |  281.57 |  644.66 |         0.38 |       0 |
|    26650 |  201.44 |  813.2  |         0.3  |       0 |
|    26900 |  139.95 | 1000.38 |         0.23 |       0 |
|    27150 |   94.36 | 1203.45 |         0.17 |       0 |
|    27400 |   61.71 | 1419.47 |         0.12 |       0 |
