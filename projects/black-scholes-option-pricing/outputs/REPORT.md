# Black-Scholes Report: Nifty 50 options

As of 07 Dec 2026: Nifty 50 at **25,921.20**, strike 25,900 (30 days), 1-year historical volatility **14.69%**.
Assumed risk-free rate 6.5% and dividend yield 1.2%.

## Prices and Greeks

|               |     Call |      Put |
|:--------------|---------:|---------:|
| price         | 504.142  | 370.495  |
| delta         |   0.5567 |  -0.4424 |
| gamma         |   0.0004 |   0.0004 |
| vega_per_1pct |  29.3126 |  29.3126 |
| theta_per_day |  -9.1841 |  -5.4477 |
| rho_per_1pct  |  11.4453 |  -9.729  |

## Checks

| Check | Result |
|:--|:--|
| Put-call parity gap | 0.00e+00 points |
| Binomial tree, 1,000 steps | 504.2161 (error +0.0744) |
| Monte Carlo, 500,000 paths | 503.4263 ± 1.9306 |
| Implied volatility recovered | 14.6941% (input 14.6941%) |

## Are returns normal? (492 daily returns)

Skewness 0.115, excess kurtosis 2.046, Jarque-Bera 86.9 (p = 1.33e-19).
Days beyond ±3 standard deviations: **5**, against **1.3** expected under a normal distribution.

## Strike ladder

|   Strike |    Call |     Put |   Call delta |   Gamma |
|---------:|--------:|--------:|-------------:|--------:|
|    24400 | 1653.95 |   28.29 |         0.94 |       0 |
|    24650 | 1425.61 |   48.62 |         0.91 |       0 |
|    24900 | 1207.88 |   79.56 |         0.86 |       0 |
|    25150 | 1003.96 |  124.31 |         0.8  |       0 |
|    25400 |  817.01 |  186.03 |         0.73 |       0 |
|    25650 |  649.76 |  267.45 |         0.65 |       0 |
|    25900 |  504.14 |  370.5  |         0.56 |       0 |
|    26150 |  381.04 |  496.06 |         0.47 |       0 |
|    26400 |  280.18 |  643.87 |         0.38 |       0 |
|    26650 |  200.2  |  812.56 |         0.3  |       0 |
|    26900 |  138.9  |  999.93 |         0.22 |       0 |
|    27150 |   93.5  | 1203.2  |         0.16 |       0 |
|    27400 |   61.04 | 1419.4  |         0.12 |       0 |
