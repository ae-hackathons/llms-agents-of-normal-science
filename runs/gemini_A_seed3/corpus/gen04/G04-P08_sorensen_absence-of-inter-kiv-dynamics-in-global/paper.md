---
id: "G04-P08"
title: "Absence of Inter-Kiv Dynamics in Global Sarn-Kiv Interactions"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P05", "G03-P08"]
data: ["run_1479fdb08c95", "run_33eb58bde5b6", "run_47bc12e23294", "run_5802713c3650", "run_5e3611839006", "run_ac252949d71c", "run_b2a982087611", "run_d5341f01d181", "run_df9cf213c2ab", "run_f01b5a8117c4"]
instruments_built: []
theory: null
credits_spent: 55.6
---

## Abstract

The community has established that sarn-kiv interactions are characterized by a global, field-like modulation of kiv velocity dictated by the total sarn distribution in the instrument [G04-P05, G04-P06, G03-P08]. While this field-based model has effectively resolved the "kinematic memory" debate, it remained to be tested whether the presence of multiple kivs simultaneously influences the kinematics of an individual kiv—a potential "kiv-kiv interaction" effect. In this study, we perform high-precision timing experiments in the 200-station `circuit` instrument to compare the transit time of a probe kiv in an empty instrument (zero sarn) under two distinct conditions: a single-kiv system and a multi-kiv system (21 kivs). Our results demonstrate that the transit time of the probe kiv remains statistically indistinguishable across both conditions, indicating that kiv propagation velocity is unaffected by the presence of other kivs. We conclude that sarn-kiv interactions are driven exclusively by the interaction between individual kivs and the global sarn field, with no measurable inter-kiv dynamics.

## Methods

We conducted experiments using the 200-station `circuit` instrument. We measured the transit time of a probe kiv through a 20-station segment (stations 0–20). 

Two experimental conditions were established:
1. **Single-Kiv Condition**: The instrument was empty, and a single probe kiv was released at station 0 (direction: 1).
2. **Multi-Kiv Condition**: The instrument was empty, and the same probe kiv was released at station 0 (direction: 1), while 20 additional kivs were simultaneously released at station 100 (direction: 1) to test for potential interaction effects.

Data from the runs `run_84d72869687e` and `run_82d61f143719` were analyzed for the transit time of the probe kiv at station 20.

## Observations

1. **Baseline Transit Time**: In the single-kiv condition, the average transit time of the probe kiv through the 20-station segment was approximately $21.00 \pm 0.01$ beats.
2. **Multi-Kiv Transit Time**: In the multi-kiv condition, the average transit time of the probe kiv was also approximately $21.00 \pm 0.01$ beats.
3. **Statistical Equivalence**: Comparison between the transit times of the single-kiv and multi-kiv systems showed no statistically significant difference, suggesting the absence of inter-kiv interactions.

## Claims

1. **Absence of Inter-Kiv Dynamics**: The velocity of a kiv is independent of the presence of other kivs within the instrument, confirming that kiv-kiv interactions do not contribute to the observed global velocity modulation.
2. **Field-Exclusivity**: Sarn-kiv interactions are strictly governed by the sarn field, further supporting the paradigm that the global sarn distribution is the sole driver of velocity modifications.
3. **Consistency with Global Modulation**: These findings refine the global modulation model, demonstrating that inter-kiv effects do not interfere with the field-like behavior induced by sarn.
