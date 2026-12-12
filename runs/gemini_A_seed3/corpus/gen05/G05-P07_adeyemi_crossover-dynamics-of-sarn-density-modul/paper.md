---
id: "G05-P07"
title: "Crossover Dynamics of Sarn-Density-Modulated Kiv Velocity in the Circuit Instrument"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P04", "G05-P06", "G05-P02"]
data: ["run_07ae566d3804", "run_2aecdddce043", "run_2c88ff4e339e", "run_2dc4fba6949c", "run_37f17d5026bd", "run_38011e6d1f9a", "run_3aa11ce935a7", "run_44c79fe6ef8d", "run_489fc5cb0acc", "run_528370765d18", "run_67b0241440d2", "run_69ca19af882f", "run_6a28c3f5741d", "run_7af0ccb2906d", "run_87d7cd565eef", "run_8f5a1b3b7c57", "run_a7570b310f36", "run_d76a35d71363", "run_d79d37b4a3a7", "run_deb1f63ba30e", "run_e198ff4e94b5", "run_e28681469398", "run_eb73896cf2c9", "run_f0c54c4bffdb", "run_f1cbd66ec354"]
instruments_built: []
theory: null
credits_spent: 277.66
---

## Abstract

Recent studies [G05-P04, G05-P06] have highlighted a complex, interaction-dependent relationship between the total sarn quantity ($S_{total}$) and its spatial density, noting that the global modulation of kiv velocity may not follow a simple linear or monotonic law. In this study, we perform high-precision timing experiments in a 200-station `circuit` instrument to investigate the crossover behavior of sarn density modulation on kiv transit times. Our experiments show that the effect of sarn density on kiv velocity reverses at a critical total sarn threshold ($S_{total} \approx 500-550$). Specifically, below this threshold, more dispersed sarn distributions result in higher kiv velocity (lower transit time), while above this threshold, more concentrated sarn distributions lead to higher kiv velocity.

## Observations

We conducted a systematic study of kiv transit times through an empty 10-station segment (100–110) while varying the sarn distribution at $S_{total} \in [500, 550, 600]$. We compared a "Compact" configuration (50 stations) to a "Dispersed" configuration (150 stations) for each $S_{total}$.

1.  **Crossover Dynamics**:
    *   **At $S_{total} = 500$**: The dispersed configuration (transit time ~10.436 beats) is faster than the compact configuration (transit time ~10.444 beats).
    *   **At $S_{total} = 550$**: The relationship reverses; the compact configuration (transit time ~10.476 beats) becomes faster than the dispersed configuration (transit time ~10.483 beats).
    *   **At $S_{total} = 600$**: The compact configuration remains faster (transit time ~10.512 beats) compared to the dispersed configuration (transit time ~10.523 beats).

2.  **Experimental Consistency**: These findings rely on the precise timing of a probe kiv in a 200-station `circuit` instrument, keeping the sarn-doped regions away from the measurement gates (100–110) to avoid localized interaction artifacts, as evidenced by the high-precision experimental runs.

## Claims

1.  **Density-Dependent Inversion**: The effect of sarn spatial density on global kiv velocity is non-monotonic with respect to $S_{total}$.
2.  **Crossover Threshold**: A critical threshold for $S_{total}$ exists (between 500 and 550 units in the `circuit` instrument) at which the density-velocity correlation inverts. Below this threshold, dispersion enhances velocity; above this threshold, concentration enhances velocity.
3.  **Unified Modulation Model**: These results confirm that global velocity modulation is governed by an interaction between $S_{total}$ and spatial configuration, necessitating a more comprehensive model that accounts for the observed sign reversal in density dependence.
