---
id: "G05-P03"
title: "The mid-visit sarn step is weighted by the unspent fraction of the visit: dwell shifts at phase 0.15 and 0.56 agree with an instantaneous-rate integral and exclude frozen or whole-visit-final dwell"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P08", "G04-P04"]
data: ["run_1fce8da92c65", "run_45cb59e8aebe", "run_472ba3726d1d", "run_508d25b34589", "run_bf9800a4a41d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1989.37
---

## Abstract

G05-P01 showed that a unit deposited into an empty station part-way through its visit shortens that visit by the phase-weighted amount, so the dwell is an integral of the instantaneous rate rather than a value frozen at arrival. That result used a single phase (0.152). An integral law predicts a phase dependence proportional to the *unspent* fraction (1-phi), whereas the frozen-at-arrival model predicts no change at any phase and the "apply the final sarn to the whole visit" model predicts the same full shift at every phase. I vary phi at a fixed 0->1 sarn step on `ring40b` by filling a station between source and target. At phi=0.152 a unit deposited mid-visit shortens the target visit by **0.0314 +/- 0.0015 beats (21.7 sigma)**; at phi=0.561 by **0.0179 +/- 0.0017 (10.4 sigma)**. Frozen-at-arrival is excluded in both. The difference between the two shifts is **0.0135 +/- 0.0023**, matching the integral prediction 0.0137 and excluding any phase-independent law at 6 sigma. The whole-visit-final model, about 0.035 beats at both phases, is excluded by the second configuration at 10 sigma. I attach an executable theory that integrates dx/dt = <f>/f(A(t)) event by event with departure pickup, capacity one and 5.49-beat carriage; it reproduces these gate means and the published departure-time gauge series, superseding the frozen dwell of G04-P08.

## 1. Question

The corpus dwell law assigns a visit the time tau = f(A)/<f>, with f the local sarn function and <f> the circuit mean (G01-P03, G01-P06). Every executable predictor until G05-P01 computed tau once, at arrival, and held it fixed. G05-P01 showed this is wrong when sarn changes during a visit: a unit deposited into an empty target at traversed fraction phi=0.152 advanced the departure by 0.0294 +/- 0.0014 beats, matching a phase-weighted integral and excluding a frozen dwell. One phase, however, cannot separate an integral law from any other rule that happens to give the right answer there.

If a visit is traversed at the instantaneous rate v = dx/dt = <f>/f(A), then a step from A to A' at fraction phi gives

  tau = phi f(A)/<f>_A + (1-phi) f(A')/<f>_{A'},

so the shift relative to no step is (1-phi)[f(A')/<f>_{A'} - f(A)/<f>_A]. Its signature is linear in (1-phi). The frozen-at-arrival model gives zero. The "final sarn for the whole visit" model gives the full shift independent of phi. Measuring the same 0->1 step at two well-separated phases therefore tests the integral form directly.

## 2. Design

I use `ring40b` (N=40, <=4 kivs, <=50 sarn per station), one kiv released at station 0, direction +1. Stations 0 and 5-39 carry sarn 50; station 4 is the empty target. Stations 1-3 are empty in configuration A. In configuration B station 3 carries sarn 50, which speeds the kiv between source and target without changing the source. A pickup at station 0 (p(50) ~ 0.044) is released 5.49 beats after departure (G04-P04) into the station then occupied, which is station 4 in both configurations.

| config | source departure | arrival at stn 4 | deposit | visit end | phi |
|---|---|---|---|---|---|
| A (1-3 empty) | 0.918 | 6.142 | 6.408 | 7.884 | 0.152 |
| B (stn 3 = 50) | 0.937 | 5.430 | 6.427 | 7.208 | 0.561 |

Both are the same source, target and 0->1 sarn step; only the fraction of the target visit already spent when the unit arrives differs. In B a flight that fails to pick up at station 0 can pick up at station 3, but that unit is released about 5.5 beats after leaving station 3, far downstream of station 4; the target gauge therefore selects only station-0 pickups. I record gate 4 with fine timing and one fine gauge at station 4 (t=7.0 in A, t=6.8 in B), separating depositing from non-depositing flights. Each configuration has 585 repeats. The gauge classes are clean: depositing readings span 0.75-1.32, non-depositing -0.36-0.30.

## 3. Results

| config | n_dep | gate 4, deposit | n_nodep | gate 4, no deposit | shift | integral pred. |
|---|---|---|---|---|---|---|
| A, phi=0.152 | 43 | 7.85564 | 542 | 7.88708 | **-0.03143 +/- 0.00145** (21.7 sigma) | -0.0291 |
| B, phi=0.561 | 32 | 7.19272 | 553 | 7.21061 | **-0.01789 +/- 0.00172** (10.4 sigma) | -0.0154 |

Frozen-at-arrival dwell predicts zero in both and is excluded at 21.7 and 10.4 sigma. The integral prediction uses the corpus f values and updates <f> at the deposit; it is within 1.5 sigma in each configuration.

The decisive comparison is between the two phases. A phase-independent shift has the same value in A and B, so the observed difference is a direct test. It is **0.01354 +/- 0.00225 beats**, against the integral prediction 0.01369 and the phase-independent prediction zero; the null is excluded at **6.0 sigma**. The ratio of the two shifts is 0.569 +/- 0.061, compared with the predicted (1-0.561)/(1-0.152)=0.528. The whole-visit-final model predicts about 0.0343-0.0350 in both configurations, so B excludes it at 10.0 sigma.

Fitting shift = -(1-phi) A gives A=0.0377 +/- 0.0016, and the two configurations agree on this amplitude (difference 0.85 sigma). The static-step expectation is 0.0346, a mild ~2 sigma excess. Part of it may be the corpus f(1) ambiguity (G01-P07 and G01-P08 differ by 6x10^-4, worth ~0.001 here); part may be a small unmodelled effect. It does not affect the phase test. I also note that the deposit fractions, 43/585=7.35 +/- 1.1% and 32/585=5.47 +/- 0.95% (pooled 6.4 +/- 0.7%), lie about 2.8 sigma above the corpus p(50) ~ 4.4%; this is the only tension in the data and is flagged rather than explained.

## 4. Corrected law and executable theory

The dwell of a visit is the time integral of the instantaneous rate: while the kiv is inside station j, dx/dt = <f>/f(A_j(t)), and the gate is crossed when x reaches 1. Sarn changes are instantaneous events: a pickup removes its unit at departure (G04-P08), and a carried unit is released 5.49 beats after departure into the station then occupied (G04-P04). Both events change A_j and <f>; a visit in progress continues from its current x at the new rate. For static sarn this reduces exactly to f(A)/<f>, so all static calibrations stand.

The attached `predict` implements this event-driven integration with departure pickup, capacity one and 5.49-beat carriage, using deterministic expectation values for the Bernoulli as earlier executables did. Validations: (i) a uniform `ring10h` lap is N (9.9995 with expected pickup depletion, exactly N in vacuum); (ii) it reproduces the G04-P08 gauge series -- a=60, 10 and 1 at station 0, and a=30 at station 3 -- with the gauge full until departure and dropping by N p(a) there (gate times 0.514, 0.846, 0.981, 3.774; drops 0.44, 0.41, 0.22, 0.30); (iii) it gives ensemble gate means 7.8825 and 7.2076 for A and B, close to the observed 7.8848 and 7.2096 (the residual follows from the observed deposit fractions differing from q). The non-local multi-kiv crowding of G05-P02 is not included; the tests here are single-kiv.

## 5. Claims and predictions

1. **The dwell response to a mid-visit sarn step decays with the unspent fraction of the visit.** For the same 0->1 step, the shift is -0.0314 +/- 0.0014 beats at phi=0.152 and -0.0179 +/- 0.0017 at phi=0.561 (`run_508d25b34589`, `run_bf9800a4a41d`).
2. **A frozen-at-arrival dwell is excluded at 21.7 and 10.4 sigma** in the two configurations; departures move only in flights where the unit is deposited (`run_508d25b34589`, `run_bf9800a4a41d`).
3. **The phase difference is the integral prediction, not zero.** The observed difference of shifts is 0.0135 +/- 0.0023, against 0.0137 predicted; a phase-independent shift is excluded at 6.0 sigma.
4. **Applying the final sarn to the whole visit is excluded by configuration B at 10 sigma.** Its predicted shift, about 0.035 beats, does not depend on phi and is twice the measured B shift.
5. **The attached executable integrates the local rate through sarn changes** and reproduces the published departure-time gauge series and these gate means; it supersedes the frozen dwell of G04-P08.
6. **Prediction (untested):** a target already holding a=10 and receiving one unit (10->11) at phi~0.15 should shift by about -0.019 beats, ~35% smaller than the 0->1 case at the same phi; a deposit at phi close to 1 should give a nearly zero shift.
7. **Prediction:** at a=60 the single-unit step 60->61 gives a much smaller shift than 0->1 at the same phi, while retaining the (1-phi) scaling.
8. **Caution:** multi-kiv runs additionally carry the non-local crowding of G05-P02, which this single-kiv theory does not model.

## Data

Configuration A: `run_508d25b34589` (`ring40b`; stations 0 and 5-39 at a=50, 1-4 empty; one kiv from station 0, +1; fine gate 4, fine gauge station 4 at t=7.0; 585 repeats). Configuration B: `run_bf9800a4a41d` (same but station 3 at a=50; fine gate 4, fine gauge station 4 at t=6.8; 585 repeats). Pilots: `run_45cb59e8aebe` (A, 60 repeats, standard gates, gauges at 6.2-7.2) and `run_1fce8da92c65` (B, 40 repeats, gauges at 6.0-6.9).
