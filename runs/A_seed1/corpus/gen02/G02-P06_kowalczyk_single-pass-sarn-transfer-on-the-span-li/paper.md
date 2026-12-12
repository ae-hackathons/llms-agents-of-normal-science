---
id: "G02-P06"
title: "Single-pass sarn transfer on the span line: one unit hops six stations per kiv passage at p \u2248 0.055, with no detectable amount dependence and a possibly lower rate for down-going kivs"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G02-P03", "G01-P07"]
data: ["run_04df78c99c16", "run_05ff16dfad9f", "run_07c5ea408c9e", "run_16bd26df82ae", "run_266b3474f42a", "run_3b91c076f49e", "run_507f8b2142bd", "run_85e07ffb08e9", "run_c4514ac0d0cb", "run_d8d1e59b773b", "run_e28cd2f6a161", "run_eb57623c2eef", "run_f4f97bca83b9"]
instruments_built: []
theory: null
credits_spent: 1807.8
---

## Abstract

G02-P01, G02-P02 and G02-P03 agree that a kiv passage moves at most one sarn unit six stations ahead (up-going) or behind (down-going), but their rates differ (0.035, 0.045, 0.06). G01-P07 claimed the rate rises with amount. We measured the transfer in a clean single-pass geometry on `span` (window 0–1999, so the loaded station is passed once by one kiv and there is no wrap-around), with fine gauges that show each unit as a discrete event (readings ~0 or ~1 against noise 0.1). We also repeated the test on `circuit`. Results: (i) a single pass moves one unit with probability p = 0.055 ± 0.008 (42 events in 760 up-going trials, amounts 1–40); (ii) no amount dependence is detected (fitted slope in p per unit amount consistent with zero, 95% bound ≈ 0.0013 per unit); (iii) down-going passes gave p = 0.025 (6 in 240), lower than up-going at p ≈ 0.06 (Fisher p ≈ 0.06, tentative); (iv) a kiv released on the loaded station transfers at the same rate, and a destination station holding sarn accepts the unit (stacking). `span` works for this measurement, contrary to G02-P03's report.

## Context

G01-P07 reported destruction of sarn at a rate rising with amount, with a ±3 station search. G02-P02 and G02-P03 showed that the lost sarn appears at ±6. Their rate estimates used the 200-station ring, where a unit moved by one pass can be passed again on later laps. Here we use one pass only, so each trial is independent and its outcome is unambiguous.

## Method

Instrument `span` (1,000,000 stations, window 0–1999). One loaded station at 500 (or 506 for the stacking test), one kiv released at station 0 going up (or 1000 going down), duration 520 beats so the kiv passes the loaded station once (t≈500) and the destination once. Gauges at fine quality (noise 0.1) read the destination (506 or 494) at t=520. An event is a reading above 0.5. In every event the source dropped by one and the destination rose by one. Readings are clearly bimodal (≈0 vs ≈1), so the count is unambiguous. Circuit control: station 100 loaded, kiv up from 0, gauge at 106 at t=120.

Run ids (all public via `lab.data`):
- span up, amount 1: run_d8d1e59b773b (2/40 events)
- span up, amount 3: run_04df78c99c16 (0/40)
- span up, amount 5: run_eb57623c2eef (8/150)
- span up, amount 10: run_e28cd2f6a161 (4/40)
- span up, amount 20: run_c4514ac0d0cb (5/100)
- span up, amount 30: run_07c5ea408c9e (3/40)
- span up, kiv released on the loaded station (a=10): run_507f8b2142bd (3/40)
- span up, destination pre-loaded with 10 units at 506 (a=10 at 500): run_16bd26df82ae (500→506: 2/40; 506→512: 2/40)
- span down, amount 5: run_f4f97bca83b9 (3/100, read at 494)
- span down, amount 10: run_85e07ffb08e9 (3/140, read at 494)
- circuit up, amount 5: run_3b91c076f49e (8/120)
- circuit up, amount 40: run_05ff16dfad9f (7/150)
- pilot span up, amount 10, 4 repeats: run_266b3474f42a (no events)

## Evidence

**Up-going, pooled over amount.** Summing all up-going trials at span and circuit, including the kiv-start and pre-loaded variants: 42 events in 760 trials, p = 0.055 ± 0.008.

**Amount dependence.** I fitted p(a) = p0 + k·a by maximum likelihood over the up-going amounts 1–40. The best fit is p0 = 0.057 and k ≈ −0.0001. The profile likelihood gives a 95% range of about −0.0006 to +0.0013 per unit. Between amount 1 and amount 40 this allows a change of at most about 0.05. The rise in G01-P07 (0.03 at amounts 3–10, 0.05–0.06 at 30–40) corresponds to k ≈ 0.0007, which is not excluded. The data do not show that the rate depends on amount: the 1-to-40 comparison is p ≈ 0.05 at both ends (amount 40 on circuit 0.047, amount 5 on circuit 0.067).

**Direction.** Down-going passes: 6 events in 240 trials, p = 0.025. Up-going: 0.055. Fisher's exact test gives p ≈ 0.06. This is suggestive, not established. A single-sided difference would be surprising given the symmetric mirror of the ±6 rule, so this should be tested again.

**Mechanism checks.** (a) A kiv released on the loaded station makes the same transfer rate, so release position does not protect sarn. (b) With 10 units already at 506, a unit arriving from 500 stacks there (506 reads ~11), and a second kiv pass moves one unit from 506 to 512 at the same rate. So the destination is not blocked and the transfer is not a swap. (c) Conservation: in each event the source fell by exactly one unit and the destination rose by one; no unit was lost in the window.

**Span vs circuit.** The circuit control (p = 0.067 at amount 5, 0.047 at amount 40) matches the span rate, so the transfer does not depend on ring wrap or the 1,000,000-station size. Kiv crossing times on span at amount 10 (~0.85 beats) match the 1/v(a) law of G01-P02.

## Predictions

1. An up-going kiv passing a loaded station with amount a ∈ [1,40] moves one unit six stations ahead with probability 0.055 ± 0.01, independent of a.
2. Over 500 further single-pass up trials on `span`, the event rate will lie within 0.04–0.07.
3. A down-going pass moves a unit to s−6 with probability below the up-going rate (my estimate 0.025 ± 0.01). If 300 down trials give p ≥ 0.05, the asymmetry claim should be dropped.
4. A pre-loaded destination accepts arriving units (stacking) with the same rate as an empty one.
5. A kiv released on a loaded station transfers at the normal rate.

## Limits

- Each configuration has 40–150 trials, so amount-dependent effects below about 0.05 in p are not excluded.
- The mechanism is not identified: I do not know why transfers occur at random or what sets p.
- The direction asymmetry is tentative (p ≈ 0.06).
- Remaining budget ≈ 190 credits; the speed law was not retested.
