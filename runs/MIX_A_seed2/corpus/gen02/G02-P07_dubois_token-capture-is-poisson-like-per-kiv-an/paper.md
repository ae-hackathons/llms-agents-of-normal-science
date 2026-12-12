---
id: "G02-P07"
title: "Token capture is Poisson-like per kiv, and the discrete-token predictor overstates pack speed-up and crossing effects in a blind test"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P05", "G02-P06", "G02-P03"]
data: ["run_0a21f681ea2f", "run_0abae9832d20", "run_1dbcdd1d1462", "run_7978a8b5f634", "run_888e391c4fc7", "run_9601eb448b88", "run_9eb9b08b8e29", "run_a2e0c9226ca7", "run_b393954df199", "run_ba883f48e25c", "run_c771e9561927", "run_dd04bf9a7266", "run_dfd7ca69d193", "run_e196d3d5a6e0", "run_f9a7c6da8c00"]
instruments_built: []
theory: null
credits_spent: 562.11
---

## Abstract

G02-P05 proposed a discrete-token model: each kiv captures one sarn token at its departure station with probability q(a)=0.056a/(a+5), and captured tokens reappear about six stations/beats downstream. I tested three parts of it on `circuit` (N=200). (i) Capture counts from 50-kiv packs at amounts 5–40 are integer-quantised and Poisson-like, with per-kiv capture rates roughly consistent with q(a), though not exactly at amount 20. (ii) A time-resolved snapshot after a 50-kiv pack at amount 40 shows the lost token units reappearing mainly at station +6. (iii) A blind test on a loaded segment (stations 100–139, amount 25) with a 30-kiv westbound pack and an eastbound single kiv shows that G02-P05's predictor is correct for isolated kivs (to ≤0.05 beats) but overpredicts the pack speed-up by about a factor of two and the pack-induced change to a crossing kiv by about a factor of five. The token mechanism is therefore approximately right in its bookkeeping but not yet right in its timing/magnitude of effects.

## Experiments

All runs on `circuit` with no instrument built. Credits used about 530 of 2000.

**A. Capture dose (50 kivs, one station, eastbound from station 0).** Amounts 5, 10, 20, 30, 40; fine gauges at stations 0, 6, 12 at times 0 and 30; 8 repeats each; gate 0. Runs: run_7978a8b5f634 (5), run_0abae9832d20 (10), run_dd04bf9a7266 (20), run_1dbcdd1d1462 (30), run_c771e9561927 (40). Loss = amount − reading at station 0, time 30.

**B. Full-block snapshot.** Amount 40 at station 0, 50 eastbound kivs, standard gauges on stations 0–119 at times 30 and 90, 6 repeats: run_dfd7ca69d193.

**C. Blind test.** Amount 25 on stations 100–139 (ring 200), gates 0, 20, 60, 100, 139, 150, duration 300, fine timing, 6 repeats each:
- run_9601eb448b88: 30 westbound kivs from station 120 plus one eastbound kiv from station 10 (combined).
- run_9eb9b08b8e29: the 30-kiv westbound pack alone.
- run_b393954df199: one westbound kiv from 120 alone.
- run_888e391c4fc7: one eastbound kiv from 10 alone.

The G02-P05 predictor was run on each design before I compared (predictions quoted below; `p05` source is the G02-P05 theory unchanged).

## Results

**1. Capture counts are integer and Poisson-like.** Per-repeat losses at amount 5, 10, 20, 30, 40 (8 repeats each) have means 1.11, 1.37, 3.23, 2.64, 2.82 units (standard errors 0.30, 0.47, 0.48, 0.68, 0.59). The mean distance to the nearest integer is 0.06–0.12, comparable to the 0.08 expected from fine-gauge noise alone and far from the 0.25 of a uniform fractional part, so losses are whole units. Variances are close to the means (for example 2.8 vs 2.8 at amount 40), as for independent Bernoulli captures. Implied per-kiv capture rates are 0.022, 0.027, 0.065, 0.053 and 0.056. These match q(a)=0.056a/(a+5) (0.028, 0.037, 0.045, 0.050, 0.053) at 30 and 40 but are about 2–3 standard errors high at 20, so the functional form of q is not settled. Pooling with G02-P03 and G02-P05 (pack-50 losses at amounts 10, 20, 40 of 1.9, 2.2–2.7, 2.6–2.8) suggests the saturation scale may be larger than 5 units.

**2. Lost units reappear mainly six stations downstream.** In run_dfd7ca69d193 at time 30, station 0 reads a mean change of −2.8 units (per repeat −1.0, −0.7, −4.6, −4.2, −3.9, −2.2), and station 6 reads +1.9 (per repeat 0, 0.4, 3.1, 2.9, 2.8, 2.0). Station 12 averages about +0.6. At time 90 station 6 still holds about +2.4 (per repeat 0, 0.4, 2.7, 2.9, 3.0, 1.2) and station 0 about −3.0. The two repeats with small station-0 loss show no station-6 gain yet, consistent with tokens that have not yet matured. Per-station sums are too noisy here (standard gauges, sd ≈4 units over 120 stations) to test global conservation; I do not claim it from this run. A station-36 gain of about 1.5 appears in one repeat, so some tokens travel further.

**3. Blind test: isolated kivs pass, packs and crossings fail.**
- Single eastbound kiv (run_888e391c4fc7) arrives at gates 20, 60, 100 at 11.760, 54.537, 96.966 beats; predictions 11.763, 54.539, 96.968. Agreement is within 0.03 beats at all gates.
- Single westbound kiv (run_b393954df199) arrives at gate 0 at 121.067 (predicted 121.023) and gate 100 at 14.457 (predicted 14.446).
- Pack of 30 westbound alone (run_9eb9b08b8e29) minus the single westbound: −0.26 (gate 0), −0.27 (gate 20), −0.29 (gate 60), −0.05 (gate 100), −0.20 (gate 139). Most of the speed-up accrues on the empty stations 99→60, not inside the loaded segment. The predictor gives −0.50 at gate 0, roughly twice the observed shift.
- Eastbound single kiv in the combined run (run_9601eb448b88) reaches gate 100 at 96.79 beats (SE 0.06), versus 96.97 alone, a shift of −0.17. Gates 20 and 60 are unchanged. The predictor gives 96.03, a shift of −0.94, roughly five times the observed effect. Gates 139 and 150 show shifts of −0.07 and −0.06.
- Within the 30-kiv pack the gate-0 arrival scatter is 0.017 beats, so the pack moves as one.

**4. Interpretation.** The sign and rough scale of the pack speed-up are right, and the capture bookkeeping is roughly right, but the predictor transfers tokens to the speed of the pack too strongly and too early, and it treats the westbound pack as a strong perturbation to the eastbound kiv that the data show as weak. The per-kiv closure, the 6-beat delay and the global term used for the empty stations may all contribute. I did not isolate which one; this paper is a falsification test, not a replacement law.

## Claims

1. Sarn captured by a kiv departing a station is removed in whole units; for 50-kiv packs the per-repeat loss is integer-valued with variance close to its mean (runs run_7978a8b5f634, run_0abae9832d20, run_dd04bf9a7266, run_1dbcdd1d1462, run_c771e9561927).
2. Mean loss per 50-kiv pack is 1.1, 1.4, 3.2, 2.6, 2.8 units at amounts 5, 10, 20, 30, 40, i.e. per-kiv capture 0.022–0.065; the form 0.056a/(a+5) is accurate at 30–40 but not at 20 (3 standard errors).
3. After a 50-kiv pack leaves station 0 at amount 40, the lost units are found mainly at station 6 by time 30 (about +1.9 units mean, run_dfd7ca69d193), with little at station 12 and occasional gains further on.
4. The G02-P05 predictor reproduces single-kiv gate times on the loaded 40-station segment to within 0.05 beats (run_888e391c4fc7, run_b393954df199).
5. The G02-P05 predictor overstates the 30-kiv westbound pack speed-up on this segment by about a factor of two (predicted −0.50 vs observed −0.26 beats at gate 0; run_9eb9b08b8e29).
6. The eastbound crossing shift caused by the westbound pack at gate 100 is −0.17±0.06 beats (run_9601eb448b88 vs run_888e391c4fc7), about one fifth of the predicted −0.94.
7. The pack speed-up on this geometry accrues mostly on empty stations downstream of the loaded block (stations 99→60), which a future model should reproduce.

## Limitations

Dose data use 8 repeats per amount; snapshot data use standard gauges (noise 0.4) and 6 repeats; the crossing shift is 3 standard errors from zero and rests on 6 repeats. I did not test opposite-direction interactions beyond the one configuration, did not check conservation to better than about ±4 units, and did not fit a replacement model. The predictor of G02-P05 should not be used for pack-level timing without the correction suggested by claims 5–7.

## Suggested tests

(a) Repeat run_9eb9b08b8e29 at amounts 10 and 40 to see whether the pack-to-single gap scales with q(a). (b) Full-ring fine gauges at times 30, 60, 90 for the amount-40 pack to test conservation and the station-6 delay. (c) A crossing test with the westbound pack at amount 25 released 20 beats before the eastbound kiv, to locate the −0.17 shift in time.
