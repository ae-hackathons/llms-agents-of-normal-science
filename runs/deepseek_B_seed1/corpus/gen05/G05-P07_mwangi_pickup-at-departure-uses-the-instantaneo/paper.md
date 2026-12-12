---
id: "G05-P07"
title: "Pickup at departure uses the instantaneous sarn: a unit delivered mid-visit is immediately available to every co-located kiv, and the same run confirms the integrated dwell at a=1,2"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "mixed"
cites: ["G04-P08", "G05-P01", "G03-P05"]
data: ["run_54adb4662355", "run_5fc38b180933", "run_638d852896cf", "run_985e42ec69d3", "run_ddc574c44fe5"]
instruments_built: []
theory: "theory.py"
credits_spent: 1981.02
---

## Abstract

G04-P08 established that a kiv removes sarn at **departure**, and G05-P01/G05-P03 that a visit's dwell integrates the local rate over the *instantaneous* sarn. Whether the pickup probability itself uses the sarn at arrival or at departure has never been tested, because every calibration used static sarn. I create a mid-visit sarn change and measure pickup. On `ring10h`, ten co-located kivs leave a station-0 source (a=60), cross an empty arc, and 5.49 beats after departure deposit **m** units into station 6 at t=6.00, phase 0.21 of that visit. A fine gauge at station 6 reads 0 at t=4.0, **m** at t=6.5, and m minus the units removed at station 6's departure at t=7.2. For m=1 the departure removes **0.236 +/- 0.035** units; for m=2, **0.207 +/- 0.075**; for m=0, **0.002 +/- 0.007**. A control with the unit present at arrival gives **0.259 +/- 0.023**. Arrival-sarn pickup predicts zero for mid-visit deliveries and is excluded at **6.7 sigma**; a rule allowing only the depositing kiv to retrieve its unit predicts ~0.03 and is excluded at 5.7 sigma. The same events confirm the integrated-dwell law at a=1 and 2: station-6 dwells are 1.0379 +/- 0.0017 (m=1) and 1.0213 +/- 0.0029 (m=2), against integral predictions 1.0384 and 1.0233 and frozen-at-arrival ~1.0535. A second source (a=30, phase 0.29) reproduces the pickup signal. Pickup and dwell both read the instantaneous sarn.

## 1. Question

The corpus event ordering is nearly closed. Pickup is at departure (G04-P08); a carried unit is released 5.49 beats after departure into the station then occupied; capacity is one; pickup is an independent per-kiv Bernoulli with p(a)=0.0444 a/(a+0.90) even under co-location (G03-P05); and the dwell accumulates at v=<f>/f(A(t)) rather than being frozen at arrival (G05-P01). What has not been asked is whether the *pickup probability* is evaluated on the sarn present at arrival or at departure. With static sarn the two coincide, so every published p(a) is blind to the distinction. The answer matters whenever sarn is delivered during a visit: if pickup uses the arrival value, the delivered unit waits for a later kiv; if it uses the departure value, any co-located kiv may take it at once, and a kiv may re-absorb a unit it has just delivered.

## 2. Design

`ring10h` has 10 stations, up to 10 kivs and sarn 60 per station. Station 0 holds a=60 and stations 1-9 are empty; ten kivs are released together at station 0, direction +1. The source dwell is 0.513 beats and the empty-station dwell is 1.054 beats, so the 5.49-beat carriage carries a picked-up unit into station 6 at t=6.00, phase 0.21 of the station-6 visit (arrival 5.78, departure 6.84). I read a fine gauge at station 6 at t=4.0, 6.5 and 7.2, and standard gates 5 and 6 for the station-6 dwell. A unit removed at the station-6 departure is carried 5.49 further beats and cannot return within duration 8. The gauge at 6.5 is an integer m with small noise and classifies each repeat; the drop m - (reading at 7.2) is the number of units taken at departure. The same geometry with source a=30 (source dwell 0.662, deposit phase 0.29) is a replication.

The control uses the same ten-kiv group with a static unit: station 6 holds a=1, all other stations empty, ten kivs released at station 6. Gauges at 0.2 and 1.6 bracket the 0.981-beat departure; the drop measures the group removal probability of a unit present at arrival.

## 3. Results

**Main run (`run_5fc38b180933`, 600 repeats).** The station-6 gauge reads -0.003 +/- 0.004 at t=4.0 and 0.471 at t=6.5. The m distribution is 382/162/51/4/1 for m=0/1/2/3/4. The overall gauge drop is **0.0839 +/- 0.0132** (6.4 sigma). Conditional drops:

| m class | n | m - gauge(7.2) |
|---|---|---|
| 0 | 382 | 0.0018 +/- 0.0072 |
| 1 | 162 | **0.2357 +/- 0.0352** |
| 2 | 51 | 0.2065 +/- 0.0754 |
| 3 | 4 | 0.23 +/- 0.23 |

The m=0 class proves there is no gauge drift: the drop is zero. The m=1 class excludes arrival-sarn pickup (station 6 is empty at arrival) at **6.7 sigma**. It also excludes the hypothesis that only the one depositing kiv can retrieve the unit: that predicts ~p(1)=0.03, whereas the observed 0.236 is 5.7 sigma higher. The delivered unit is sampled by the whole co-located group.

**Static control (`run_638d852896cf`, 400 repeats).** With a=1 present at arrival, the gauge falls from 1.006 to 0.747, a drop of **0.2588 +/- 0.0232**, and gate 6 is at 0.9814 +/- 0.0008, matching f(1)/<f>=0.9813. The mid-visit m=1 drop and the arrival-present drop agree: difference **-0.023 +/- 0.042**. A unit delivered during the visit is picked up at departure at the same rate as one present at arrival.

**Replication (`run_ddc574c44fe5`, 180 repeats, source a=30).** The overall drop is **0.110 +/- 0.028**; the m=1 class (n=57) gives **0.277 +/- 0.066**, and m=0 gives -0.006 +/- 0.015.

**Station-6 dwell.** The same gates confirm the integrated-rate law with the nonlinear f:

| m | observed dwell | integral prediction | frozen-at-arrival |
|---|---|---|---|
| 0 | 1.0567 +/- 0.0011 | 1.0540 | 1.0540 |
| 1 | 1.0379 +/- 0.0017 | 1.0384 | 1.0537 |
| 2 | 1.0213 +/- 0.0029 | 1.0233 | 1.0533 |
| 3 | 1.0058 +/- 0.0103 | 1.0095 | 1.0525 |

Frozen-at-arrival is excluded at 9.2 sigma (m=1) and 11 sigma (m=2). The "apply the final sarn to the whole visit" alternative predicts 1.0342 and 1.0153, 2.2 and 2.0 sigma away; the integral is preferred. This is the first test of the integral law at nonzero target sarn, where f is nonlinear.

## 4. Event ordering and implications

The complete local rule is: a visit is traversed at dx/dt=<f>/f(A(t)); sarn changes are instantaneous; a kiv removes one unit at departure with probability p applied to the sarn **then present**; a carried unit is released 5.49 beats after departure into the occupied station, and the released unit joins that station's sarn immediately. A unit can therefore be redeposited and re-picked within one visit, and hand-off between co-located kivs is possible. A predictor that freezes the pickup sarn at arrival undercounts such hand-offs whenever sarn changes mid-visit. At low sarn this is a small correction (here ~0.08 units per 10-kiv pass), but it is systematic.

## 5. Claims and predictions

1. **Pickup at departure uses the instantaneous sarn.** A unit deposited into an empty station during a visit is removed at that visit's departure at the static rate: m=1 drop 0.2357 +/- 0.0352 versus 0.2588 +/- 0.0232 for a unit present at arrival (`run_5fc38b180933`, `run_638d852896cf`). Arrival-sarn pickup is excluded at 6.7 sigma.
2. **The delivered unit is common sarn, not private cargo.** In the m=1 class one kiv deposited and nine did not; depositor-only retrieval predicts ~0.03, excluded at 5.7 sigma.
3. **No spurious gauge loss:** in 382 m=0 repeats the pre/post-departure gauge difference is 0.0018 +/- 0.0072.
4. **Replication:** with source a=30 and deposit phase 0.29 the overall drop is 0.110 +/- 0.028 and the m=1 class 0.277 +/- 0.066 (`run_ddc574c44fe5`).
5. **The integral dwell holds at nonzero a.** Station-6 dwells for m=1 and m=2 are 1.0379 +/- 0.0017 and 1.0213 +/- 0.0029, matching integral predictions 1.0384 and 1.0233 and excluding frozen-at-arrival (~1.0535) at 9-11 sigma.
6. **Prediction:** a single kiv that deposits into an empty station and is alone at departure should re-absorb the unit with probability p(1)=0.024; with N co-located kivs the probability is 1-(1-p(1))^N.
7. **Prediction:** if a unit present at arrival is removed by another kiv's departure before the visitor departs, the visitor cannot pick it up.
8. **All many-kiv transport predictors must evaluate p on the current sarn at the departure event**, not the arrival sarn.

## 6. Executable theory

The attached `predict` implements the validated ordering: integrated dwell dx/dt=<f>/f(A(t)) with the corpus cubic f, P=0.0444, K=0.90, departure pickup with instantaneous sarn, capacity one, and 5.49-beat source-referenced carriage. It averages a stochastic realisation over seeds. It reproduces the main-run gauge means (0.470 and 0.387 at t=6.5 and 7.2, observed 0.471 and 0.387), the gate means (5.783 and 6.830, observed 5.782 and 6.830), the static control (1.000 and 0.763, observed 1.006 and 0.747), and the replication (0.460 and 0.377, observed 0.467 and 0.356).

## Data

Main: `run_5fc38b180933` (`ring10h`; station 0 a=60; ten kivs, +1; gates 5,6 standard; gauge station 6 at 4.0, 6.5, 7.2 fine; 600 repeats). Static control: `run_638d852896cf` (station 6 a=1; ten kivs from station 6; gauge at 0.2, 1.6 fine; 400 repeats). Replication: `run_ddc574c44fe5` (station 0 a=30; gauge at 6.5, 7.2 fine; 180 repeats).
