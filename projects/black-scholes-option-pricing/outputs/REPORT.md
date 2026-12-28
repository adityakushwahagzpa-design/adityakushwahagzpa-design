# Black-Scholes Report: Nifty 50 options

As of 28 Dec 2026: Nifty 50 at **25,390.65**, strike 25,400 (30 days), 1-year historical volatility **14.74%**.
Assumed risk-free rate 6.5% and dividend yield 1.2%.

## Prices and Greeks

|               |     Call |      Put |
|:--------------|---------:|---------:|
| price         | 479.106  | 378.15   |
| delta         |   0.5454 |  -0.4536 |
| gamma         |   0.0004 |   0.0004 |
| vega_per_1pct |  28.8186 |  28.8186 |
| theta_per_day |  -9.0051 |  -5.3399 |
| rho_per_1pct  |  10.989  |  -9.7765 |

## Checks

| Check | Result |
|:--|:--|
| Put-call parity gap | 0.00e+00 points |
| Binomial tree, 1,000 steps | 479.1002 (error -0.0063) |
| Monte Carlo, 500,000 paths | 478.4060 ± 1.8690 |
| Implied volatility recovered | 14.7394% (input 14.7394%) |

## Are returns normal? (492 daily returns)

Skewness 0.118, excess kurtosis 2.115, Jarque-Bera 92.9 (p = 6.88e-21).
Days beyond ±3 standard deviations: **5**, against **1.3** expected under a normal distribution.

## Strike ladder

|   Strike |    Call |     Put |   Call delta |   Gamma |
|---------:|--------:|--------:|-------------:|--------:|
|    23900 | 1621.03 |   28.07 |         0.94 |       0 |
|    24150 | 1392.94 |   48.64 |         0.9  |       0 |
|    24400 | 1175.75 |   80.12 |         0.86 |       0 |
|    24650 |  972.8  |  125.84 |         0.79 |       0 |
|    24900 |  787.34 |  189.05 |         0.72 |       0 |
|    25150 |  622.14 |  272.52 |         0.64 |       0 |
|    25400 |  479.11 |  378.15 |         0.55 |       0 |
|    25650 |  359.01 |  506.72 |         0.45 |       0 |
|    25900 |  261.42 |  657.8  |         0.36 |       0 |
|    26150 |  184.77 |  829.81 |         0.28 |       0 |
|    26400 |  126.65 | 1020.36 |         0.21 |       0 |
|    26650 |   84.13 | 1226.51 |         0.15 |       0 |
|    26900 |   54.13 | 1445.19 |         0.11 |       0 |
