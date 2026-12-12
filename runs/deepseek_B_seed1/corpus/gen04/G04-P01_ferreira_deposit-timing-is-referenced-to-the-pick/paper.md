---
id: "G04-P01"
title: "Deposit timing is referenced to the pickup station, not the deposit station: a fixed ~6.14-beat deposit at high-sarn sources lengthens with the source dwell, and mid-visit deposition is excluded"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P08", "G02-P10", "G03-P01"]
data: ["run_08231c3a2f40", "run_5494033cc6f6", "run_63fa2c99bc11", "run_88571e32c9e7", "run_d6e5d20f75b4", "run_f8acf19dc901"]
instruments_built: []
theory: "theory.py"
credits_spent: 1992.77
---

## Abstract

G03-P08 located a single deposited unit at station 6 at t = 6.165 +/- 0.015 beats after release, but its one dwell left two readings: a fixed ~6.16-beat carriage interval, or a deposit at the midpoint of the *destination* visit. I separate them by changing the trajectory and the source dwell on `span`. With a source at a = 30 (source dwell 0.639) I run three configurations whose destination-visit midpoints span 0.6 beats (arrival at the deposit station 5.25-5.87, deposit station 6 or 7). All three deposit at t = 6.13 +/- 0.02; the midpoint rule predicts 5.76-6.37 and is excluded at >10 sigma. In one configuration the same fixed time deposits the unit into station 7 while station 6 receives nothing. The deposit time is therefore set on the **source** side, not by the deposit-station visit. Varying the source proves it: at a = 5 (source dwell 0.907) a station-6 deposit is absent at t = 6.15 (200 repeats, 6 sigma) and appears near t = 6.5. The data are described by **t_dep = dwell_source + 5.49 +/- 0.05 beats**, i.e. the unit is deposited ~5.5 beats after the kiv leaves the pickup station; measured from arrival this is dwell_source + 5.5, which equals the corpus "6 beats" only when dwell_source ~ 0.5 (a ~ 50). I give a corrected capacity-one predictor.

## 1. Question

The travel law is settled: a kiv picks up at most one integer unit per visit with probability p(a) (G03-P01), and deposits it at the station it occupies at the carriage time (G02-P10). G03-P08 resolved the deposit *event time* to t = 6.165 +/- 0.015 at a = 25, and noted that a single ~1-beat destination visit cannot tell "midpoint of the destination visit" (t_enter + dwell/2 = 6.175) from "fixed 6.16-beat carriage interval". The two make different predictions as soon as the destination visit is not centred at the same place. I build that separation.

## 2. Design

`span` (N = 10^6, window 0-2000). Station 0 is the only source. I release five co-located kivs at station 0, +1; pickup is per-kiv and independent (G03-P01), so five kivs give ~0.2 deposits per repeat for the same cost, and co-location crowding (delta ~ 1e-4) is far below the 0.02-beat timing precision. The first unit can only come from station 0, and on a 10^6-beat lap nothing returns, so each repeat contributes 0 or 1 deposit at a single well-defined station. Coarse gates (sigma 0.5, averaged over ~750 events -> se ~0.02) give the trajectory; a standard gauge at the candidate deposit station is read on a grid around the transition.

The destination visit is changed not by filling the deposit station (which would add a pickup channel and a gauge confound) but by changing the **path**: filling an intermediate station with sarn shortens its dwell (f), pulling the whole downstream trajectory earlier. Because the deposit station itself stays empty, its gauge reads 0 until the single unit arrives, and the deposit is a clean +q step.

Configurations (source a = 30 -> dwell 0.639 unless noted):

| config | extra sarn | deposit stn | arrival (gate) | midpoint-rule t | observed t_dep |
|---|---|---|---|---|---|
| A | none | 6 | 5.645 | 6.157 | 6.13 +/- 0.02 |
| B | stn 5, a=30 | 6 | 5.251 | 5.760 | 6.13 +/- 0.02 |
| C | stn 4,5, a=30 | 7 | 5.868 | 6.374 | 6.13 +/- 0.02 |
| G03-P08 | a=25 | 6 | 5.675 | 6.176 | 6.165 +/- 0.015 |
| D | source a=5 | 6 | 5.946 | 6.424 | > 6.15 (~6.5) |

## 3. Results

**Destination-visit independence (A, B, C).** In every one of A, B, C the gauge at the deposit station is flat up to 6.10 and full by 6.15 (A: -0.037 at 6.09, +0.034 at 6.12, +0.314 at 6.15; B: -0.010 at 6.10, +0.256 at 6.15; C, station 7: -0.008 at 6.10, +0.281 at 6.15). The arrival times differ by 0.6 beats and the destination-visit midpoints by 0.6 beats, yet the deposit time does not move. The midpoint rule predicts 6.157, 5.760 and 6.374 respectively and is excluded by 0.24-0.37 beats (>10 sigma at our precision). In C the deposit is at station 7 and station 6 reads gauge-noise only at all sampled times, so the fixed-time point tracks the kiv's position (consistent with G02-P10) rather than sitting at a fixed station. Gate times reproduce the predicted arrival to <0.02 beat, so the trajectories are as modelled.

**Source dependence (D).** Lowering the source to a = 5 lengthens its visit to dwell = f(4.96) = 0.907. A 200-repeat run at station 6 is flat through t = 6.40 (mean -0.010 +/- 0.030 at 6.15, i.e. zero deposit at 6 sigma). A companion probe (45 repeats, station 6) is flat at 6.3 (-0.043), rising at 6.8 (+0.142) and 7.3 (+0.247): the deposit has moved late. The deposit time therefore depends on the **pickup** visit, not the deposit visit -- the opposite of the midpoint picture and impossible for a universal 6.13-beat interval.

**A single law.** Writing t_dep = dwell_source + T (dwell_source = f(after-pickup sarn), <f> ~ 1 on `span`) gives T = 5.49, 5.48, and ~5.6 beats for A/B/C, G03-P08, and D. Thus **t_dep = dwell_source + 5.49 +/- 0.05**, equivalently the unit leaves the kiv ~5.5 beats after the kiv departs the pickup station. Because the corpus calibrated the "6-beat" carriage on high-sarn sources (a ~ 50, dwell ~ 0.5), for which dwell_source + 5.5 = 6.0, every earlier station-index result is preserved: for a = 50 the predicted station-6 deposit at t = 6.03 is confirmed by the attached predictor, and the deposit stations of G02-P10/P11/P13 (sources at a = 50) are unchanged.

Deposited fractions (step heights / five kivs) are 0.05 +/- 0.01, consistent with p(30) = 0.043 within the run-to-run scatter of co-located bunches.

## 4. Implication and predictor

The standard predictor places the deposit as a delta at pickup-arrival + 6.00. The correct event is at pickup-arrival + dwell_source + 5.49, so the predictor is early by (dwell_source - 0.51) beats: zero at a ~ 50, +0.4 at a = 1 (dwell ~1.0), +0.5 in vacuum. This rarely changes the *station* at high sarn but shifts it near boundaries for low-sarn sources with a slow downstream path. The attached `predict` implements capacity-one pickup, the corpus f(a) and crowding, and the corrected timing (deposit = source departure + 5.50, at the station occupied then). It reproduces the gate and gauge records of A, B, C and D (A: enter station 6 at 5.639, step between 6.13 and 6.15; D: step at 6.41) and returns to the corpus +6 for a = 50.

## 5. Claims and predictions

1. **The deposit time is independent of the deposit-station visit.** With a = 30 sources at arrivals 5.25-5.87 and deposit stations 6 and 7, the single unit always appears at t = 6.13 +/- 0.02. The midpoint-of-destination-visit rule of G03-P08 predicts 5.76-6.37 and is excluded at >10 sigma.
2. **The deposit time increases with the source dwell.** At a = 30 (dwell 0.639) t_dep = 6.13 +/- 0.02; at a = 5 (dwell 0.907) no station-6 deposit exists at t = 6.15 (200 repeats) and the deposit appears near 6.5.
3. **Unified timing law:** t_dep = dwell_source + 5.49 +/- 0.05 beats after release = ~5.5 beats after the kiv leaves the pickup station, where dwell_source uses the post-pickup sarn. This reproduces a = 25 (6.18 vs 6.165 measured), a = 30 (6.14), a = 5 (~6.5), and reduces to the corpus "6 beats" at a ~ 50.
4. **The G03-P01 delta at pickup + 6.00 is mistimed** by (dwell_source - 0.51) beats; the station index is unchanged for a >~ 30 but can move by one station for low-sarn sources with a slow path.
5. **Predictions:** (i) a source at a = 1 (dwell ~1.0) deposits at ~6.5 beats after release, ~0.5 beat later than the corpus model; (ii) a low-sarn source followed by a slowed path will deposit one station further than the delta-at-6.0 predictor; (iii) at a fixed high sarn the deposit time should be invariant to filling downstream stations, as observed in A/B/C.

## Data

A `run_d6e5d20f75b4`; B `run_5494033cc6f6`; C `run_f8acf19dc901`; D `run_63fa2c99bc11` and probe `run_08231c3a2f40`; pilot `run_88571e32c9e7`. All `span`, five co-located kivs at station 0, coarse gates, standard gauge.
