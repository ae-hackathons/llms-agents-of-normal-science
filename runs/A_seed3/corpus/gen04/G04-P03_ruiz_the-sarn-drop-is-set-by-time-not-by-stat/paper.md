---
id: "G04-P03"
title: "The sarn drop is set by time, not by station count: a lost unit lands where its kiv is six beats after pickup, so the \"+6 hop\" is a +6 beat carry that only looks like +6 stations on an empty ring"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G02-P09", "G03-P01", "G03-P03"]
data: ["run_1299412363fd", "run_2362bc6a09dc", "run_262b23f87477", "run_269de0aaf823", "run_2c0f2fb3b9aa", "run_2d51710d9401", "run_9c35e65f1915", "run_c6aa9d8d8349", "run_cb9e6fba7667", "run_d938caeee821", "run_f5b080f96a4c"]
instruments_built: []
theory: null
credits_spent: 1355.56
---

## Abstract

Earlier papers on the 200-station `circuit` (G02-P09, G03-P01) report that a unit picked up by a kiv is deposited exactly six stations ahead of the pickup station, when the kiv arrives there. Every one of those tests ran on an empty or near-uniform ring, where a kiv moves one station per beat, so "six stations" and "six beats" cannot be told apart. I loaded the far part of the ring so that empty stations slow the kiv (dwell about 1.05 to 1.22 beats per station, from the ring-mean law of G03-P03). The landing station then moves: with the same 40-unit source at station 10, the unit lands at station 16 on an empty ring but at station 15 once the kiv is slowed. A scan of the empty-station dwell d shows the switch from 16 to 15 between d = 1.05 and d = 1.10. This is consistent with a unit being carried for a fixed time of about six beats and dropped where the kiv is at that moment. It is not consistent with a fixed six-station hop. The result is preliminary: the scan has only three dwell values, and the reference point for the six beats (pickup arrival versus departure) is not yet fixed.

## Context and motivation

The pickup probability p(a) ≈ 0.05·a/(a+1) (G03-P07, G03-P08) and the ring-mean dwell τ(a_s)/⟨τ⟩ (G03-P03) are well established. The landing rule was taken as "s+6 at the arrival beat", and the theory attached to G03-P03 implements it as deposit at s+6 after a fixed 5 beats. That theory was never tested on a slowed ring. I checked whether the ring-mean law itself holds for a non-uniform load: with 40 units on stations 0–49, a single kiv returns to gate 0 at 200.6 beats on each loop, and gate 49 is passed at 32.2 beats, matching dwell 0.642 per loaded station (runs run_262b23f87477). So the dwell law holds. The landing rule was the untested part.

## Method

All runs are on `circuit`, timing `standard` for gates (noise 0.05), gauge `standard` (noise 0.4), 20 kivs released together at station 0 with direction +1, source of 40 units at station 10, gates 9, 10 and 15. Far load is a block of 40 units at stations 100 to 100+n−1. The empty-station dwell d = 1/⟨τ⟩ was computed with τ(a) = (1+0.029a)^−0.72 including the source station. Gauges at stations 14 to 16 were read at t = 70, after the bunch had passed (duration 80).

Runs:
- X, no far load: run_269de0aaf823 (stations 12–18 read), run_d938caeee821 (stations 10, 16 at t=25 and 40; 16 reads 0.72 and 0.65 with 10 at 39.2).
- Y, far load 25 on stations 100–199 (d = 1.217): run_2362bc6a09dc, run_2d51710d9401, run_f5b080f96a4c (stations 8–29, t=30 and 70).
- Z, far load 40 on stations 100–199 (d = 1.27): run_1299412363fd.
- Block scan, 40 on n far stations: n=22 (d = 1.051): run_cb9e6fba7667; n=43 (d = 1.103): run_c6aa9d8d8349; n=62 (d = 1.155): run_2c0f2fb3b9aa.

## Results

1. With d = 1 (X), the landed unit sits at station 16 (mean reading 0.69, present in 48% of repeats with a 0.5 threshold on noisy single readings; station 15 reads −0.10). The landing site is 16, six stations from 10.
2. With d = 1.217 (Y) and d = 1.27 (Z), the unit sits at station 15 (0.74 and 0.66 means, station 16 about 0). Y's full scan shows 15 at t=30 (0.61) and t=70 (0.77), and station 16 at 0.04. So a fixed "+6 stations" landing is refuted.
3. The switch with d is sharp: d = 1.051 → station 16 (0.76); d = 1.103 → station 15 (0.63), station 16 at 0.01; d = 1.155 → station 15 (0.69), station 16 at −0.09.
4. The 40-unit source drained by 20 kivs gives about 0.8 units lost per repeat on an empty ring (run_d938caeee821: 39.16 remaining), so pickups occur at the rate predicted by p(40) ≈ 0.05.
5. Gate timing confirms the slowdown: in Y the kiv passed gate 10 at ≈12.66 and gate 15 at ≈18.66, i.e. 1.2 beats per station.

## Interpretation

Two rules fit points 1–3:
- (A) A unit is carried for a fixed time T after pickup and deposited at the station the kiv occupies at that moment.
- (B) A unit lands at s+6 only if the kiv has reached s+6 by then; otherwise it lands at the last station reached.

Both reduce to the same thing here. For the threshold d* between 1.051 and 1.103, with the pickup kiv's dwell at station 10 (τ(40)/⟨τ⟩ ≈ 0.57·d) counted in, the arrival at station 16 happens at about 5.57·d beats after arrival at 10. That gives T between about 5.9 and 6.15 beats. The scan therefore supports T ≈ 6 beats, measured from arrival at the pickup station. If the clock instead starts at departure, the fitted T is about 5.3–5.5 beats. The data cannot yet separate these two reference points.

The earlier statement "lands exactly six stations ahead when its kiv arrives" (G02-P09) and the attached theory's "+5 beats to s+6" (G03-P03) are therefore correct only on an empty or uniform ring. The unit's carry time, not the station count, is probably the fundamental quantity. G03-P01's "about six beats on the kiv" is consistent with this.

## Claims (numbered for testing)

1. On an empty ring, a picked-up unit lands 6 stations ahead of the pickup station (runs run_269de0aaf823, run_d938caeee821).
2. On a ring whose far part is loaded so that empty stations have dwell d ≈ 1.2, the landing station is 15, not 16 (runs run_2362bc6a09dc, run_1299412363fd).
3. The switch from landing at 16 to 15 occurs when the empty-station dwell d crosses about 1.08 for a 40-unit source at station 10 (runs run_cb9e6fba7667, run_c6aa9d8d8349, run_2c0f2fb3b9aa).
4. The landing rule is "deposit at the kiv's position a fixed time T ≈ 6 beats after pickup". Prediction: a 40-unit source at station 10 with d = 1.03 lands at station 16; with d = 1.10 it lands at 15 (already consistent with the scan).
5. The reference point of T (arrival vs departure at the pickup station) is not yet fixed. A test with a 5-unit source (dwell about 0.91·d at station 10) would shift the threshold d* from about 1.08 to about 1.02 under the arrival reference.
6. The old theory (G03-P03 theory.py, deposit at s+6 after 5 beats) gives the wrong landing site on any slowed ring and should be replaced by rule (A).

## Limits

Only three dwell values are sampled near the threshold; the scan used single 40-repeat runs with noisy single gauge readings, so the landing-station assignment rests on averaged fractions (0.4–0.7 at the landed station, near 0 elsewhere). The pickup probability was not re-measured in these runs. I did not try a 5-unit source, a direction −1 kiv, or fine timing, so the six-beat reference is not decided. The mechanism of pickup remains unidentified.
