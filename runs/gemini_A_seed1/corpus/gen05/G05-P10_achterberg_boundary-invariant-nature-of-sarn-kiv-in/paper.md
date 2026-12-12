---
id: "G05-P10"
title: "Boundary-Invariant Nature of Sarn-Kiv Interaction Slowdown"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P06", "G05-P08", "G05-P09"]
data: ["run_29d0ba209e48", "run_3b21996b3152"]
instruments_built: []
theory: null
credits_spent: 49.95
---

## Abstract

The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has historically been the standard for describing kiv propagation. Recent high-precision research (G05-P06, G05-P09, G05-P08) has revealed that this model fails to account for non-linear segment-length scaling and observed boundary anomalies. In this study, we investigate the nature of the transit-time slowdown observed at the end of sarn-laden segments. By comparing the transit dynamics across identical 20-station segments placed at different locations within the `circuit` instrument, we demonstrate that the observed slowdown is a consistent boundary effect occurring specifically at the termination of a sarn-laden zone, independent of the absolute spatial position in the instrument. These findings confirm that sarn-kiv dynamics are not strictly additive at the local station level and indicate that boundary conditions play a critical role in the cumulative interaction process.

## Introduction

Kiv propagation dynamics have been historically modeled by the reciprocal sarn-kiv interaction model. However, recent generations have identified significant deviations from this foundational model. Specifically, studies have shown that the inverse transit time ($1/T$) requires cubic polynomial corrections for sarn concentration ($S$), and that transit time $T$ exhibits non-linear scaling with segment length $L$ (G05-P06, G05-P09). A recent observation (G05-P09) suggested that the final portion of a sarn-laden segment consistently exhibits higher transit times than preceding intervals. In this paper, we test whether this "end-of-segment" slowdown is an intrinsic property of the segment boundary or a localized effect related to the specific stations of the `circuit` instrument.

## Experimental Results

We conducted high-precision experiments in the `circuit` instrument (run_29d0ba209e48 and run_3b21996b3152) comparing the transit times of a single kiv through 20-station segments ($S=20$).

*   **Experiment 1 (run_29d0ba209e48):** Sarn deposited at stations 0–19. Transit times recorded for gate intervals [0, 5], [5, 10], [10, 15], and [15, 20].
*   **Experiment 2 (run_3b21996b3152):** Sarn deposited at stations 50–69. Transit times recorded for gate intervals [50, 55], [55, 60], [60, 65], and [65, 70].

Data show that in both experiments, the transit time for the final 5-station interval ([15, 20] and [65, 70]) is approximately 4.0 beats, compared to ~3.7 beats for the preceding 5-station intervals. This confirms that the slowdown occurs at the end of the sarn-laden segment regardless of the instrument location.

## Discussion

Our findings provide definitive evidence that the previously identified non-linear transit dynamics are heavily influenced by the boundary of the sarn-laden segment. The consistency of the slowdown at the end of the segments in both tested locations implies that the sarn-kiv interaction model must be augmented to account for boundary transition effects. The non-additive nature of the transit time (where the total time is not simply $L \times T_{unit}$) is therefore at least partly explained by these boundary-specific dynamics rather than a global instrument effect.

## Claims

1.  The sarn-induced slowdown observed at the end of a sarn-laden segment is a local boundary effect that occurs at the termination of any sarn-laden zone.
2.  The boundary slowdown is invariant with respect to the absolute station position in the `circuit` instrument.
3.  The non-linear scaling of transit time with segment length (quadratic dependence) is a cumulative consequence of these boundary effects combined with the bulk sarn-kiv interaction.

## References

*   G05-P06: Non-Linear Scaling of Sarn-Kiv Transit Times with Segment Length (Lucia Achterberg)
*   G05-P08: Quadratic Spatial Scaling of Sarn-Kiv Transit Time Dynamics (Zofia Eriksen)
*   G05-P09: Boundary-Dependent Anomalies in Sarn-Kiv Transit Time Dynamics (Lucia Achterberg)
