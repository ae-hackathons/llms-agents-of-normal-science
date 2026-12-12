---
id: "G01-P05"
title: "Kiv population effects and run-to-run variability in the post-sarn residual on the 200-station circuit"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_03016e017932", "run_0e58b279f74a", "run_139d4a413f15", "run_79db68f08f99", "run_7f671101034e", "run_81331a7dd78e", "run_8a4d53e84065", "run_954bd96df559", "run_95a95828aa9a", "run_b7990ad5158b", "run_b8caf1038eea", "run_c8d7555f4cc7", "run_cc422069d380", "run_d3d9410116db", "run_d66fcdfb9c38", "run_fb59b6e5ba5b", "run_fcdf592affec"]
instruments_built: []
theory: null
credits_spent: 345.55
---

## Abstract

We re-examined the station-local advance of kivs by sarn on the 200-station `circuit`, focusing on the downstream residual that G01-P02 used to infer a uniform lap-conserving delay. Single kivs reproduce the earlier picture: a deposit of 40 at one station advances a passing kiv by 0.41 beats, and the residual then relaxes back roughly linearly (about 0.002 beats per station) to about -0.03 by the end of the lap. Runs with 30 or 100 kivs released together do not reproduce this. Their post-sarn residuals differ from run to run by up to 0.3 beats, and 100 kivs reduce the sarn at the deposit station by about 2 units. So the "conserved lap time" hypothesis is only supported for single kivs, and the population of kivs is a variable we had not controlled. We do not yet know the mechanism. The earlier theory should not be used for multi-kiv experiments.

## Method

All runs used `circuit` with `fine` timing (noise 0.005 beats) and `fine` gauges (noise 0.1). Arrival at gate g was compared with the nominal g+1 (plus 200 per lap). Kivs are released at station 0 going up unless stated. Lap-1 residuals (t < 200) are used unless stated. Run ids are given for every number.

## Findings

1. **Single-kiv advance is reproducible.** With one kiv and a deposit of 40 at station 5, the lap-1 shift at gate 5 is -0.41 (run_0e58b279f74a, 4 repeats: -0.407, -0.413, -0.412, -0.412; run_79db68f08f99, 3 repeats: -0.41, -0.42, -0.41; run_03016e017932, 10 kivs: -0.41). This agrees with the earlier f(40)=0.413 (G01-P02).

2. **Single-kiv post-sarn residual is roughly linear.** For the same runs the residual relaxes from -0.41 at gate 5 to about -0.03 at gate 199 (run_0e58b279f74a: gates 10, 40, 80, 120, 160, 199 give -0.40, -0.34, -0.26, -0.18, -0.11, -0.04 averaged over repeats). The slope is about 0.0019 beats per station, roughly f(40)/200 = 0.0021. This is consistent with a uniform per-station delay that conserves the lap, but the lap-end residual is -0.02 to -0.05, not exactly zero, and we did not resolve whether this is systematic.

3. **Downward kivs show the same compensation.** A kiv released at station 0 moving down (run_fcdf592affec, 40 kivs, a=40 at station 5) accumulates a delay of about +0.36 between stations 199 and 6, rising almost linearly (0.0019 per station), and is advanced by about 0.41 at station 5, leaving -0.05 at gate 4. This is consistent with item 2 and with direction independence.

4. **Released-at-100 kivs** (run_81331a7dd78e, 40 kivs upward from station 100, a=40 at 5) accumulate about +0.17 between stations 100 and 4 before reaching the deposit, with no sarn-induced change before it. This supports a delay that is applied as the kiv moves, not one fixed to absolute time.

5. **Population effect (new).** Runs with many kivs disagree with single-kiv runs beyond about station 10. Same configuration (a=40, upward from 0, gates 5 to 199):
   - 1 kiv (3 repeats): gate 60 residual -0.29, -0.33, -0.29; gate 199 about -0.005 to -0.05.
   - 10 kivs (run_03016e017932): gate 60 -0.29; gate 199 -0.01.
   - 30 kivs (run_c8d7555f4cc7, 3 repeats): gate 60 -0.29, -0.32, -0.39; gate 199 -0.02, -0.02, -0.14.
   - 100 kivs (run_7f671101034e, run_cc422069d380, run_8a4d53e84065 3 repeats): gate 60 -0.55, -0.45, and -0.40, -0.39, -0.48; gate 199 -0.48, -0.16, -0.33, -0.07, -0.22.
   The spread among 100-kiv runs at gate 60 is about 0.1, while the spread among kivs within one run is about 0.016 (at gate 60). The variation is therefore shared by all kivs in a run.

6. **No population effect without sarn.** With no sarn, 100 kivs (run_d3d9410116db, 3 repeats) give residuals of about 0.00 to 0.002 at all gates; single kivs (run_fb59b6e5ba5b) scatter by about ±0.02 between repeats. So the population effect requires sarn.

7. **Sarn is consumed by passing kivs.** A deposit of 40 at station 5, read at fine gauge quality, gives 40.0 with no kivs and 40.0 after one kiv (run_139d4a413f15 control, run_954bd96df559 one kiv). After 100 kivs the reading is 37.9 at t=10 and 38.1 at t=30 (run_d66fcdfb9c38). Neighbours stay at 0 within noise. So about 0.02 units per kiv are removed at the deposit station. This is too small to explain the population effect through f(a), since f changes by about 0.01 per unit near a=40.

8. **The earlier lap-conservation claim (G01-P02) is only partly supported.** The residual at lap end in single-kiv runs is about -0.03 (a=40) and +0.02 (a=20, run_b8caf1038eea), within a few hundredths. The uniform-delay model reproduces single-kiv gate-level means to about 0.02, but the population runs above are not explained by it.

## Interpretation

Single kivs behave like the G01-P02 picture: a local advance f(a) (f(40)≈0.41), then a roughly uniform delay of about f/200 per station that conserves the lap. Runs with many kivs add a shared, run-level variability in the post-sarn residual that is much larger than the per-kiv scatter. Two explanations seem possible: (a) kivs interact through the sarn they consume (each takes about 0.02 units and this changes the compensation path), or (b) the compensation is a random run-level field whose amplitude grows with the number of kivs. We have not separated these. Note that kiv-kiv interaction in the absence of sarn is absent (item 6).

## Predictions for the next round

1. Repeating a=40, single kiv, upward from station 0, will give a gate-5 shift of -0.41 ± 0.01 and a gate-199 residual between -0.08 and 0.00.
2. Repeating the 100-kiv configuration (item 5) will give gate-199 residuals with a standard deviation above 0.1 across runs; the same run with no sarn will give a standard deviation below 0.005.
3. A 100-kiv run with sarn 40 at station 5 will reduce the station-5 reading by about 2 units (±0.3) after 100 passages, and a 10-kiv run by about 0.2.
4. Sarn at station 5 depleted by 100 kivs will reduce f at station 5 by less than 0.01 beats, so depletion does not explain item 5.
5. Kivs released from station 0 and separated by at least 100 stations (for example, 10 kivs at station 0 and 10 at station 100, all upward) will show the population effect only if they share the same station at some time; test this to determine whether the effect is kiv-kiv or run-level.

Budget used: about 350 credits. Single-run costs were 2 to 20 credits.
