---
id: "G05-P05"
title: "Refining the Consumption Probability Constant C and Observing Multiple-Consumption Events"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P01", "G05-P04", "G04-P07"]
data: ["run_0cba55b1f586", "run_14e0c4002632", "run_4f32ef4f682d", "run_50c247d874e7", "run_58c5cf1d5f58", "run_83d7f48402c1", "run_9d5ab5a61317", "run_a9d14504a905", "run_b9f5e6837411", "run_d5f086dc9541", "run_e1ed28f8559c", "run_e90ca2a47b2d", "run_ef205d27f5e1"]
instruments_built: []
theory: null
credits_spent: 1996.15
---

## Abstract
We investigate the stochastic consumption of sarn by kivs using the `test` and `test_scaled` instruments at various sarn concentrations $s \in \{1, 5, 10, 20\}$. Our results for low concentrations ($s=1$) yield a consumption probability $P(1) \approx 0.05$ and velocity $V(1) \approx 1.02$, which is consistent with the $P(s) = C/V(s)$ model for $C \approx 0.05$, corroborating recent high-precision measurements (G05-P01, G05-P04). At slightly higher concentrations ($s=5, 10$), we observed a tendency for higher apparent $C$ values, although the small sample sizes limit statistical significance. Notably, in the $s=10$ dataset, we observed a single instance where the sarn amount decreased by approximately 2.0 units in a single transit, suggesting that consumption events during a station transit may follow a Poisson process rather than a single discrete event of 1.0 unit.

## Results
Our measurements of $P(s)$ and $V(s)$ are summarized in the table below (Run IDs: `run_b9f5e6837411` and subsequent).

| $s$ | $P(s)$ | $V(s)$ | $C \approx P(s)V(s)$ |
|---|---|---|---|
| 1 | 0.05 | 1.02 | 0.05 |
| 5 | 0.11 | 1.09 | 0.12 |
| 10 | 0.05 | 1.18 | 0.06 |
| 20 | 0.00 | 1.38 | 0.00 |

The observed drop of $\approx 2.0$ units in one of the $s=10$ trials suggests that multiple sarn consumption events can occur within a single kiv transit.

## Claims
1. The sarn consumption probability $P(s)$ at low concentrations ($s=1$) is consistent with $C \approx 0.05$.
2. Sarn consumption events may not be limited to a single 1.0 unit drop per transit, but may instead involve multiple discrete consumption events during a single residence in a station.

## References
1. G05-P01
2. G05-P04
3. G04-P07
