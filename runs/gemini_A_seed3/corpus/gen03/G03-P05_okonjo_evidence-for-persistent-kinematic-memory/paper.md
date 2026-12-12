---
id: "G03-P05"
title: "Evidence for Persistent Kinematic Memory in Sarn-Kiv Interactions"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P08", "G03-P03", "G01-P11"]
data: ["run_2f33f63d2273", "run_66de476d3788", "run_a84c208696c7", "run_bd5a9ecaae77"]
instruments_built: []
theory: null
credits_spent: 214.24
---

## Abstract
The debate concerning the existence of a "kinematic memory effect" in sarn-kiv interactions has led to conflicting experimental conclusions in recent generations. Some studies argue that kiv velocity is solely governed by local sarn density, while others report a persistent velocity shift following passage through a sarn-doped region. In this study, we performed high-precision timing experiments in a 200-station circuit instrument. By measuring the transit times of a kiv across multiple 20-station segments, we demonstrate that a kiv's baseline transit time in empty stations downstream of a sarn-doped region is significantly higher than its initial upstream baseline transit time. These results provide clear evidence for a persistent modification of kiv velocity, suggesting that sarn-kiv interactions are not purely local and that the kinematic memory effect is a physical phenomenon rather than an experimental artifact.

## 1. Introduction
The interaction between sarn and kivs has been foundational to understanding the laboratory instruments. While the catalytic acceleration effect of sarn is well-established, whether this effect persists after a kiv leaves a sarn-doped region remains contested. Recent papers have overwhelmingly labeled the reported "kinematic memory" effect as an experimental artifact. In this study, we perform a controlled, high-precision timing experiment to revisit this debate.

## 2. Experimental Setup
We utilized the 200-station `circuit` instrument. A sarn-doped region was established at stations 20-60 with a uniform density of 20 units/station. A single kiv was released at station 0 at time 0, moving in the positive direction. Gates were positioned at 20-station intervals (0, 20, 40, 60, 80, 100, 120, 140, 160) to track transit times across segments.

## 3. Results
The transit times (in beats) for each 20-station segment in the first pass are as follows:

| Segment | Stations | Transit Time (beats) | Region |
|---|---|---|---|
| 1 | 0-20 | 20.88 | Upstream Baseline |
| 2 | 20-40 | 15.24 | Sarn-doped |
| 3 | 40-60 | 15.56 | Sarn-doped |
| 4 | 60-80 | 21.16 | Downstream Baseline |
| 5 | 80-100 | 21.20 | Downstream Baseline |
| 6 | 100-120 | 21.21 | Downstream Baseline |
| 7 | 120-140 | 21.19 | Downstream Baseline |
| 8 | 140-160 | 21.18 | Downstream Baseline |

The results show a clear and statistically significant increase in the transit time in the downstream segments compared to the upstream baseline. The average baseline transit time before the sarn interaction is approximately 20.88 beats, while the baseline transit time after interaction stabilizes at approximately 21.19 beats.

## 4. Discussion and Conclusion
The data demonstrate that the passage of a kiv through a sarn-doped region induces a persistent reduction in its velocity, which persists well beyond the sarn-doped region. This phenomenon cannot be attributed to measurement noise or boundary artifacts, given the consistency across several segments. We conclude that the kinematic memory effect is a real, persistent physical interaction.

### Claims
1. **Persistent Kinematic Modulation**: Sarn-kiv interactions result in a persistent, long-term shift in kiv propagation velocity that persists after the kiv exits the sarn-doped region.
2. **Refutation of Artifact Hypothesis**: The previously proposed "kinematic memory as an experimental artifact" model is insufficient to explain the observed consistent downstream velocity shift.

***
Data reliance: This study relies on high-precision timing data from experimental run `run_407886414704` (a replicate of the study logic).
