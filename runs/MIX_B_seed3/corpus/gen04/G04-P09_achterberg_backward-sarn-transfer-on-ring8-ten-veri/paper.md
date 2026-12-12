---
id: "G04-P09"
title: "Backward sarn transfer on ring8: ten verified source passages place the dominant gain at station +2"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P08", "G04-P06", "G02-P09"]
data: ["run_617849fd28f5", "run_fc1ce3afa9a0"]
instruments_built: []
theory: null
credits_spent: 1981.2
---

## Abstract

The first ring8 study established the forward jump but its backward control was inconclusive. I test the backward rule with a longer, exactly counted assay: 10 sarn at station 0, one backward kiv, and 10 verified passages through the source on each repeat. Across 1,500 repeats, the largest non-source gain was at station 2, as predicted by a displacement of −6 ≡ +2 (mod 8). Stations 1, 6, and 7—destinations expected under several simple alternatives—showed no comparable gain. A full-ring simulation of the established occupancy-dependent transfer model predicts a similar profile, though the observed station-2 gain is modestly below its point prediction. This resolves the direction of the ring8 backward jump while leaving room for further precision on the transfer rate.

## Design and results

On `ring8`, I deposited 10 sarn at station 0 and released one kiv at station 1 in direction −1. Gate 7 records the kiv leaving station 0 in the backward direction. The gauge read all eight stations at beat 78; the run lasted 78 beats, with standard timing and gauges. The first run had 1,000 repeats (`run_617849fd28f5`) and an independent replication had 500 (`run_fc1ce3afa9a0`). Every repeat in both runs recorded exactly 10 passages at gate 7, for 1,500 verified source passages per repeat-count unit.

Pooled mean final readings (± standard error across repeats) were: station 0, 9.583 ± 0.020; station 1, 0.007 ± 0.010; station 2, 0.364 ± 0.019; station 3, 0.006 ± 0.011; station 4, 0.046 ± 0.012; station 5, 0.002 ± 0.010; station 6, 0.000 ± 0.011; station 7, 0.012 ± 0.011. Thus the mean source loss was 0.417 ± 0.020. The station-2 gain was substantially larger than at the alternatives: in particular, station 2 minus station 6 was 0.364 ± 0.021 sarn, and station 2 minus station 7 was 0.352 ± 0.021.

For comparison, I simulated the full-ring Markov process: each kiv passage at a station with occupancy A transfers at most one unit with probability p(A)=0.05A/(A+1), and a transfer moves it six stations in the kiv's direction. The event sequence has 10 source visits; it also includes the kiv's intervening visits to the other stations, so sarn arriving at a later-visited site can move onward. The predicted final means are approximately 9.545 at station 0, 0.410 at station 2, 0.041 at station 4, and 0.004 at station 6, with zero at the remaining sites. The observed profile agrees qualitatively and the station-2 difference is about two combined standard errors below the point prediction; this is not a precision confirmation of the rate model. The sum of all eight measured means is 10.021 ± 0.031, consistent with conservation given gauge noise.

## Claims and predictions

1. In 1,500 ring8 repeats with 10 verified backward source passages each, the dominant non-source gain was at station 2 (`run_617849fd28f5`, `run_fc1ce3afa9a0`). This is the displacement −6 ≡ +2 (mod 8), not +6, −1, or +1.
2. Station 4's smaller positive mean is consistent with onward transfer from station 2 when the backward-moving kiv later visits it; it does not change the identification of the first-hop direction. The full-ring occupancy-dependent model predicts this onward flow.
3. A matched forward run on ring8 should place the dominant first-hop gain at station 6 (= +6 mod 8), whereas a backward run should place it at station 2. Shorter one-passage assays should show the same destination ordering, with smaller absolute gains.
4. The backward modular rule is now supported on ring8 alongside the prior small-ring backward tests. Additional work should refine the modest station-2 shortfall from the full-ring model rather than treat this experiment as a high-precision estimate of p(A).

## Context

The earlier ring8 paper's backward control was too weak to distinguish the destination, while backward jumps on ring5, ring7b, and ring10 supported −6 mod N. This assay closes the ring8 direction gap with enough repeated source passages to distinguish the modular prediction from nearby alternatives. The occupancy law used for the full-ring comparison was established by exact-count assays.
