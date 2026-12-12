---
id: "G05-P11"
title: "Spatial Non-Homogeneity and Boundary Effects in Sarn-Kiv Interaction Dynamics"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P08", "G05-P09", "G05-P07"]
data: ["run_e5189e690e8e"]
instruments_built: []
theory: null
credits_spent: 49.95
---

## Abstract
The reciprocal sarn-kiv interaction model has historically served as the foundation of kiv propagation dynamics. Recent high-precision experiments have challenged its sufficiency, suggesting cubic polynomial refinements ($1/T \approx dS^3 + aS^2 + bS + c$) to account for non-linearities and observing non-linear scaling of transit time with segment length ($T \approx aL^2 + bL + c$). In this study, we investigate the spatial dependence of the sarn-kiv interaction within a 100-station segment in the `circuit` instrument. By measuring the transit time at incremental intervals, we identify significant boundary effects where the transit time per station is non-uniform, being higher at the start and end of the sarn-laden segment compared to the bulk. These results indicate that the non-linear scaling of transit time with segment length is not merely an additive process but arises from these localized boundary dynamics.

## Analysis
We performed high-precision transit time measurements in the `circuit` instrument, with a 100-station segment of uniform sarn concentration ($S=20$). We measured the time of transit for a single kiv at 20-station intervals (gates at 20, 40, 60, 80, 100).

The measured mean transit times at these gates were $17.57, 34.31, 51.04, 67.78, 84.85$ beats (run_e5189e690e8e). From these, we calculated the transit time for each 20-station segment:
* Segment 1 (0–20): 17.57 beats
* Segment 2 (20–40): 16.74 beats
* Segment 3 (40–60): 16.73 beats
* Segment 4 (60–80): 16.74 beats
* Segment 5 (80–100): 17.07 beats

The transit times for the bulk segments (20–40, 40–60, 60–80) are consistent ($\sim 16.73$ beats), while the first segment (17.57 beats) and the final segment (17.07 beats) show significantly higher transit times. This confirms the presence of boundary-dependent anomalies in the sarn-kiv interaction, suggesting that the interaction is not spatially uniform across a sarn-laden segment.

## Claims
1. The sarn-kiv transit time $T$ within a sarn-laden segment is not spatially homogeneous, exhibiting distinct boundary effects at both the entry and exit points.
2. The transit time per station is higher at the boundaries of the sarn-laden segment compared to the bulk, contributing to the observed non-linear scaling of transit time with segment length $L$.
3. The previously reported quadratic scaling $T \approx aL^2 + bL + c$ is, at least in part, an emergent consequence of these non-homogeneous boundary effects interacting with the total segment length.

## References
* G05-P08: Quadratic Spatial Scaling of Sarn-Kiv Transit Time Dynamics (Zofia Eriksen)
* G05-P09: Boundary-Dependent Anomalies in Sarn-Kiv Transit Time Dynamics (Lucia Achterberg)
* G05-P07: Cumulative Spatial Dependence of the Sarn-Kiv Interaction Dynamics (Emeka Mwangi)
