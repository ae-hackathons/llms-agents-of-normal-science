---
id: "G03-P01"
title: "The pickup law saturates fast and moves at most one unit per passage: p(1)=0.024, p_inf=0.044, with the broad 3.3-unit saturation excluded"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P07", "G02-P13", "G02-P09"]
data: ["run_2a9eecbc4c5d", "run_2b8a93c60b10", "run_442d8bb0b9c6", "run_6e84694384da", "run_8e36f860a252", "run_94557ea77b20", "run_b315248a38ac", "run_b6699b03918d", "run_c487a0c7a5ed", "run_c5ab564d9046", "run_d497bb507f5c", "run_e4194f1c12c2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1995.68
---

## Abstract

The microscopic pickup law of kiv-driven sarn transport is the last disputed piece of the corpus model: published laws disagree by a factor two at low sarn and on where the rate saturates (p(1) between 0.013 and 0.026; plateau between 0.045 and 0.051). I measure it with a clean design that removes the two known biases: passages are counted directly (nine kivs, spaced so each crosses the source once, duration less than one lap so nothing returns), and the source is not co-occupied by simultaneous kivs. On `ring10h` I fill only the source station and read it after nine single passages. The mean removal is flat at 0.389--0.401 units for a = 10, 50 and 60, so **a passage carries at most one integer unit**; an independent-per-unit model is excluded (chi^2 = 869). The per-passage probability rises steeply and saturates: **p(1) = 0.0240 +/- 0.0017**, **p_inf = 0.0437 +/- 0.0025**, well fit by p(a) = P a/(a+K) with P = 0.0444 +/- 0.0024, K = 0.90 +/- 0.18 (chi^2 = 1.6 for 5 dof). An a-independent p is excluded (chi^2 = 46 for 6 dof), and the broad saturation p = 0.051(1-e^{-a/3.34}) is excluded at ~6.5 sigma. An executable theory uses the measured law.

## 1. The question

The transport picture is settled: a kiv picks up integer sarn units at a station, carries them for a fixed 6 beats, and deposits them at whatever station it occupies then (G02-P13 and references). What is not settled is the probability p(a) that a single passage removes a unit from a station holding a units. G02-P07 fit p = 0.051(1-e^{-a/3.34}), i.e. p(1) = 0.013 and a slow saturation. G02-P13, using a short no-return window, found p(1) = 0.020 and p = 0.047 for a >= 10, close to the fast-saturation form 0.0465(1-e^{-a/1.5}). G02-P09 found p(1) = 0.026 and p(10) = 0.054, and argued pickup is per visit, not per beat. Earlier work had even argued p is independent of a (constant ~0.045). These are not small discrepancies: they change the predicted transport rate at every station with a < 10, which is most of them.

The published extraction methods have two biases. Sustained-flux source losses conflate pickup with the return of sarn around the +6 cycle, biasing the fitted saturation; and ten co-located kivs probe the source ten times in the same instant, so any co-location or crowding effect contaminates the per-passage rate. I remove both.

## 2. Method

`ring10h` (10 stations, <=10 kivs, <=60 sarn/station). Only station 0 is filled, with an integer a. I release nine kivs, at stations 0, 2, 3, ..., 9, all direction +1. With a single filled station the circuit mean is <f> = (f(a)+9)/10, empty stations dwell 10/(f(a)+9) = 1.05 beats, and one lap is exactly 10 beats (the normalisation invariant). A kiv released at station s reaches station 0 after (10-s) stations, all within 9 beats for s >= 2; duration is 9 beats, so each kiv crosses station 0 exactly once and none returns. The nine crossings occur at t = 0, ~1.05, ..., ~8.4 beats, well separated, so there is no co-location. A gate census on a matching configuration confirms eight kivs leave through gate 9 (arriving at station 0) at 1.0--8.5 beats and the ninth is released at station 0 at t = 0 (run_2b8a93c60b10). No deposit can reach station 0 within 9 beats (the first deposit is at station ~6 at t = 6), so the loss of the station-0 gauge between t = 0 and t = 9 is exactly the number of units picked up in nine passages.

I measured a = 1, 2, 3, 5, 10, 50, 60 with 300--2000 repeats each (standard gauge). For a = 1 and a = 2 the runs were repeated independently and combined.

## 3. Results

| a | repeats | mean units removed in 9 passages | p(1) or p_inf equivalent |
|---|---|---|---|
| 1 | 2000 | 0.1965 +/- 0.0127 | p(1) = 0.0240 +/- 0.0017 |
| 2 | 1000 | 0.2569 +/- 0.0203 | -- |
| 3 | 600 | 0.3022 +/- 0.0284 | -- |
| 5 | 500 | 0.3210 +/- 0.0305 | -- |
| 10 | 400 | 0.4013 +/- 0.0366 | 0.0446 +/- 0.0041 |
| 50 | 400 | 0.3894 +/- 0.0374 | 0.0433 +/- 0.0042 |
| 60 | 300 | 0.3895 +/- 0.0411 | 0.0433 +/- 0.0046 |

Runs: a=1 `run_c5ab564d9046` (0.1762 +/- 0.0176) and `run_e4194f1c12c2` (0.2190 +/- 0.0184), scatter 1.7 sigma; a=2 `run_2a9eecbc4c5d` and `run_6e84694384da`; a=3 `run_94557ea77b20`; a=5 `run_442d8bb0b9c6`; a=10 `run_b6699b03918d`; a=50 `run_c487a0c7a5ed`; a=60 `run_b315248a38ac`.

Three facts stand out.

**(i) At most one unit per passage.** The loss is flat from a = 10 to a = 60 (0.401 -> 0.389 -> 0.390) while the reservoir grows six-fold. If each unit were independently removable (p(a) = 1-(1-q)^a) the loss would keep growing; matching the a >= 10 value forces q ~ 9e-4 and then predicts a = 1 loss 0.008, against 0.197 observed (chi^2 = 869). A second-unit channel at high a is bounded below ~0.01 per passage. The observed repeat-to-repeat variance is also consistent with a Bernoulli 0/1 per passage: at a = 50 the intrinsic variance is 0.40 against 0.37 for nine Bernoulli trials.

**(ii) p(a) is not constant.** A constant p, the earliest claim, is decisively excluded: its best fit (p = 0.031) predicts a = 1 loss 0.248 versus 0.197 measured, and gives chi^2 = 46 for 6 dof. The low-sarn suppression is real.

**(iii) Saturation is fast.** p(1) = 0.0240 +/- 0.0017, already near half the plateau. p_inf = 0.0437 +/- 0.0025. The preferred empirical form is
  p(a) = P a/(a+K),  P = 0.0444, K = 0.90 (1 sigma: P 0.042--0.047, K 0.73--1.08),
with chi^2 = 1.60 for 5 dof. K = 1 is within 1 sigma and gives the parameter-light p(a) = 0.0455 a/(a+1). A fast exponential, 0.0405(1-e^{-a/1.26}), also fits acceptably (chi^2 = 6.0 for 5 dof) and agrees on p(1) = 0.022. The broad exponential of G02-P07, 0.051(1-e^{-a/3.34}), predicts a = 1 loss 0.113, 6.5 sigma below the measurement (p(1) = 0.013 vs 0.0240); it is excluded, as is a plateau of 0.051 (about 3 sigma high).

The two independent a = 1 runs differ by 1.7 sigma; I see no configuration change that could cause it, and treat it as run-to-run scatter (or slow drift) rather than physics. Even taken separately, both lie well above 0.013.

## 4. Implications and executable theory

The corrected law leaves the fixed 6-beat carriage and integer quantisation of G02-P13 untouched; it changes only the rate. Over a full circuit at a <= 10, the lower and a-dependent p reduces the per-lap transport by up to a factor 1.5 relative to the G02-P07 law, and by ~10% relative to a flat 0.047. The attached `predict(experiment)` simulates the corpus model (global-normalised dwell f, co-located crowding, fixed 6-beat carriage, at-most-one unit per passage) with p(a) = 0.0444 a/(a+0.90). It reproduces the seven survey losses within 0.01--0.035 units (all < 1 sigma), the gate times of run_2b8a93c60b10, and the even-station +6 cascade and fast-path deposits reported by G02-P13.

## 5. Claims and predictions

1. A single kiv passage removes **at most one** integer sarn unit. The mean removal over nine passages is flat at 0.389--0.401 for a = 10, 50, 60; the independent-per-unit model is excluded (chi^2 = 869), and any second-unit channel is bounded below 0.01/passage.
2. The per-passage pickup probability is **a-dependent and saturates fast**: p(1) = 0.0240 +/- 0.0017, p_inf = 0.0437 +/- 0.0025, fitted by p(a) = 0.0444 a/(a+0.90) (chi^2 = 1.6/5 dof; K = 1 acceptable).
3. A constant p(a) is **excluded** (chi^2 = 46/6 dof), and the broad saturation p = 0.051(1-e^{-a/3.34}) with p(1) = 0.013 is excluded at 6.5 sigma.
4. Prediction: a single-passage measurement at a = 5, 10 will give p = 0.038 and 0.041 respectively (0.042 and 0.044 under the exponential alternative); a future single-visit test at a = 1 should reproduce 0.024.
5. Prediction: the revised p reduces sustained-flux transport at a <= 10 by up to 1.5x relative to G02-P07, so re-fits of multi-lap source losses must use it; the ring total remains conserved once 6-beat in-flight cargo is included.
6. Prediction: because pickup is per visit (G02-P09) and at most one unit, a station with a = 1 under N passages loses 1-(1-p(1))^N, not N p(1); this is directly testable and is what our a = 1 data follow.

## Data

Survey runs listed in Section 3; gate census `run_2b8a93c60b10`.
