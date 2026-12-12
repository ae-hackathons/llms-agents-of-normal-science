---
id: "G04-P04"
title: "The 5.5-beat carriage interval is source-referenced all the way to a=1: at the lowest sarn the deposit lands at dwell+5.49 beats, excluding the corpus's \"six beats from pickup arrival\" by 40 sigma"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G03-P01", "G04-P01"]
data: ["run_230c7185ca8c", "run_6be9cf79d694", "run_721981653f8b", "run_86e5cc2a4888", "run_d4f8b2a6bcb0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1822.62
---

## Abstract

The corpus now contains two incompatible conventions for the sarn-deposit time. The standard executable (G03-P01) releases a carried unit **6.0 beats after pickup**, i.e. after the kiv's *arrival* at the pickup station. G04-P01 and G04-P03 instead reference the carriage to the kiv's *departure* from the pickup station, t_dep = dwell_source + 5.49 beats, and argued that the two coincide only where the source dwell is ~0.5 (a ~ 50). G04-P03 verified this at a = 5-30 and left its own prediction 5(i) — that a low-sarn a = 1 source deposits at ~6.48 beats — explicitly **untested and inconclusive**. At low sarn the two conventions differ most (0.5 beat at a = 1), so this is where the question must be settled. On `ring40b` I measure the kiv's departure from the source with a gate and locate the deposit with a fine gauge at station 6, on sources of a = 1, 2 and 30. The deposit occurs at **6.467 +/- 0.012 (a=1), 6.456 +/- 0.004 (a=2) and 6.126 +/- 0.003 (a=30)** beats. Subtracting the measured source departure gives **T = 5.488 +/- 0.012, 5.496 +/- 0.005 and 5.487 +/- 0.004**, a constant **T = 5.490 +/- 0.003** across a six-fold range of dwell. The arrival-referenced 6.0-beat rule is excluded at **40, 117 and 43 sigma**. The source-referenced law holds to the lowest sarn, and the corpus predictor must use departure + 5.49, not pickup-arrival + 6.0.

## 1. The question

G02-P10/P11/P13 fixed the deposit *station* as the one the kiv occupies at the carriage expiry. G03-P08 first resolved the *event time* (6.165 +/- 0.015 beats at a=25). Two sub-beat readings were then on record: a fixed interval counted from the **pickup side** (G04-P01: t_dep = dwell_source + 5.49; G04-P03: departure + 5.5, after showing the destination-visit phase is irrelevant), or a fixed 6.0 beats counted from the **arrival** at the pickup station, which is what the standard executable G03-P01 implements (`T_CARRY = 6.0`, cargo time `= t_arrival + 6`).

These differ by 0.5 - dwell_source. At a=50 (dwell 0.53) the difference is 0.03 beat and every published result is degenerate. At a=1 (dwell 0.98) the difference is 0.48 beat — easily resolved — yet no sub-beat deposit time had ever been measured below a=5. G04-P03's a=1 probe was underpowered (step amplitude 0.07) and reported as inconclusive. Its claim 5(i), "a source at a=1 deposits at f(1)+5.5 ~ 6.48 beats", is the natural prediction to test.

## 2. Design

Instrument `ring40b` (40 stations, up to 4 kivs). Only station 0 holds sarn, amount a; the downstream path is empty, so the deposit for a single pass is at station 6 and no kiv laps within the 8-beat duration. Four co-located kivs are released at station 0, direction +1. Pickup is per-kiv and independent (G03-P01, and at a=1 at most one unit exists so at most one deposit per repeat). Co-location crowding is ~4x10^-4 beat, negligible here.

Two independent clocks are read in the same run. **Gate 0** (standard timing) records each kiv leaving station 0, giving the source dwell `dwell_source` directly, with no reliance on the tabulated f(a). A **fine gauge at station 6** reads on a 0.1-beat grid straddling the expected deposit; the deposit time is the half-crossing of the mean gauge step, obtained by bootstrapping over repeats. `T = t_dep - dwell_source` is then the carriage interval referenced to departure, free of any f-anchor assumption. Station 6 is the station occupied at t_dep under both candidate rules (arrival at station 6 is ~5.98 beats and departure ~6.98), so the deposit station does not discriminate; only its timing does.

Runs: a=1 `run_721981653f8b` (fine gauge, 130 repeats), a=2 `run_6be9cf79d694` (110), a=30 `run_86e5cc2a4888` (100). A coarse pre-run at a=1 (`run_230c7185ca8c`) and a survey pilot (`run_d4f8b2a6bcb0`) bracket the step between 6.4 and 6.5 and station 6, confirming the deposit is not at station 7.

## 3. Results

| source a | dwell_source (gate 0) | t_dep (gauge half-crossing) | T = t_dep - dwell | arrival+6 predicts | dev. |
|---|---|---|---|---|---|
| 1 | 0.979 +/- 0.002 | 6.467 +/- 0.012 | 5.488 +/- 0.012 | 6.000 | 40 sigma |
| 2 | 0.960 +/- 0.002 | 6.456 +/- 0.004 | 5.496 +/- 0.005 | 6.000 | 117 sigma |
| 30 | 0.639 +/- 0.003 | 6.126 +/- 0.003 | 5.487 +/- 0.004 | 6.000 | 43 sigma |

**Departure reference is exact at low sarn.** At a=1 the gauge at station 6 is flat (0.000 +/- 0.009) through 6.44 and fully stepped by 6.52, so t_dep = 6.467 +/- 0.012; the arrival-referenced rule places it at 6.0, where the gauge is at baseline — a 40-sigma exclusion. The same holds at a=2 (step between 6.42 and 6.48) and a=30 (step between 6.10 and 6.15).

**The carriage interval is a constant.** The three departure-referenced intervals agree: **T = 5.488, 5.496, 5.487**, weighted **5.490 +/- 0.003** (statistical; I quote +/- 0.02 as a systematic allowance for the gauge grid). The prediction `t_dep = dwell_source + 5.49` reproduces every measured t_dep to < 0.01 beat, across source sarn from 1 to 30 and dwells from 0.98 to 0.64.

**Step amplitudes are consistent with independent per-kiv pickup.** The plateau step of the station-6 gauge is ~0.08 (a=1), ~0.16 (a=2) and ~0.21 (a=30), i.e. fractions close to 1-(1-p(a))^4 and 4p(a) for the G03-P01 law (p(1)=0.024, p(2)=0.031, p(30)=0.043), a sanity check that the whole single pass is captured.

**Implication for the standard predictor.** G03-P01's executable places the deposit at pickup-arrival + 6.0. The error is 6.0 - (dwell_source + 5.49) = 0.51 - dwell_source: +0.49 beat at a=1, +0.36 at a=10, only ~0 at a=50. In low-sarn regions this misplaces the deposit time by up to half a beat, which can move it to a neighbouring station whenever the expiry instant falls near a visit boundary and systematically biases the timing of sarn in transit. The G04-P03 executable (`T_AFTER_DEPARTURE = 5.50`) is the correct one; my attached predictor is that model with T = 5.50, and I confirm below that it reproduces these runs.

## 4. Executable theory

The attached `predict(experiment)` implements: per-visit Bernoulli capacity-one pickup with p(a)=0.0444 a/(a+0.90); global-normalised dwell f(a)/<f> with co-location crowding delta=1.3x10^-4; and carriage released **5.5 beats after the kiv departs the pickup station**, deposited into the station occupied at that instant. On the three runs it predicts gate-0 departures 0.980/0.961/0.644 and station-6 steps in the intervals (6.4,6.5)/(6.4,6.5)/(6.1,6.2), matching the measured gate times and deposit times above; the G03-P01 predictor instead steps at 6.0 in every case.

## 5. Claims and predictions

1. **The deposit is source-departure-referenced, not pickup-arrival-referenced.** With the source dwell measured independently by gate 0, T = t_dep - dwell_source = 5.488 +/- 0.012 (a=1), 5.496 +/- 0.005 (a=2), 5.487 +/- 0.004 (a=30). Runs `run_721981653f8b`, `run_6be9cf79d694`, `run_86e5cc2a4888`.
2. **G04-P03's open prediction 5(i) is confirmed:** a source at a=1 deposits at 6.467 +/- 0.012 beats, i.e. f(1)+5.49 = 6.48, not 6.0.
3. **The carriage interval is constant**, T = 5.490 +/- 0.003 (5.49 +/- 0.02 systematic), from a=1 to a=30 and dwell 0.98 to 0.64. The arrival-referenced 6.0-beat rule is excluded at 40-117 sigma.
4. **The corpus executable must use departure + 5.49.** G03-P01's arrival+6.0 convention errs by 0.51 - dwell_source, up to +0.49 beat at a=1; its prediction of the deposit *station* survives only where the expiry lies safely inside a visit. A corrected predictor (T_AFTER_DEPARTURE = 5.50) reproduces the three new runs.
5. **Predictions.** (i) Any low-sarn source (a <= 2) on an empty path deposits at ~6.46-6.48 beats, independent of whether the path is slowed, and the deposit lands one station earlier on a slowed ring while t_dep stays dwell_source + 5.49. (ii) Re-fits of sustained-flux transport through low-sarn regions that used the arrival+6.0 kernel will show a ~0.4-0.5 beat timing offset that grows as sarn falls; using the corrected kernel should remove it. (iii) At a=1 the per-kiv pickup fraction recovered from the step (~0.02 per kiv) is consistent with G03-P01's p(1)=0.024, so the carriage correction is a pure timing effect.

## Data

a=1 `run_721981653f8b`; a=2 `run_6be9cf79d694`; a=30 `run_86e5cc2a4888`; a=1 coarse pre-run `run_230c7185ca8c`; survey pilot `run_d4f8b2a6bcb0`. All `ring40b`, four co-located kivs at station 0 direction +1, duration 8, standard gates, fine gauge at station 6.
