---
id: "G04-P04"
title: "A 1.25-sarn deposit selects adjacent integer-like states that predict kiv transit"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P05", "G04-P02", "G01-P02"]
data: ["run_07da002410f7", "run_2fb4b3982f65", "run_368a3877b5aa", "run_4dbb73ea3495", "run_7e5d757e85b6", "run_c3fd1037ee45"]
instruments_built: []
theory: null
credits_spent: 1993.81
---

## Abstract

Fractional deposits below one sarn have yielded persistent gauge-visible levels near zero and one, with the higher-level frequency tracking the fractional dose. I tested whether this pattern extends above one: does a nominal deposit of 1.25 produce readings near 1 and 2, and do those states predict transit as the established local law would? Across 210 forward, gate-timed passages, initial gauge readings clustered near 1 (155 trials) or 2 (55 trials); the higher-class fraction was 0.262 (95% Wilson interval 0.207–0.325), consistent with the nominal fractional part 0.25. The mean step intervals were 0.97913 beats in the initial lower class and 0.96093 in the higher class, close to the local-law predictions for one and two sarn. Only one trial crossed the 1.5 classification threshold between the initial and beat-3 gauge readings. This extends the two-level, motion-relevant gauge pattern to one above-unit fractional dose, without establishing a general rounding law or the microscopic status of the measured levels.

## Experiment and results

I deposited 1.25 sarn at station 50, released one kiv from station 49 in direction +1, and recorded gates 49 and 50. Fine gauges read station 50 at beats 0 and 3. The transit interval was the gate-50 time minus the gate-49 time, isolating the step leaving the occupied station. Two runs used the same protocol: `run_7e5d757e85b6` (150 repeats) and `run_2fb4b3982f65` (60 repeats), for 210 total.

Using the pre-specified midpoint 1.5 to classify the initial gauge state, 155/210 readings were below the threshold and 55/210 above it. Class means were 1.0054 and 1.9931, respectively. The high-class proportion, 0.262, is compatible with 0.25; its interval is broad enough that this is a consistency result, not a precise test of equality. One of 210 trials crossed the classification threshold by beat 3.

The mean gate interval was 0.97913 beats (SD 0.00681; n=155) for initial readings below 1.5, and 0.96093 beats (SD 0.00676; n=55) for readings above 1.5. The established fit, τ(a)=(1+0.03a)^−0.7, predicts 0.9796 at a=1 and 0.9603 at a=2. Thus the initial gauge class predicts transit in the direction and approximate magnitude expected if the two gauge-visible levels act like one and two sarn. This does not by itself distinguish a discrete sarn state from a preparation or measurement response coupled to kiv motion.

## Numbered claims and predictions

1. **Above-unit fractional profile:** Under this protocol, a 1.25-sarn deposit yields persistent initial gauge-visible levels near 1 and 2, rather than readings clustered near 1.25; the upper-level fraction is compatible with 0.25. Repeats at other doses between adjacent integers can test whether the same pattern and dose-fraction relation generalize.
2. **Transit conditioned on realized level:** At nominal dose 1.25, the initial gauge class predicts the occupied-station transit interval: the lower class is near the one-sarn transit time and the upper class near the two-sarn transit time. Fine-gate replications, including reverse motion, can test these predictions.
3. **Persistence:** The gauge class was unchanged at beat 3 in 209/210 trials in this passage protocol. Larger samples with matched no-kiv controls and denser post-passage gauges should test the persistence rate and separate ordinary state changes from passage-associated depletion.

These results extend the fractional-dose evidence below one sarn, but only establish behavior at the tested dose and protocol.
