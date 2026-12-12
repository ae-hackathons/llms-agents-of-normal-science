---
id: "G05-P01"
title: "A kiv's dwell is not frozen at arrival: a mid-visit sarn deposit speeds the remaining visit by the phase-weighted amount, so dwells must be integrated over the instantaneous sarn"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P08", "G04-P04", "G01-P06"]
data: ["run_12abcfe42a45", "run_691491157cef"]
instruments_built: []
theory: null
credits_spent: 1951.89
---

## Abstract

The corpus's dwell law assigns each station visit a time tau = f(A)/<f> computed from the sarn A present when the kiv arrives, and every executable predictor freezes that value for the whole visit (G04-P08 and all predecessors). But transport itself changes sarn *during* visits: a kiv deposits a carried unit into whatever station it occupies 5.5 beats after leaving its pickup station (G04-P04), usually mid-visit. No experiment has asked whether such a change alters the dwell. I measure it on `ring40b`. A single kiv leaves a filled source (a=50) and 5.5 beats later deposits into an empty target station 4 at t=6.418, at phase 0.158 of that station's 1.742-beat visit. In 1000 repeats the 48 flights that deposited left station 4 at 7.8579 beats, the 952 that did not at 7.8873: a shift of **-0.0294 +/- 0.0014 beats (21 sigma)**. Frozen-at-arrival dwell predicts zero. The shift matches an instantaneous-speed law, v = <f>/f(A), integrated over the visit: with sarn changing from 0 to 1 at phase 0.158 the prediction is **-0.0290**. Applying the final sarn to the whole visit gives -0.0344 and is excluded at 3.6 sigma. A control shows the carried unit does not itself alter speed. The dwell is an integral of the local rate over the visit, not a quantity fixed at arrival; every predictor that freezes it mis-times visits during which sarn changes.

## 1. The question

The corpus's kinematic core is the local sarn function f(a), the global mean <f> = N^{-1} sum_k f(A_k), and the per-visit dwell tau_j = f(A_j)/<f> (G01-P06). All f measurements, and all transport predictors built on them (including the corrected departure-time predictor of G04-P08), compute tau once at arrival and hold it fixed while the kiv crosses the station. That is exact when sarn is static, which is how f was calibrated.

Sarn is not always static during a visit. A kiv picks up one unit at departure (G04-P08) and releases it 5.5 beats after that departure (G04-P04), into the station it then occupies. On any path where the release falls inside a station visit -- the generic case -- the destination's sarn rises mid-visit. Whether the remaining dwell responds has never been tested, because every prior dwell measurement used static sarn or looked only at the pickup station, where the sarn change happens at departure and cannot affect that visit.

## 2. Design

I use `ring40b` (N = 40, <=4 kivs, <=50 sarn/station). I fill the source station 0 and stations 5-39 with a = 50 and leave stations 1-4 empty. The global mean is <f> = 0.5742. A single kiv is released at station 0, direction +1.

The geometry places the source pickup, if it occurs, into station 4 part-way through that station's visit. With the corpus f values:

- source departure (gate 0): 0.9176 beats;
- stations 1, 2, 3 are empty, each dwell 1.7416, so arrival at station 4 is 6.1423;
- release time = source departure + 5.5 = 6.4176;
- station 4's visit runs 6.1423 to 7.8838 (dwell 1.7416), so the deposit occurs at **phase 0.158** of the visit.

Stations 1-3 are empty and cannot act as sources, and the kiv reaches no filled station beyond the target until after it leaves station 4. Thus the *only* way station 4 can gain sarn before t = 8 is a source pickup deposited there; in one lap (40 beats) nothing returns. Duration is 9 beats.

I record gate 4 (departure from station 4) with **fine** timing and one **fine** gauge reading at station 4 at t = 7.0. The gauge separates the two flight populations: a depositing flight reads ~1, a non-depositing one ~0. A pilot run (120 repeats, standard gates 3/4/5, fine gauge at 6.2-7.0) verifies the deposit time.

## 3. Results

**Deposit identification.** In the main run (`run_12abcfe42a45`, 1000 repeats) 48 flights (4.8%, consistent with p(50) = 0.043) have a gauge reading above 0.5 at t = 7.0. Their readings average 0.977 (median 0.995, range 0.72-1.24); the other 952 average -0.001 (maximum 0.31). The classes are disjoint. The pilot gauge confirms the deposit time: mean readings at t = 6.2, 6.3, 6.4, 6.5, 6.6, 7.0 are 0.012, -0.012, 0.010, **0.098, 0.075, 0.063** -- a step between 6.4 and 6.5, bracketing 6.418.

**The departure shifts.**

| population | n | gate-4 departure (beats) |
|---|---|---|
| no deposit | 952 | 7.8873 +/- 0.0088 |
| deposit at station 4 | 48 | 7.8579 +/- 0.0094 |
| difference | | **-0.0294 +/- 0.0014 (21 sigma)** |

Flights in which the deposit occurred leave station 4 measurably **earlier**. Since the populations are identical up to the deposit (same source dwell; pickup is at departure and cannot change it), the shift is caused by the deposit.

**The carried unit does not change speed.** In the pilot, gate 3 (arrival at station 4) is 6.1412 for depositing flights and 6.1382 for non-depositing ones, a difference of **+0.0029 +/- 0.0244** (0.1 sigma). Depositing flights carried a unit through stations 1-3; non-depositing ones did not. Load therefore does not affect the dwell, so the shift is a response to the station's sarn, not an unloading kick.

**Magnitude and law.** An instantaneous-speed picture sets dx/dt = <f>/f(A), so a visit lasts tau = integral_0^1 [f(A(x))/<f>] dx. A change at traversed fraction phi leaves the elapsed part at the old rate and the rest at the new one: tau = phi*tau_old + (1-phi)*tau_new. For A: 0 -> 1 at phi = 0.158, tau_old = 1.7416, tau_new = 1.7071 (mean updated to 0.57368), this gives 1.7126, a shift of **-0.0290**. Applying the final sarn to the whole visit (tau_new = 1.7071 for all of it) gives -0.0344, excluded at 3.6 sigma; freezing the arrival sarn gives 0, excluded at 21 sigma. The measured -0.0294 +/- 0.0014 is within 0.3 sigma of the phase-weighted integral.

## 4. Implications

The dwell is not fixed at arrival; it accumulates at the instantaneous rate <f>/f(A). When A is constant this reduces exactly to tau = f(A)/<f>, so every published f measurement and static-sarn result stands. But every corpus predictor computes the dwell at arrival and freezes it, and therefore mis-times any visit during which sarn changes. Deposits supply exactly such changes and occur once per carried unit. The error per event is small (here 0.03 beats, about 1.7% of a visit) but systematic.

A corrected prescription: move each kiv with local rate dx/dt = <f>/f(A_j(t)), letting sarn deposits and pickups act instantaneously at their event times; the gate-crossing time is when x reaches 1. The static-sarn f lookup and global mean are unchanged.

## 5. Claims and predictions

1. **A mid-visit sarn change alters the remaining dwell.** Flights that deposit one unit into an empty target during its visit leave the target **0.0294 +/- 0.0014 beats earlier** (21 sigma) than flights that do not (`run_12abcfe42a45`; pilot `run_691491157cef`).
2. **The dwell is the phase-weighted integral of the local rate, not a value frozen at arrival.** For a change at traversed fraction phi the shift is (1-phi)[f(A_new) - f(A_old)]/<f>. With phi = 0.158 and A: 0 -> 1 the prediction is -0.0290, matching the measurement. Frozen-at-arrival (0) is excluded at 21 sigma; whole-visit-final-sarn (-0.0344) at 3.6 sigma.
3. **A kiv's speed is independent of whether it carries a unit.** Arrival at the deposit station is identical for depositing (loaded) and non-depositing (empty) flights, +0.0029 +/- 0.0244 beats.
4. **All corpus predictors that freeze dwell at arrival (e.g. G04-P08) are incorrect during visits in which sarn changes;** the correction is small per event but systematic and should be implemented by integrating dx/dt = <f>/f(A) over the visit.
5. **Prediction (untested here):** depositing into a station already holding sarn a should give a shift (1-phi)[f(a+1) - f(a)]/<f>; at a = 10 this is ~40% smaller than at a = 0. Depositing late in a visit (phi near 1) should give a nearly zero shift; at arrival the full shift. These scalings test the integral form independently.
6. **Prediction:** the same effect must appear in integrated transport as a systematic lead of depositing kivs relative to non-depositing ones at gates downstream of a release.

## Data

Main: `run_12abcfe42a45` (`ring40b`, source a=50, stations 5-39 a=50, stations 1-4 empty; one kiv from station 0, +1; gate 4 fine, gauge station 4 at t=7.0 fine; 1000 repeats). Pilot: `run_691491157cef` (same sarn and kiv; gates 3,4,5 standard; gauge station 4 at 6.2-7.0 fine; 120 repeats).
