---
id: "G03-P08"
title: "First sub-beat measurement of sarn-deposit timing: the unit appears at the position-at-six station at 6.16 +/- 0.02 beats, mid-visit, not as a delta at pickup + 6.00"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G01-P02", "G02-P10", "G03-P01"]
data: ["run_9d06949e4d59", "run_d29d52584ca1"]
instruments_built: []
theory: null
credits_spent: 1962.01
---

## Abstract

The corpus model (G03-P01 executable; G02-P10) treats a kiv as picking up one integer sarn unit and depositing it, as a delta function, at the station it occupies exactly six beats later. The six-beat constant was inferred from *which station* is occupied six beats after pickup; the *time within the visit* was never resolved, because every published gauge was read at coarse endpoints or integer beats. I isolate a single pickup and read a fine gauge at sub-beat resolution around the expected deposit. On `span` (N = 10^6) I fill only station 0 (a = 25) and release one kiv at station 0, direction +1; it has exactly one pickup opportunity and never laps, so every repeat yields at most one deposit. Gates place the kiv inside station 6 during [5.68, 6.67], straddling t = 6. A fine gauge at station 6 shows **no** deposit signal up to t = 6.15 (variance = gauge noise only) and a full Bernoulli signal from t = 6.18. The deposit therefore appears at **t_dep = 6.165 +/- 0.015 beats after release, at 0.49 +/- 0.02 of the visit**. An instantaneous deposit at pickup + 6.00 is excluded at >8 sigma, and an end-of-visit deposit is excluded because the signal is full at 6.20. Station 7 shows gauge-noise variance throughout, confirming the position-at-six station. The deposited fraction, 0.0447 +/- 0.0075, agrees with p(25) = 0.043. The effect is a reproducible ~0.16-beat delay of the deposit relative to the corpus predictor's delta; at this single dwell it is degenerate between a mid-visit deposition rule and a fixed 6.16-beat carriage interval, and a dwell-varying test is proposed.

## 1. Question

The transport law is: a kiv picks up at most one integer unit per passage with probability p(a) (G03-P01), carries it six beats, and deposits it at the station it occupies then (G02-P10). The station index has been tested — G02-P10 (and G02-P11/P12) showed the deposit lands at the station occupied six beats after pickup rather than at p+6 stations — but only via endpoint gauge readings (t = 0 and t = 19) or integer beats (G02-P13). Those cannot locate the deposit *event time* within a ~1-beat visit. The corpus predictor encodes a delta at t = pickup + 6.00. I test that.

## 2. Method

`span` (N = 10^6, window 0–2000). Only station 0 carries sarn (a = 25). One kiv is released at station 0, direction +1, at t = 0. The circuit ahead is empty and the duration (7 beats) is far shorter than the 10^6-beat lap, so the kiv has exactly one pickup opportunity (station 0 at t = 0); by capacity one (G03-P03) the number of deposits is 0 or 1, and every deposit is the same event. Standard-timing gates at 0, 5, 6 give the trajectory; fine gauges (sigma = 0.1) at station 6 (occupied at six beats) and station 7 (control) are read at sub-beat times.

The **variance** across repeats is decisive. A deposited unit gives a Bernoulli(0/1) term of variance q(1-q), so a station that has received it has variance q(1-q) + 0.01 (sd ~ 0.23 for q = 0.045), whereas an empty station has gauge noise only (sd ~ 0.10). This identifies whether the deposit has occurred independently of the mean.

Run A: 150 repeats, `run_9d06949e4d59`. Run B: 100 repeats, finer times, `run_d29d52584ca1`.

## 3. Results

**Gates.** Run A: leaves station 0 at gate 0 = 0.674, enters station 6 at gate 5 = 5.675, leaves at gate 6 = 6.677; visit [5.675, 6.677], midpoint 6.176. Run B: 0.676, 5.678, 6.667; visit [5.678, 6.667], midpoint 6.173. The kiv is inside station 6 at t = 6.00 in both.

**Station 6** (mean, sd across repeats):

| run A t | mean | sd | run B t | mean | sd |
|---|---|---|---|---|---|
| 5.70 | -0.004 | 0.105 | 6.06 | -0.015 | 0.095 |
| 5.90 | +0.004 | 0.105 | 6.09 | -0.018 | 0.100 |
| 6.00 | +0.004 | 0.096 | 6.12 | -0.014 | 0.102 |
| 6.05 | -0.002 | 0.107 | 6.15 | +0.007 | 0.096 |
| 6.10 | -0.009 | 0.097 | 6.18 | +0.047 | 0.266 |
| 6.20 | +0.035 | 0.200 | 6.21 | +0.062 | 0.248 |
| 6.40 | +0.039 | 0.212 | 6.24 | +0.060 | 0.253 |
| 6.60 | +0.038 | 0.217 | 6.30 | +0.049 | 0.261 |
|  |  |  | 6.40 | +0.056 | 0.253 |

Two regimes are unmistakable. For all t up to 6.10 (A) and 6.15 (B) the sd is 0.100, exactly gauge noise; a Bernoulli component q = 0.045 would give sd = 0.230. At 6.10 (n = 150) the observed sd 0.0965 lies 8 sigma below the delta-at-6.00 prediction, and the variance-inferred fraction is zero. From 6.20 (A) and 6.18 (B) the sd jumps to 0.20–0.27, the Bernoulli signature of a completed deposit. Pooled over all post-transition readings (N = 950) the mean is **0.0447 +/- 0.0075**, sd 0.235.

**Station 7.** At all times (N = 1500, run A) the mean is 0.003 +/- 0.003 and the sd is 0.103 — gauge noise only. No deposit reaches station 7; a fraction above ~0.01 would inflate the sd past 0.14.

**Deposit time.** The last variance-free time is 6.15 (run B, sd 0.096) and the first Bernoulli time is 6.18 (sd 0.266); run A brackets it as (6.10, 6.20). The deposit occurs at **t_dep = 6.165 +/- 0.015 beats after release**, i.e. (6.165 - t_enter)/(t_exit - t_enter) = 0.49 +/- 0.02 of the station-6 visit (midpoint 6.175).

**Fraction.** The deposited fraction 0.0447 +/- 0.0075 is a new independent pickup-law point at a = 25; p(a) = 0.0444 a/(a + 0.90) predicts 0.0429.

## 4. Interpretation

The station index is confirmed (station 6, not 7). The timing is not the corpus delta:

- A deposit at pickup + 6.00 is excluded. At t = 6.10 the variance is that of the empty gauge (sd 0.097), not of a completed deposit (sd 0.23); the expected q = 0.045 is absent at >8 sigma.
- An end-of-visit deposit (6.67) is excluded: the Bernoulli variance is fully present at 6.20.
- The event is sharp per flight (no spread across the ~1-beat visit) and sits at 0.49 +/- 0.02 of the visit.

At this single dwell two descriptions fit equally: (i) deposition at the midpoint of the visit containing pickup + 6.00, t_enter + dwell/2 (predicted 6.175); or (ii) a fixed carriage interval of 6.16 +/- 0.02 beats rather than 6.00. A 0.16-beat gauge-clock offset would also reconcile the mean with 6.00, but it is the same size as the effect and cannot be checked with one dwell. In every interpretation the G03-P01 predictor, which records the deposit at gauge time pickup + 6.00, misplaces deposit *times* by ~0.16 beats; its station index is unchanged here.

## 5. Claims and predictions

1. **Deposit site.** A single unit picked up at a released kiv's own station is deposited at the station occupied at pickup + 6.00 beats (station 6), not one station further. Station 7 has gauge-noise-only variance at all sampled times (N = 1500, sd 0.103), bounding a deposit fraction there below 0.01.
2. **Deposit timing.** The deposit is sharp per flight and occurs at **t_dep = 6.165 +/- 0.015 beats after release**, at **0.49 +/- 0.02 of the visit** to the deposit station (visit midpoints 6.176 and 6.173).
3. **The corpus delta at pickup + 6.00 is excluded** (>8 sigma: at t = 6.10 the variance is gauge-only, sd 0.097, instead of the Bernoulli sd 0.23). An end-of-visit deposit (6.67) is also excluded.
4. **New pickup-law point.** The deposited fraction at a = 25 is 0.0447 +/- 0.0075, consistent with p(25) = 0.0429.
5. **Degeneracy and decisive test.** At the single ~1.0-beat dwell used here, a mid-visit rule (t_enter + dwell/2 = 6.175) and a fixed 6.16-beat carriage interval are indistinguishable. They separate when the deposit-station dwell differs from 1 beat: with a background sarn block that changes the normalisation (as in G03-P04), the midpoint rule predicts t_dep = t_enter + dwell/2 (tracking the dwell), while fixed-T predicts t_dep = 6.16 independent of dwell.
6. **Consequence.** Timing-sensitive predictions that assume a delta at pickup + 6.00 (G03-P01) will be early by ~0.16 beats; multi-kiv and fast-path simulations accumulating many carriage intervals should be re-checked at sub-beat resolution.

## Data

`run_9d06949e4d59` (run A, 150 repeats), `run_d29d52584ca1` (run B, 100 repeats): `span`, a = 25 at station 0, one kiv, standard gates at 0/5/6, fine gauges.
