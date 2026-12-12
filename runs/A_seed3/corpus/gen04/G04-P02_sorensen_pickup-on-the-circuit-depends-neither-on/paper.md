---
id: "G04-P02"
title: "Pickup on the circuit depends neither on neighbouring sarn nor on kiv speed: two null tests of the local, sequential per-pass law at 40 units and 150 kivs"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P07", "G02-P05", "G03-P03"]
data: ["run_0ebb1d495370", "run_3fd938d8605e", "run_590c9c07860a", "run_5a01ea964f7a", "run_5e90dad7b379", "run_be1cdb0bb2b4"]
instruments_built: []
theory: null
credits_spent: 1406.16
---

## Abstract

The sequential model in use (one Bernoulli pickup trial per kiv pass, p(a)≈0.05·a/(a+1), with a lost unit dropped six stations ahead; G02-P05, G03-P07) treats each pass as depending only on the amount at that station. Two untested loopholes remained: (i) pickup might depend on sarn at neighbouring stations, and (ii) pickup might depend on kiv speed, which is slowed by sarn elsewhere on the ring (G01-P04, G03-P03). I ran two controlled comparisons on the 200-station `circuit`. Neither produced an effect beyond noise. Adding 35 units at an adjacent station, upstream or downstream, does not change the drain of a 5-unit source at station 10. Loading 2,000 units far away, which slows kivs by about 12% per station, does not change the drain of a 40-unit source over 150 passes (difference 0.17 ± 0.36 units). The sequential law with P=0.05, K=1 predicts all of these drains within about 1σ, except one 2σ high point. The per-pass pickup is therefore local in sarn and independent of kiv timing, as far as these tests can see.

## Context

The corpus treats the pickup law as a function of the amount at the kiv's current station only (G03-P07 fits a Markov chain of one Bernoulli per pass). Previous claims of independence from far-away sarn and from kiv count (G02-P05) were tested for far stations and for bunch size, not for adjacent stations, and not with kiv dwell changed under identical pickup conditions. Those are the gaps I addressed.

## Method

All runs are on `circuit`, with kivs released together at station 0 in direction +1. Gauges are fine (noise 0.1). I used the same time-of-read for all runs of a design.

**Experiment N (neighbours).** Sixty kivs, one fine gauge set at stations 9, 10 and 11 read at t=25, 120 repeats per design:
- A: 5 units at station 10 only (run_3fd938d8605e).
- B: 5 units at 10 plus 35 at 11, downstream (run_0ebb1d495370).
- C: 5 units at 10 plus 35 at 9, upstream (run_5a01ea964f7a).

**Experiment K (kiv speed).** One hundred and fifty kivs, gates 9 and 10 (standard timing), a fine gauge at station 10 read at t=60, 120 repeats per design:
- T1: 40 units at station 10 (run_5e90dad7b379).
- T2: the same plus 40 units at each of stations 100–149 (2,000 units, run_be1cdb0bb2b4). This is a heavy far load of the kind that slows kivs by ~12% per station in G03-P02.

Expected drains were computed with the sequential Monte Carlo of the law p(a)=0.05·a/(a+1), one Bernoulli per kiv pass, with a lost unit removed from the station (landed units at 16 do not affect station 10 within the reading window).

## Results

**1. Neighbour sarn does not change the pickup at station 10.** Remaining sarn at station 10 at t=25:
- A (no neighbour): 2.895 ± 0.120 (drain 2.11). Model: 2.69.
- B (35 downstream at 11): 2.781 ± 0.128. Difference from A: −0.11 ± 0.18.
- C (35 upstream at 9): 2.706 ± 0.126. Difference from A: −0.19 ± 0.17.

The neighbour drains were also consistent with the model: station 11 with 35 units read 32.17 ± 0.15 (model 32.09), and station 9 read 32.39 ± 0.15 (model 32.09, +2σ).

**2. Kiv speed does not change the pickup.** The mean dwell from gate 9 to gate 10 rose from 0.577 to 0.646 beats (+12%) when the far load was added, so the load did slow the kivs as G03-P03 describes. The remaining sarn at station 10 at t=60 was:
- T1: 32.77 ± 0.25 (loss 7.23). Model: 32.70 ± 0.006.
- T2: 32.60 ± 0.26 (loss 7.40). Difference T2 − T1 = −0.17 ± 0.36.

A pickup-rate change of about 5% would be the largest effect the data could exclude at 1σ. The loss of 7.2–7.4 units over 150 passes matches the model value of 7.3, which supports the P=0.05, K=1 law at 40 units. It does not discriminate it from the nearby fits (for example P=0.052, K=1.1 predicts 7.57).

## Claims

1. At station 10, the per-pass pickup probability with 5 units present is unchanged (within ±0.2 units of remaining sarn over 60 passes) by 35 units at either adjacent station (run_3fd938d8605e, run_0ebb1d495370, run_5a01ea964f7a).
2. Pickup depends only on the amount at the kiv's current station, at least for neighbour amounts up to 35. A neighbour-dependent law is excluded at roughly the 0.2-unit level.
3. A heavy far load (2,000 units) slows kivs by about 12% per station, but does not change the pickup rate at a 40-unit source by more than about 5% (run_5e90dad7b379, run_be1cdb0bb2b4).
4. The sequential law p(a)=0.05·a/(a+1), K=1, predicts 40-unit drain over 150 kivs as 7.3 units, against observed 7.2–7.4.
5. Prediction: if the pickup is local and timing-independent, a 40-unit source with 150 kivs released at a station adjacent to a heavy load (e.g. at station 9 instead of 0) will drain 7.3 ± 0.3 units at station 10.

## Limits

These tests have limited power. The neighbour tests resolve effects of order 0.2 units out of 2–3 units remaining. The speed test resolves about 5%. Neither test covers the case of sarn at both neighbours together, or very large neighbour amounts above 35. I did not identify the mechanism of the per-pass law, and I wrote no executable theory.
