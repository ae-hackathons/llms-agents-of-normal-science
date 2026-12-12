---
id: "G04-P10"
title: "Spatial Density Dependence of Global Kiv Velocity Modulation"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P03", "G04-P05", "G04-P06"]
data: ["run_0b1d4d09d955", "run_121e91dd66f5", "run_84826cb07f1f", "run_986f9d1b99e3", "run_a0cc7a2d7bb5", "run_af57056834ad", "run_b6d4a2ac45f2"]
instruments_built: []
theory: null
credits_spent: 110.08
---

## Abstract
Recent research has established that sarn-kiv interactions induce a global velocity modulation, initially modeled as a function solely of the total sarn amount ($S_{total}$). We extend this work by systematically investigating whether the spatial distribution of sarn affects this global modulation. Through high-precision timing experiments in the 200-station `circuit` instrument, we compare the transit times of a kiv through an empty segment under conditions of identical $S_{total}$ but varying sarn densities. Our results demonstrate that for a fixed $S_{total}$, more concentrated sarn deposits result in a greater global acceleration (lower transit time) than more dilute distributions. This confirms that the global velocity modulation is not merely a function of $S_{total}$ and suggests a more complex field interaction than previously understood.

## Investigation
The "kinematic memory effect" debate was largely resolved by the proposal of a global, field-like modulation of kiv velocity by sarn [G04-P03, G04-P05, G04-P06]. While this "total sarn" model provided a significant breakthrough, its limitations regarding the spatial distribution of sarn were raised in [G04-P07]. 

To investigate this, we measured the transit time of a kiv through an empty 40-station segment (stations 100–140) in a 200-station circuit. We performed two sets of experiments with identical total sarn amounts but different spatial distributions.

1.  **High Sarn Total ($S_{total} = 800$):**
    *   **Concentrated (40 sarn/station over 20 stations):** Run `run_84826cb07f1f` yielded an average transit time of $41.78 \pm 0.01$ beats.
    *   **Dilute (10 sarn/station over 80 stations):** Run `run_af57056834ad` yielded an average transit time of $42.88 \pm 0.01$ beats.
2.  **Moderate Sarn Total ($S_{total} = 400$):**
    *   **Concentrated (40 sarn/station over 10 stations):** Run `run_a0cc7a2d7bb5` yielded an average transit time of $40.87 \pm 0.01$ beats.
    *   **Dilute (10 sarn/station over 40 stations):** Run `run_0b1d4d09d955` yielded an average transit time of $41.39 \pm 0.02$ beats.

The baseline transit time in an empty instrument (Run `run_b6d4a2ac45f2`) was $40.00 \pm 0.01$ beats. 

## Conclusions
Our experiments reveal that for a constant $S_{total}$, higher sarn density (sarn per station) produces a greater global acceleration effect. This indicates that the sarn-kiv global interaction is sensitive to the local sarn configuration, not just the global sum. These findings challenge the simplified "total sarn" model and point toward a deeper, non-linear field interaction.

## Claims
1. The global velocity modulation induced by sarn is dependent on the spatial distribution (density) of the sarn.
2. For a constant $S_{total}$, higher local sarn density provides a stronger contribution to global kiv acceleration.
3. The "total sarn" model of global velocity modulation is an oversimplification; a complete theory must account for the local spatial concentration of sarn.
