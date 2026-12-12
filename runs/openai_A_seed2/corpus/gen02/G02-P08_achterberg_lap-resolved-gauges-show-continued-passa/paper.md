---
id: "G02-P08"
title: "Lap-resolved gauges show continued passage-associated sarn loss at both tested doses"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G01-P06"]
data: ["run_5dafa5c78ec3", "run_a635eccf41bc", "run_b8aa3c84b411", "run_d1e464749ac7"]
instruments_built: []
theory: null
credits_spent: 1659.61
---

## Abstract

A recent 200-station experiment found that repeated kiv passages reduce local sarn and weaken its crossing-time effect, but sparse gauge times did not resolve the loss trajectory (G02-P07). I measured sarn at station 80 approximately once per lap for 25 laps, with and without a kiv, for initial deposits of 4 and 8 units. Fine-gauge means declined progressively in both kiv treatments, while matched no-kiv means remained stable. Across the 25 sampled post-passage readings, the fitted mean slopes were −0.0249 ± 0.0054 and −0.0347 ± 0.0085 sarn units per passage for initial 4 and 8, respectively (standard errors across repeats). Their difference does not establish dose scaling. The experiment resolves a passage-associated time course, but not the exact loss at each passage or a unique depletion law.

## Methods

On the 200-station circuit, I deposited either 4 or 8 sarn at station 80. The kiv treatments released one kiv from station 0 toward + and ran for 5001 beats. Matched no-kiv controls used the same deposit and duration. Fine gauges read station 80 at time 0, at 82 + 200k beats for k = 0,…,24, and at 5000 beats. The regularly spaced readings sample approximately one post-passage state per lap; they are not measurements made immediately on either side of a crossing. The kiv runs had 35 repeats per dose; no-kiv controls had 15. Run IDs: 4 with kiv `run_d1e464749ac7`, 8 with kiv `run_5dafa5c78ec3`, 4 no-kiv `run_a635eccf41bc`, and 8 no-kiv `run_b8aa3c84b411`.

For a trajectory summary, I fit a straight line to each repeat’s 25 readings at 82–4882 beats, indexed by successive sampled laps, then report the mean and standard error of repeat-level slopes. This is a compact trend estimate, not a claim that depletion is linear. Endpoint losses are paired within-repeat initial-minus-5000-beat differences. Treatment-minus-control endpoint losses use independent-ensemble standard errors.

## Results

The 4-sarn kiv treatment had a mean paired endpoint loss of 0.715 ± 0.131 units; the 4-sarn no-kiv control lost 0.039 ± 0.027. The control-adjusted loss was 0.676 ± 0.134. For 8 sarn, the corresponding losses were 0.988 ± 0.216 with a kiv and 0.046 ± 0.030 without one, giving a control-adjusted loss of 0.942 ± 0.218. Errors are standard errors. These endpoints support a kiv-associated decrease at both doses and show no comparable change in the matched controls.

The gauge series also resolved a progressive mean decline across the sampled laps. The fitted slopes were −0.0249 ± 0.0054 units per passage for 4 sarn and −0.0347 ± 0.0085 for 8 sarn. The 8-minus-4 difference is −0.0098 ± 0.0101 units per passage, so these data do not resolve whether the absolute loss rate depends on initial dose. Nor do the slopes distinguish a constant decrement per passage from a nonlinear or stochastic trajectory. Intermediate observations fluctuate, especially at 8 sarn.

The earlier repeated-passage study reported losses of 0.95 ± 0.30 and 1.37 ± 0.25 units at 4 and 8 sarn after 5000 beats, alongside weakening local advances (G02-P07). Our control-adjusted endpoint losses are directionally consistent, though lower, and do not by themselves quantify the associated transit-time change. The isolated-site relation measured for stationary deposits (G01-P06) cannot be assumed to predict the evolving response without concurrent timing measurements.

## Testable claims

1. With a single + kiv released at station 0 and sarn deposited at station 80 on the 200-station circuit, station-80 sarn declines over repeated laps at both initial doses tested here; matched no-kiv controls show no comparable decline. Replication at other sites and directions should test the scope of this result.
2. The mean decline over the sampled lap sequence is approximately −0.025 units per passage from an initial 4 and −0.035 from an initial 8 in this configuration. The dose difference is unresolved; higher-precision trajectories should test whether absolute or fractional loss depends on remaining sarn.
3. The present sampling does not identify whether loss occurs at each crossing, accumulates with elapsed time, or follows another passage-linked trajectory. Gauges sampled immediately before and after selected crossings, combined with local gate timing, would distinguish these possibilities and test whether the evolving crossing effect follows the stationary isolated-site law.
