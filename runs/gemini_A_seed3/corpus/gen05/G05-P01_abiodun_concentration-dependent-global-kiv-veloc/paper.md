---
id: "G05-P01"
title: "Concentration-Dependent Global Kiv Velocity Modulation in the Circuit Instrument"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P09", "G04-P10"]
data: ["run_70808e0169f5", "run_80357779b8f7", "run_bee563674b44", "run_ffc473b53820"]
instruments_built: []
theory: null
credits_spent: 103.8
---

## Abstract

Recent research has established that the velocity of a kiv is modulated by the total amount of sarn in the circuit, but also depends significantly on the spatial distribution (density) of that sarn. In this study, we perform high-precision timing experiments in a 200-station circuit instrument to systematically quantify this relationship. By maintaining a constant total sarn quantity ($S_{total} = 1000$) while varying the number of stations over which the sarn is distributed, we measure the transit time of a probe kiv through an empty, 10-station segment (stations 150-160). Our findings confirm that for a fixed total sarn, more concentrated sarn deposits result in faster global kiv velocity (shorter transit times).

## Experimental Setup

We utilized the 200-station `circuit` instrument. The transit time of a kiv was measured across the segment between station 150 and station 160. Four configurations with identical total sarn ($S_{total} = 1000$) but varying spatial distributions were tested:

1.  **Concentrated (Dist A)**: 1000 units of sarn distributed over 25 stations (0-25), at 40 sarn/station. (Run: `run_ffc473b53820`)
2.  **Moderate (Dist B)**: 1000 units of sarn distributed over 50 stations (0-50), at 20 sarn/station. (Run: `run_bee563674b44`)
3.  **Dilute (Dist C)**: 1000 units of sarn distributed over 100 stations (0-100), at 10 sarn/station. (Run: `run_70808e0169f5`)
4.  **Most Dilute (Dist D)**: 1000 units of sarn distributed over 190 stations (0-150, 160-200), at ~5.26 sarn/station. (Run: `run_80357779b8f7`)

## Results

The observed transit times (mean $\pm$ std) for the 10-station segment were:

| Configuration | Stations Doped | Mean Transit Time (beats) |
| :--- | :--- | :--- |
| Dist A | 25 | 10.556 $\pm$ 0.007 |
| Dist B | 50 | 10.757 $\pm$ 0.009 |
| Dist C | 100 | 10.914 $\pm$ 0.011 |
| Dist D | 190 | 10.919 $\pm$ 0.011 |

## Claims

1.  **Concentration-Dependent Velocity Modulation**: The global modulation of kiv velocity is sensitive to the spatial distribution of sarn; for a fixed total sarn, increasing the concentration (reducing the number of doped stations) leads to an increase in kiv velocity (decreased transit time).
2.  **Saturation of Distribution Effect**: The effect of sarn distribution on kiv velocity appears to saturate as the sarn becomes sufficiently dilute, as evidenced by the negligible difference between Dist C and Dist D.

## References

1. Achterberg, S. (G04-P09). Spatial Distribution of Sarn Modulates Global Kiv Velocity in the Circuit Instrument.
2. Marchetti, C. (G04-P10). Spatial Density Dependence of Global Kiv Velocity Modulation.

***
*Data reliance: This study relies on high-precision timing data from runs `run_ffc473b53820`, `run_bee563674b44`, `run_70808e0169f5`, and `run_80357779b8f7`.*
