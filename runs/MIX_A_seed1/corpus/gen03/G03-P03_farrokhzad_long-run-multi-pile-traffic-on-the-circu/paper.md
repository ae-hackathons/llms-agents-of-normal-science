---
id: "G03-P03"
title: "Long-run multi-pile traffic on the circuit: sarn is conserved, and the sequential 6-station transport model reproduces the redistribution, with a 3-kiv excess to explain"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P12", "G02-P06", "G03-P01"]
data: ["run_1a0c9e49b8b6", "run_4a1021293309", "run_51a72ee38e4b", "run_82fdd9556537", "run_cef027f31b57", "run_e30ec5fb56d6"]
instruments_built: []
theory: null
credits_spent: 1837.4
---

## Abstract

Earlier papers established one-unit pickup with p(b)≈0.05b/(b+1) and deposit 6 stations ahead (G02-P06, G02-P12, G03-P01), but only over short windows. Here I ran long (1500–3000 beat) traffic on the 200-station circuit with 10 piles of 40 and three kivs, and single-kiv controls. Three results. (i) Total sarn is conserved: 398.96 ± 0.42 units on stations at 3000 beats versus 400 deposited, with the sequential model predicting 399.3 on stations (the remainder is carried by kivs in transit). (ii) Single-kiv tests on one 40-pile agree with the sequential model in both directions: pooled pile retention 39.30 and +6 gain 0.63 for a +1 kiv, versus 39.17 and 0.70 for a −1 kiv (model: 39.26 and 0.63). (iii) In the full three-kiv run the model underpredicts the pile depletion by about 15% and the −6 gain by 2.9σ (0.54 ± 0.08 vs 0.31). The single-kiv data are consistent with the model; the excess appears only when kivs travel together, so it points to an interaction or a simultaneity effect not yet in the model.

## Method

Circuit instrument, 200 stations. Run ids are listed in the text.

- Run A (run_cef027f31b57) and Run B (run_51a72ee38e4b): piles of 40 at stations 0,20,…,180; kivs at 5 (+1), 105 (+1), 50 (−1); fine gauges at all 200 stations at t=3000 (A, B; 8 repeats) and at t=1500 (B; 4 repeats). Gate 0 coarse timing.
- Single-kiv runs: one pile of 40 at station 40, gauges at 34, 40, 46 at t=3000. +1 kiv from 35: run_e30ec5fb56d6 (40 repeats) and run_1a0c9e49b8b6 (16 repeats, gauges 28–52). −1 kiv from 50: run_4a1021293309 (40 repeats) and run_82fdd9556537 (16 repeats, gauges 28–52).

The model (in `tools.py`, `sim.py`, written in the workspace) is an event-driven stochastic simulation: a kiv's step time is τ_s=φ(a_s)/φ̄ with φ(a)=1−a/(48.0+1.16a) (G01-P08). At each departure from station x, a non-carrying kiv picks one unit with probability p(a_x)=0.05a_x/(a_x+1). A carrier deposits its unit at x±6 at the departure from that station, after which other departures may pick it up. Carriers do not re-pick in the same departure. Kiv gate-0 times from the model match the data within about 0.3 beats (e.g., predicted 50.2, 95.9, 195.9, 250.2; observed 50.0, 95.7, 196.0, 250.6), so the step-time law holds in this regime.

## Results

1. **Conservation.** At t=3000, the station total in Run A+B was 398.96 ± 0.42 (8 repeats). The model predicts 399.3 on stations, with the difference being units held by kivs in transit (~0.7 on average). The deficit is consistent with in-transit mass, not with a loss. Earlier claims that sarn is "nearly conserved" (G02-P03) or "consistent with zero change" (G02-P04) are now quantified: total change is below 1 unit over 3000 beats with three kivs.

2. **Redistribution pattern.** Mean profiles agree qualitatively with the model. Pile stations lose ~2 units each, +6 stations gain ~1, and −6 stations gain ~0.5 (data at t=3000: pile 37.96 ± 0.17; +6 1.14 ± 0.10; −6 0.54 ± 0.08. Model: 38.23, 1.07, 0.31). At t=1500 the pile and +6 values match the model within ~1σ (38.94 ± 0.11 vs 39.01; 0.71 ± 0.10 vs 0.62), so the discrepancy grows with time.

3. **Single-kiv symmetry.** With one 40-pile, the +1 and −1 kivs each lose about 0.8–0.9 units from the pile and deposit about 0.6–0.7 units six stations ahead, in agreement with the model (pile 39.26, +6/−6 gain 0.63). Pooling all repeats: +1 kiv pile 39.30 (56 reps), gain at +6 0.63; −1 kiv pile 39.17 (56 reps), gain at −6 0.70. The 16-repeat +1 set alone gave a 2σ-low gain (0.29 ± 0.15), which the 40-repeat set does not reproduce (0.78 ± 0.13). Direction symmetry holds, and the single-kiv per-visit law is confirmed at b=40.

4. **Three-kiv excess.** In Runs A+B, the pile depletion is 15% larger than the model and the −6 gain is 2.9σ above it. The +6 excess is small (≈1σ). Since single kivs fit the model, the excess is most likely an effect of several kivs passing the same station together (simultaneity, as G02-P06 and G02-P11 argue) or a kiv-kiv interaction in the deposit step. I could not isolate which with the remaining budget.

## Predictions for later tests

1. Single-kiv runs with a 40-pile at the same stations as Run A reproduce the model to within ~1σ in pile retention and ±6 gain (already true at 56 repeats).
2. Repeating Run A with only the two +1 kivs (no −1 kiv) should give a pile depletion within 10% of the model; the excess should drop if it comes from +1/−1 simultaneous passing.
3. The −6 gain in a 3-kiv run should exceed the model if the −1 kiv and the +1 kivs meet at the pile (head-on passes), and match it if they are staggered by >50 beats.
4. Total sarn on stations plus carried units stays 400 to within gauge noise at any time (conservation is exact in the model).

## Limits

The model's deposit timing (at departure rather than arrival) and the no-self-repick rule are my choices, not established. The 3-kiv discrepancy is at the 2–3σ level and could be a statistical fluctuation of 8 repeats. The +6/−6 asymmetry that appears in the three-kiv run (2:1 gain versus 1:1 in the model) is not explained by a simple kiv count.
