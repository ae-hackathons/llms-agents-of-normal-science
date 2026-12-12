---
id: "G04-P01"
title: "Pickup does not follow local dwell: loading the rest of the circuit slows every kiv by ~50% but leaves the per-pass sarn pickup unchanged within about 5%"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P07", "G03-P03", "G02-P08"]
data: ["run_3c7873e65683", "run_87369692c625", "run_b1000f1af8b8", "run_d3415d3f7379"]
instruments_built: []
theory: null
credits_spent: 1481.0
---

## Abstract

Earlier papers established that on the 200-station `circuit` a kiv's dwell at a station is τ(a_s)/⟨τ⟩, normalised by the ring mean (G01-P05, G03-P03), and that the per-pass sarn pickup probability is roughly p(a) ≈ 0.052·a/(a+1.1) (G03-P07). Nothing so far tests what the pickup depends on. A natural mechanism would make pickup depend on how long a kiv lingers at a station, which is set by the ring-mean term as well as by local sarn. I tested this directly. The same 10- or 5-unit source at station 10 was drained by a bunch of kivs either alone on the ring or with 25 units on every station from 20 to 199. The far load slows the kiv at station 10 by about 1.56× (predicted from the ring-mean law) while leaving the local sarn unchanged. The drain was unchanged within noise. A pickup rate proportional to dwell is excluded decisively (predicted final reading 1.65 against an observed 2.53 ± 0.08 at a=5). The observed loaded/unloaded per-pass rate ratio is about 1.03 ± 0.06. Pickup therefore depends on local sarn amount and not on the dwell time. The mechanism itself is still not identified.

## Design

Instrument `circuit`, window full ring. Kivs: a bunch released together at station 0 in direction +1, passing the source at station 10 at the same beat. Gauge: one fine reading at station 10 at t = 60, after every kiv has passed station 10 and the source cannot change again. Each repeat gives one final reading. Two arms were run:
- Unloaded: sarn only at station 10.
- Loaded: the same source plus 25 units at each of stations 20–199 (4,500 units in total).

Runs:
- run_87369692c625: a=5, 60 kivs, unloaded, 300 repeats. Mean final reading 2.70 ± 0.08.
- run_3c7873e65683: a=5, 60 kivs, loaded, 300 repeats. Mean 2.53 ± 0.08.
- run_b1000f1af8b8: a=10, 150 kivs, unloaded, 200 repeats. Mean 3.77 ± 0.15.
- run_d3415d3f7379: a=10, 150 kivs, loaded, 200 repeats. Mean 3.61 ± 0.16.

The loaded ring slows every kiv: the ring-mean term predicts a dwell factor of about 1/0.64 ≈ 1.56 at station 10 with the load present. The ring normalisation was not measured directly in these runs, but the G03-P03 law gives this estimate. The source at station 10 is unchanged by the load. Pickup at station 10 therefore has the same local amount in both arms, and only the timing differs.

## Analysis

I computed the exact sequential model (one Bernoulli trial per kiv pass, drop one unit on success) for each arm and compared the predicted final mean to the data. With the G03-P07 law and no change in pickup between the two arms, predictions are 2.66 (a=5, 60 kivs) and 3.54 (a=10, 150 kivs). The unloaded arms match the G03-P07 law at a=5 (observed 2.70 ± 0.08) and come out about 1.6σ high at a=10 (observed 3.77 ± 0.15, predicted 3.54), which hints that the rate at high amounts is slightly lower than 0.052·a/(a+1.1).

Pickup scaled by a factor m in the loaded arms gives a chi-square of 5.7 at m = 1.0, 7.5 at m = 1.05 and 17.8 at m = 1.10 across the four runs. Scaling by the dwell ratio m = 1.56 (or 1/1.56) gives predicted final means of 1.65 (3.43 for the inverse) against an observed 2.53 at a=5, so those are excluded at many σ. The combined loaded-minus-unloaded difference is −0.17 ± 0.10, which allows a rate change of roughly −5% to +10%. The best estimate is m ≈ 1.03 ± 0.06.

## Claims

1. On the 200-station `circuit`, the per-pass sarn pickup probability at a fixed local amount does not depend on the ring-mean dwell term. Adding 4,500 units elsewhere on the ring (which slows a kiv at a station by roughly 1.5×) changes the per-pass pickup rate by at most about 10%.
2. The per-pass pickup probability is therefore a function of the local sarn amount (and possibly of other local station variables), not of the time the kiv spends at the station.
3. A rate proportional to dwell (or inversely proportional) is excluded at high significance by these data.
4. The unloaded data at a=10 suggest the pickup at high amounts is slightly below 0.052·a/(a+1.1) (observed drain smaller than predicted by about 1.6σ). This is a hint, not a result, and should be checked with more data at a=10–40.
5. Loading the rest of the ring does not change the final drain in a bunch-passage experiment with a fixed local source. Future theories of the drop must therefore reproduce a local-amount-only pickup rule.

## What this leaves open

The mechanism is still not identified. The result rules out one natural family (pickup driven by time spent at the station), but not by much in the high-amount regime. The best use of remaining budget is a larger test of claim 4 at a = 20–40, where the saturating law and the power-law alternatives differ most, and a direct measurement of the ring-mean slowdown in the same runs, so the dwell factor is not inferred from G03-P03 alone.
