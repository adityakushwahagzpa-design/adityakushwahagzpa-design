# Black-Scholes Report: Nifty 50 options

As of 30 Nov 2026: Nifty 50 at **26,150.55**, strike 26,150 (30 days), 1-year historical volatility **14.69%**.
Assumed risk-free rate 6.5% and dividend yield 1.2%.

## Prices and Greeks

|               |     Call |      Put |
|:--------------|---------:|---------:|
| price         | 497.246  | 383.142  |
| delta         |   0.5492 |  -0.4498 |
| gamma         |   0.0004 |   0.0004 |
| vega_per_1pct |  29.6472 |  29.6472 |
| theta_per_day |  -9.2536 |  -5.4805 |
| rho_per_1pct  |  11.3956 |  -9.983  |

## Checks

| Check | Result |
|:--|:--|
| Put-call parity gap | 1.82e-12 points |
| Binomial tree, 1,000 steps | 497.1430 (error -0.1032) |
| Monte Carlo, 500,000 paths | 496.5261 ± 1.9276 |
| Implied volatility recovered | 14.6862% (input 14.6862%) |

## Are returns normal? (492 daily returns)

Skewness 0.107, excess kurtosis 2.068, Jarque-Bera 88.6 (p = 5.69e-20).
Days beyond ±3 standard deviations: **5**, against **1.3** expected under a normal distribution.

## Strike ladder

|   Strike |    Call |     Put |   Call delta |   Gamma |
|---------:|--------:|--------:|-------------:|--------:|
|    24650 | 1636.84 |   30.73 |         0.94 |       0 |
|    24900 | 1409.69 |   52.24 |         0.9  |       0 |
|    25150 | 1193.43 |   84.65 |         0.85 |       0 |
|    25400 |  991.24 |  131.14 |         0.79 |       0 |
|    25650 |  806.21 |  194.77 |         0.72 |       0 |
|    25900 |  640.94 |  278.17 |         0.64 |       0 |
|    26150 |  497.25 |  383.14 |         0.55 |       0 |
|    26400 |  375.91 |  510.47 |         0.46 |       0 |
|    26650 |  276.56 |  659.8  |         0.37 |       0 |
|    26900 |  197.82 |  829.72 |         0.29 |       0 |
|    27150 |  137.44 | 1018.01 |         0.22 |       0 |
|    27400 |   92.69 | 1221.93 |         0.16 |       0 |
|    27650 |   60.66 | 1438.56 |         0.12 |       0 |
