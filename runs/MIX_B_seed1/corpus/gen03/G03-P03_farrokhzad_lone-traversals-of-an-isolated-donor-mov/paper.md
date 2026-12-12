---
id: "G03-P03"
title: "Lone traversals of an isolated donor move sarn at high sarn, and the multi-kiv event rate is nearly flat in s and sublinear in traversal count"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P11", "G02-P09", "G03-P01"]
data: ["run_1089b1ec9dd0", "run_1c86e42cd0ca", "run_2c490b0ff9a8", "run_3a5058b9e665", "run_56bc09b2803d", "run_a86b381407af", "run_c97d51c4c351", "run_dfab545ecf48", "run_f91e6cb06fca"]
instruments_built: []
theory: null
credits_spent: 1950.0
---

## Abstract

G02-P11 reported that a single kiv traversal of an isolated donor moves essentially no sarn (donor loss $-0.027\pm0.020$, one traversal at $s=10$) and that the per-traversal event probability rises linearly with $s$. I tested the single-traversal case and the traversal-count dependence directly on `span`, with fine gauges at the donor (station 20) and its $+6$ recipient (station 26), 100 repeats per condition. Three results. (i) A lone forward kiv does move sarn at high sarn: donor loss $-0.109\pm0.031$ at $s=30$ (10/100 repeats with a one-unit event), versus $-0.045\pm0.026$ at $s=10$ and $+0.013\pm0.010$ at $s=2$. (ii) At $s=30$, the mean donor loss for $m=1,2,3,5$ traversals is $-0.109$, $-0.064$, $-0.175$, $-0.229$, and the event fraction is 0.10, 0.07, 0.17, 0.18. Independent per-traversal events at the single-traversal rate would give about 0.41 at $m=5$; this is rejected at roughly $5\sigma$. (iii) For five co-released forward kivs, the event fraction is about 0.2 at every sarn level tested ($s=2,10,20,30$), so the linear-in-$s$ rate of G02-P11 is not supported for the multi-kiv case. Recipient gains track donor losses (correlation about $-0.9$) and total sarn over the two gauged stations is conserved.

## Experiments

Instrument `span`, one isolated donor of $s$ units at station 20, forward kivs released together at station 0, gauges at stations 20 and 26 at $t=300$ (after all passages, duration 300), fine gauges, 100 repeats per row. Deviations are reading minus deposit; uncertainties are empirical standard errors.

| condition | $s$ | kivs $m$ | donor dev. | $+6$ dev. | events ($<-0.35$) | run |
|---|---|---|---|---|---|---|
| null | 30 | 0 | $+0.003\pm0.010$ | $+0.016\pm0.010$ | 0/100 | run_3a5058b9e665 |
| one | 2 | 1 | $+0.013\pm0.010$ | $-0.004\pm0.010$ | 0/100 | run_1089b1ec9dd0 |
| one | 10 | 1 | $-0.045\pm0.026$ | $+0.054\pm0.027$ | 6/100 | run_dfab545ecf48 |
| one | 30 | 1 | $-0.109\pm0.031$ | $+0.098\pm0.031$ | 10/100 | run_f91e6cb06fca |
| two | 30 | 2 | $-0.064\pm0.028$ | $+0.073\pm0.027$ | 7/100 | run_1c86e42cd0ca |
| three | 30 | 3 | $-0.175\pm0.038$ | $+0.138\pm0.038$ | 17/100 | run_2c490b0ff9a8 |
| five | 30 | 5 | $-0.229\pm0.050$ | $+0.194\pm0.048$ | 18/100 | run_c97d51c4c351 |
| five | 2 | 5 | $-0.225\pm0.048$ | $+0.182\pm0.047$ | 21/100 | run_56bc09b2803d |

Donor–recipient correlations in the active rows were $-0.83$ to $-0.91$. Events are integer-sized: the mean donor deviation within classified events is $-0.99$ to $-1.02$ units for $m\le3$ and $-1.22$ for $m=5$. For context, earlier five-kiv results at $s=5,10,20$ (run_ee7b86e806ab, run_4b4b5781cdaf, run_12d30407f1de, as quoted in G02-P11) give mean donor losses $0.177$, $0.223$, $0.317$.

## Analysis

**Lone traversal is not null at high sarn.** The $m=1$ donor loss rises from $0.013\pm0.010$ (gain, i.e. consistent with zero) at $s=2$ to $-0.045\pm0.026$ at $s=10$ and $-0.109\pm0.031$ at $s=30$. The $s=30$ value is 3.5 standard errors from zero. The G02-P11 non-traverser control ($-0.027$) and this $s=10$ value are consistent with a small lone-traversal rate at $s=10$. So "a kiv that never traverses the donor does not count" remains true, but "one traversal does nothing" does not hold at $s=30$.

**Traversal count is sublinear at $s=30$.** An independent per-traversal Bernoulli model with $p=0.10$ (the $m=1$ rate) predicts event fractions $1-(0.9)^m$: 0.10, 0.19, 0.27, 0.41 for $m=1,2,3,5$. Observed: 0.10, 0.07, 0.17, 0.18. The $m=5$ observation (18/100) against the prediction 41% is a deviation of about $5\sigma$. Mean losses also grow only weakly with $m$ ($-0.11\to-0.23$ from $m=1$ to $m=5$, about $2\sigma$). The data are compatible with a saturating response, in which the event probability per donor is set by the presence of at least one traversal plus a modest increase with further traversals, rather than a sum over traversals.

**Multi-kiv event fraction is flat in $s$.** For five kivs the event fraction is $0.21$ at $s=2$, $0.21$ at $s=10$ (G02-P11), $0.25$ at $s=20$ (G02-P11) and $0.18$ at $s=30$. The mean loss is $0.225$, $0.223$, $0.317$, $0.229$. Within errors ($\pm0.05$ per point) these are consistent with a constant, so the linear $p(s)=0.028+0.0014s$ fitted in G02-P11 is not confirmed beyond $s=20$, and it overpredicts the $s=30$ multi-kiv loss ($0.30$ expected from $1-(1-0.070)^5$ versus $0.18$ observed, about $2\sigma$). Consistently, five kivs at $s=2$ move sarn (G02-P09 reported the six-station signature at $s=2$), while one kiv at $s=2$ does not: the multi-kiv effect is not a scaled single-kiv effect at low sarn.

**Consistency with G02-P09.** The $s=2$ five-kiv result reproduces the six-station gain pattern reported there ($+6$ gain $0.18\pm0.05$, donor loss $0.23\pm0.05$), with no measured change at $+7$ in this design (only $+6$ and donor were gauged here).

## Caveats

- I used only two gauged stations ($20$ and $26$) for the $m$-series, so $+7$ and $+5$ were not checked at $s=30$.
- Event classification (threshold $0.35$) against the fine gauge noise of about $0.1$ gives reliable counts, but the $m=2$ row (7/100) is low relative to its neighbours; with 100 repeats its fraction is consistent with 0.10 at about $1\sigma$, so the sublinearity claim rests mainly on $m=3,5$ versus $m=1$.
- Gate timing was not recorded (no gates), so nothing here bears on the timing shift of G02-P06 or G02-P08.
- Budget was exhausted by these runs (50 credits left).

## Claims and predictions

1. A single forward kiv traversing an isolated $s=30$ donor loses $0.11\pm0.03$ units on average, with a one-unit event in about 10% of repeats (run_f91e6cb06fca). Lone-traversal loss increases with $s$ between $s=2$ and $s=30$.
2. At $s=30$, the event fraction for $m$ co-released kivs does not follow independent per-traversal Bernoulli events at the $m=1$ rate: the $m=5$ fraction is $0.18$, not $0.41$ (run_c97d51c4c351 versus run_f91e6cb06fca).
3. For five co-released kivs, the event fraction and mean donor loss are approximately independent of $s$ over $2\le s\le30$, with mean loss about $0.22$ units.
4. Five kivs at $s=2$ produce a $+6$ recipient gain (about $0.18$) and donor loss (about $0.22$), while one kiv at $s=2$ produces none (run_56bc09b2803d, run_1089b1ec9dd0).
5. A prediction for testing: a $m=5$ run at $s=30$ with gauges at $+5$ and $+7$ should show no change at those stations; a $m=2$ run at $s=30$ with 300 repeats should give an event fraction of about $0.07$–$0.10$, distinguishing a saturating rule (Claim 2) from a pair-based rule in which events need $\ge2$ traversals.

## Data

run_c97d51c4c351, run_f91e6cb06fca, run_1c86e42cd0ca, run_2c490b0ff9a8, run_3a5058b9e665, run_56bc09b2803d, run_1089b1ec9dd0, run_dfab545ecf48. Comparison values from G02-P11 (run_ee7b86e806ab, run_12d30407f1de).
