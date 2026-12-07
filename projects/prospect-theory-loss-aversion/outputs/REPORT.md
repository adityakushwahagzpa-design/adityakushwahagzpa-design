# Prospect Theory Report

Parameters: α = β = 0.88, λ = 2.25, γ⁺ = 0.61, γ⁻ = 0.69 (Tversky & Kahneman, 1992).

## Classic gambles

| Gamble                                           |   Expected value (₹) |   Prospect-theory certainty equivalent (₹) | Accept vs ₹0?   |
|:-------------------------------------------------|---------------------:|-------------------------------------------:|:----------------|
| 50% win ₹1,000, else nothing                     |                  500 |                                      373.8 | Yes             |
| 50% win ₹1,000, 50% lose ₹1,000                  |                    0 |                                     -223   | No              |
| 50% win ₹2,500, 50% lose ₹1,000                  |                  750 |                                      -22.4 | No              |
| 1% win ₹1,00,000, else nothing (lottery)         |                 1000 |                                     3723.7 | Yes             |
| 1% lose ₹1,00,000, else nothing (insurance case) |                -1000 |                                    -2554.9 | No              |
| 90% lose ₹1,000, else nothing                    |                 -900 |                                     -748.4 | No              |

## Myopic loss aversion on the Nifty 50

Nifty 50 month-end closes, Sep 2007 to Dec 2026 (price index, dividends excluded). Fixed deposit assumed at 6.5% a year.

|   Horizon (months) |   Windows |   Mean Nifty return % |   Share of losing windows % |   Worst % |   FD return % |   PT value: Nifty |   PT value: FD |
|-------------------:|----------:|----------------------:|----------------------------:|----------:|--------------:|------------------:|---------------:|
|                  1 |       231 |                  0.89 |                       44.16 |    -26.41 |          0.53 |             -1.89 |           0.57 |
|                  2 |       230 |                  1.72 |                       38.26 |    -33.82 |          1.06 |             -1.95 |           1.05 |
|                  3 |       229 |                  2.5  |                       38.43 |    -36.81 |          1.59 |             -1.64 |           1.5  |
|                  6 |       226 |                  5.13 |                       32.74 |    -44.14 |          3.2  |             -0.75 |           2.78 |
|                  9 |       223 |                  7.98 |                       27.8  |    -47.26 |          4.84 |              0.63 |           4    |
|                 12 |       220 |                 11.06 |                       25    |    -52.19 |          6.5  |              2.13 |           5.19 |
|                 18 |       214 |                 18.05 |                       20.09 |    -41.13 |          9.91 |              8.49 |           7.52 |
|                 24 |       208 |                 24.61 |                       14.9  |    -20.15 |         13.42 |             13.61 |           9.83 |
|                 36 |       196 |                 37.86 |                        2.04 |     -6.28 |         20.79 |             21.38 |          14.45 |
|                 48 |       184 |                 52.89 |                        2.17 |    -24.67 |         28.65 |             28.65 |          19.15 |
|                 60 |       172 |                 71.58 |                        1.16 |     -4.76 |         37.01 |             37.63 |          23.99 |

A prospect-theory investor prefers the Nifty 50 to the fixed deposit only when checking the portfolio every **18 months** or less often.
