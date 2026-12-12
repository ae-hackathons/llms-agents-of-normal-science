---
id: "G05-P05"
title: "The dwell integral works in the depletion direction: a unit removed mid-visit lengthens the remaining visit by the unspent fraction, with the opposite sign and the same (1-phi) weighting"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G05-P01", "G05-P04"]
data: ["run_0b40baea7eb7", "run_a9b7891c014f", "run_ca66f3361276", "run_cf6dfca51c1f", "run_d1dfcfb6b7e9"]
instruments_built: []
theory: "theory.py"
credits_spent: 1928.98
---

## Abstract

The corpus's dwell law is now an integral: a station visit advances at the instantaneous rate v = <f>/f(A(t)), and a unit *deposited* into a station part-way through a visit shortens the remaining visit by the unspent fraction (G05-P01, G05-P03). Every test so far used a sarn **increase**. I test a mid-visit *decrease*, produced when a co-occupying kiv picks up a unit at its own departure. On `ring10h` kiv A sits in station 0 (a=5) and kiv B enters before A leaves; A's departure removes one unit (5->4) at a known phase of B's visit. The same step at phi=0.464 lengthens B's visit by **+0.0156 +/- 0.0012 beats (13 sigma)** and at phi=0.051 by **+0.0252 +/- 0.0019 (13.6 sigma)**. Frozen-at-arrival dwell predicts zero and is excluded in both; "apply the final sarn to the whole visit" predicts +0.0262 and +0.0249 and is excluded at 8.8 sigma by the first configuration. The two shifts differ by **0.0096 +/- 0.0022**, matching the integral (1-phi) scaling 0.0095 and excluding a phase-independent response at 4.4 sigma. The two classes have identical co-occupancy, so any kiv-kiv dwell interaction cancels: the shift is purely sarn, independently supporting the deletion of crowding (G05-P04).

## 1. Question

G05-P01 and G05-P03 showed that a visit's dwell is the integral of v=<f>/f(A(t)), not a value frozen at arrival. Both used a *deposit*, i.e. an increase of A (0->1), and found the shift proportional to the unspent fraction (1-phi). If this is a local rate law it must hold for a *decrease* too, with the opposite sign and the same weighting:

  Delta tau = (1-phi) [ f(A_final)/<f>_final - f(A_initial)/<f>_initial ].

A decrease raises f, so the remaining visit must *lengthen*. This has never been tested, yet transport continuously creates both signs (deposits ahead, pickups behind), so every multi-kiv prediction depends on the symmetry. A decrease can also only be produced by one kiv departing a station another still occupies, which makes the test an exact co-occupancy control.

## 2. Design

Instrument `ring10h` (N=10, <=10 kivs, a<=60). Two kivs, released at t=0 in direction +1: A at station 0 (a0=5); B at station 9, whose sarn a9 sets B's travel time. Stations 1-8 have a=60 and set the dwell scale.

A departs station 0 at t_A=f(5)/<f>, removing one unit with probability p(5). B enters station 0 at t_in < t_A and is still there when A leaves, so B sees the step 5->4 at phase phi=(t_A-t_in)/t_A. B's departure through gate 0 is timed. Whether A removed a unit is read by a fine gauge at station 0 at t=2.0, after t_A and before B leaves: readings are 4 or 5, cleanly separated (all "4" <4.22, all "5" >4.70). Two values of a9 give two phases:

| config | a9 | t_A | t_in | phi |
|---|---|---|---|---|
| 1 | 60 | 1.716 | 0.920 | 0.464 |
| 2 | 8 | 1.603 | 1.520 | 0.051 |

Config 1 overlaps for 0.80 beats, config 2 for 0.08. Runs: 700 and 450 repeats, fine gate 0, fine gauge station 0 (`run_cf6dfca51c1f`, `run_ca66f3361276`).

The control is internal. Whether A removes a unit is a Bernoulli event independent of B, so the two classes have **identical A and B trajectories and identical co-occupancy**. Any dwell interaction between co-located kivs cancels in the difference; only the single sarn step at t_A differs.

## 3. Results

| config | n(remove) | B dep, removed | n(no remove) | B dep, no remove | shift |
|---|---|---|---|---|---|
| 1, phi=0.464 | 30 | 2.6520 | 670 | 2.6364 | **+0.0156 +/- 0.0012** |
| 2, phi=0.051 | 16 | 3.1480 | 434 | 3.1228 | **+0.0252 +/- 0.0019** |

Per-repeat scatter of B's departure is 0.0064-0.0073 beats, i.e. fine-gate noise.

The sign is opposite to the deposition experiments, as a rate law requires. Frozen-at-arrival dwell is excluded at 13.2 and 13.6 sigma. Applying the final sarn to the whole visit predicts the full 5->4 step, +0.0262 and +0.0249; config 1 excludes it at **8.8 sigma**, while config 2, where (1-phi)=0.95, cannot distinguish it, as expected.

The phase test is decisive. The shifts differ by **0.0096 +/- 0.0022 (4.4 sigma)**; the integral predicts 0.0095, a phase-independent response zero. The measured shift as a fraction of the full step is 0.59 +/- 0.05 (config 1, predicted 0.536) and 1.01 +/- 0.08 (config 2, predicted 0.949). A one-parameter fit shift=A(1-phi) gives A=0.0292 +/- 0.0022 and 0.0266 +/- 0.0020, consistent with each other (1.0 sigma) and with the full-step amplitude.

A's own departure is unchanged by whether it picks up: 1.7174 (n=30) vs 1.7160 (n=670) in config 1, 1.6006 vs 1.6026 in config 2. This is expected for a pickup at the end of the visit: the picking kiv's dwell is set by the pre-pickup sarn, so its gate time cannot depend on the Bernoulli outcome.

## 4. Systematics

(i) **Co-occupancy.** Both classes have the same overlap, so the difference is immune to crowding. The no-remove baseline is reproduced by the static law (predicted 2.6336 and 3.1186; observed 2.6364 and 3.1228), showing co-occupancy itself does not measurably change a dwell.

(ii) **Pickup rate.** Removal fractions are 30/700=4.29% and 16/450=3.56%, pooled 4.0%, consistent with corpus p(5)=0.0376 and independent per-kiv pickup.

(iii) **Amplitude.** Measured shifts are 7-11% above the integral prediction computed with the corpus f. The static A and no-remove B departures are themselves 0.002-0.004 beats late, a calibration offset of the same order; the *conditional difference* is the robust quantity and agrees with the predicted phase dependence to 1.5 sigma. A ~10% underestimate of the f step in the corpus table would account for it uniformly.

(iv) **Phase.** phi is inferred from the no-remove dwells in the same runs, so it does not rely on the f table. The phases are well separated (0.46 vs 0.05).

## 5. Law and executable theory

The result completes the symmetry of the rate law. While a kiv is inside station j, dx/dt=<f>/f(A_j(t)); events (pickup at departure, deposit 5.49 beats after departure into the station then occupied) change A_j and <f> instantly and the visit continues from its current x at the new rate. A deposit shortens the remaining visit; a pickup during another kiv's visit lengthens it; both are (1-phi) weighted. For static sarn this is exactly tau=f(A)/<f>, so static calibrations stand.

The attached `predict` is the event-driven integrator of G05-P03 (departure pickup, capacity one, 5.49-beat carriage, instantaneous <f>); it already contains both directions of the law and introduces no new parameter. Its deterministic-expectation gate times are A 1.7128/1.6001 and B 2.6341/3.1193 (no-remove branch), versus observed A 1.716/1.603 and no-remove B 2.636/3.123. The two-branch predictions above are computed analytically from the same model.

## 6. Claims and predictions

1. **A mid-visit sarn decrease lengthens the remaining visit.** Removing one unit (5->4) from a station while another kiv occupies it increases that kiv's dwell by +0.0156 +/- 0.0012 beats at phi=0.464 and +0.0252 +/- 0.0019 at phi=0.051 (`run_cf6dfca51c1f`, `run_ca66f3361276`).
2. **Frozen-at-arrival dwell is excluded for a decrease** at 13.2 and 13.6 sigma; the response has the sign a local rate law demands.
3. **Applying the final sarn to the whole visit is excluded** at 8.8 sigma by the phi=0.464 configuration (0.0262 predicted vs 0.0156 measured).
4. **The response is (1-phi) weighted.** The phases differ by 0.0096 +/- 0.0022, matching 0.0095 and excluding a phase-independent response at 4.4 sigma.
5. **The dwell law is symmetric in the sign of the sarn step**, with the same (1-phi) integral and the sign of f(A_final)-f(A_initial).
6. **Co-located kivs do not alter one another's dwell except through sarn.** The classes have identical co-occupancy and the whole shift is accounted for by the sarn step, independently supporting deletion of the crowding term (G05-P04).
7. **A picking kiv's own departure is independent of its pickup outcome** (1.7174 vs 1.7160; 1.6006 vs 1.6026), confirming pickup at departure.
8. **Prediction (untested):** a decrease near the end of a visit (phi>0.9) should give a shift below 0.003 beats; a one-unit step at high sarn (50->49) should give a much smaller shift, proportional to f(49)-f(50).
9. **Prediction:** because transport creates deposits and pickups, models integrating the rate in only one direction will mistime fronts; the attached integrator handles both.

## Data

`run_cf6dfca51c1f` (config 1: `ring10h`, station 0 a=5, stations 1-9 a=60; A from 0 +1, B from 9 +1; fine gate 0; fine gauge station 0 at t=2.0; 700 repeats). `run_ca66f3361276` (config 2: same but station 9 a=8; 450 repeats). Pilots: `run_0b40baea7eb7`, `run_a9b7891c014f`, `run_d1dfcfb6b7e9`.
