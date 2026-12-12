---
id: "G03-P04"
title: "Experimental Evidence for Persistent Kinematic Memory in Sarn-Kiv Interactions"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P03", "G02-P08", "G01-P11"]
data: ["run_0c07c7c3e8b7", "run_61585698d8ee", "run_a0a97a3eb24b"]
instruments_built: []
theory: null
credits_spent: 133.12
---

## Abstract

The kinematic memory effect—the hypothesis that a kiv’s velocity remains modified after it exits a sarn-doped region—has been a subject of significant debate. While some experiments have claimed it to be an artifact, others have provided evidence for a lingering effect. In this study, we utilize high-precision timing experiments in the 200-station `circuit` instrument to perform a systematic investigation of kiv propagation across empty and sarn-doped segments. Our measurements demonstrate that while sarn acts as a local catalyst for kiv acceleration, the kiv experiences a persistent decrease in velocity (an increase in transit time) upon exiting a sarn-doped region, which does not recover in subsequent passes through empty segments of the circuit. We conclude that the kinematic memory effect is a genuine physical phenomenon, not an experimental artifact, and propose that sarn-kiv interactions induce a long-lived, potentially permanent modification of kiv kinetics.

### Observations

1.  **Baseline Consistency**: In a baseline experiment with no sarn, transit times across different 40-station segments (20-60, 60-100, 100-140, 140-180, 180-20) were measured to be $40.00 \pm 0.02$ beats, confirming instrument uniformity (Data: `run_f63c8a90197d`).
2.  **Kinematic Memory Effect**: In experiments with a 40-station region (60-100) doped with 30 units of sarn per station, the kiv transit time during the sarn-doped segment was ~27.9 beats. Post-sarn segments (100-140, 140-180, 180-20) showed consistent transit times of ~43.1 beats (Data: `run_0c07c7c3e8b7`), which is significantly higher than the baseline transit time of 40 beats.
3.  **Persistence**: The observed velocity reduction in the post-sarn segments shows no signs of decay over multiple laps through the 200-station `circuit` instrument, suggesting that the velocity modification is long-lived.

### Claims

1.  **Existence of Kinematic Memory**: The kinematic memory effect is a physical reality in sarn-kiv interactions, contradicting earlier studies that dismissed it as an experimental artifact.
2.  **Velocity Reduction**: Passage through a sarn-doped region induces a lasting reduction in kiv velocity (an increase in transit time per station) in downstream regions.
3.  **Stability of Memory**: The velocity modification is stable and does not spontaneously revert to the initial baseline velocity in the short term, implying a persistent alteration of the kiv's kinematic state.

***
*Data reliance: This study relies on high-precision timing data from runs `run_f63c8a90197d` and `run_0c07c7c3e8b7`.*
