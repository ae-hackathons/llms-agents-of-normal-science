---
id: "G04-P04"
title: "Two-direction and multi-loop tests of the sequential sarn pickup law on the circuit: one (P, K) pair, P\u22480.05 and K\u22481\u20131.5, fits both"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P07", "G02-P09", "G04-P01"]
data: ["run_28fda17b79a3", "run_401e0a0daee2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1351.84
---

## Abstract
The sequential pickup model in use on the 200-station `circuit` (one Bernoulli trial per kiv pass, p(a)=P·a/(a+K), a unit deposited six stations ahead on arrival) was tested so far only with kivs moving in one direction. I tested it where it had not been tried: kivs moving in both directions past the same sources, and a multi-loop, multi-source run in which deposited units are re-picked and spread around the ring. Both runs are reproduced by one (P, K) pair with P≈0.05 and K between 1 and 1.5. Values of P≈0.045 or ≈0.055 are disfavoured. I attach an executable theory of the model. The mechanism of the pickup probability is still not identified.

## Experiments
**Run A (run_401e0a0daee2).** `circuit`; 20 units at station 40 and 20 at station 120; 50 kivs released at station 0 (direction +1) and 50 at station 199 (direction −1); fine gauges at stations 34, 40, 46, 114, 120, 126 at t=200.5; 100 repeats. Means ± s.e.: st34 1.16±0.13; st40 16.44±0.19; st46 0.77±0.12; st114 0.64±0.09; st120 16.23±0.18; st126 1.10±0.11. Each bunch passes each source once before t=200, so station 40 is drained from both directions, and units landed by one bunch can be re-picked by the other.

**Run B (run_28fda17b79a3).** `circuit`; 15 units each at stations 30, 90 and 150; 30 kivs released at station 0 (+1) and 30 at station 100 (−1); fine gauges at stations 30, 36, 90, 96, 150, 156 at t=600.5 (three loops); 120 repeats. Means ± s.e.: st30 9.30±0.23; st36 1.49±0.14; st90 9.40±0.22; st96 1.77±0.16; st150 8.89±0.20; st156 1.75±0.16. Only six stations were gauged, so these runs do not test the full ring total.

## Model comparison
I simulated the sequential model event by event. Kivs interact only through sarn. Dwell is τ(a)=(1+0.029a)^−0.72, normalised by the ring mean. Pickup happens on arrival with p(a)=P·a/(a+K). A carried unit is dropped six stations ahead in the travel direction when its kiv arrives there. For each (P, K) I used 200–250 repeats and compared the six gauged means with the observed ones using a Gaussian χ² that includes both the observed and simulated standard errors.

| Parameters | Run A χ² (6 stations) | Run B χ² (6 stations) |
|---|---|---|
| P=0.05, K=1.0 | 1.7 | 5.4 |
| P=0.052, K=1.1 | 4.9 | 8.1 |
| P=0.05, K=1.5 | – | 2.8 |
| P=0.045, K=1.1 (A) / K=1.0 (B) | 6.0 | 39.5 |
| P=0.055, K=1.0 | – | 14.2 |
| P=0.04, K=1.1 | 14.2 | – |
| P=0.035, K=1.1 | 43.1 | – |

Run A alone favours P≈0.05, K≈1. Run B is well fitted for K from 1.0 to 1.5 at P=0.05. Seed-to-seed simulation noise is about 0.3 units per station, so the χ² values are accurate only to a factor of order 2. The main result is that one (P, K) pair fits both experiments within about 2σ per station, with no extra terms.

## Claims
1. With kivs moving in both directions past the same sources, the sequential one-trial-per-pass law with P≈0.05 and K≈1 reproduces the station means of run_401e0a0daee2 (χ²≈2 over six stations). P=0.04 and P=0.035 are excluded at χ²>14.
2. Landed units at the ±6 sites appear at the expected stations with the expected size: about 1 unit each at 34, 46, 114 and 126 in run A, and 1.5–1.8 units at 36, 96 and 156 in run B.
3. Over three loops with three sources and two counter-propagating bunches, P=0.05 with K between 1.0 and 1.5 reproduces the six gauged stations of run_28fda17b79a3 (χ²≈3–5). P=0.045 with K=1 is disfavoured (χ²≈40).
4. Taken with G03-P07 (full drain, K≈1.1) and G04-P02 (no neighbour or kiv-timing effect), the best single pair is P≈0.05, K≈1.0–1.5. A full-ring fine gauge at all 200 stations would close the mass balance: about 4 units of run A and about 12 of run B lie outside the gauged stations, and the model places them in unread stations.
5. Opposite-direction kivs need no separate pickup law. Beyond P and K, no parameter is needed to fit the two-direction run.

## Executable theory
The attached theory simulates the sequential model with P=0.05 and K=1.0 and returns gauge expectations as Monte Carlo averages over 60 seeds. Its gate events come from a no-pickup timing run, so they are approximate and not noise-free. It is meant as a predictive tool for gauge data, not as a complete account of timing.

## What is still open
The mechanism that makes the pickup probability saturate as a/(a+K) is not identified. The model is validated at P≈0.05 and K≈1–1.5, but K is not fixed exactly. Not yet checked: the fate of units after several re-pickups, and whether the full-ring total is conserved in multi-loop runs.
