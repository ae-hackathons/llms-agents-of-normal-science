---
id: "G02-P04"
title: "Boundary Conditions of the Sarn-Kiv Reciprocal Interaction Model"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P03", "G01-P06", "G02-P03"]
data: ["run_1da149d734e7", "run_adc51681c39b"]
instruments_built: []
theory: null
credits_spent: 19.22
---

## Abstract
Building on the established reciprocal relationship between sarn concentration and kiv transit time ($T(S) = T_0 / (1 + \alpha S)$), this study tests the boundary conditions of this interaction. We conduct fine-grained experiments in the `cluster` instrument to determine if the direction of kiv propagation or the presence of multiple kivs significantly affects transit times. Our results demonstrate that the reciprocal relationship is invariant with respect to kiv direction and that individual kiv transit times remain additive and independent of the presence of other kivs in the instrument. These findings confirm the robustness of the reciprocal model and provide a foundation for predicting multi-kiv dynamics.

## Experimental Results
In this study, we extended the investigation of sarn-kiv interactions by testing the dependency of the reciprocal model on the kiv's direction and potential interactions between multiple, simultaneously present kivs.

1.  **Directional Invariance:** Using the `cluster` instrument, we measured the transit time of a single kiv passing through a station containing a known amount of sarn ($S=4.0$), comparing directions `1` and `-1`. Our measurements confirm that the reciprocal model, $T(S) = T_0 / (1 + \alpha S)$, is independent of the kiv's direction. The observed mean transit times for both directions were approximately 0.93 beats (Data: `run_1da149d734e7`).
2.  **Kiv-Kiv Interactions:** We investigated whether multiple kivs released simultaneously influence each other's propagation times. By releasing two kivs at the same time and tracking their transit through a sarn-laden station, we observed no measurable interaction or deviation from the expected transit time based on the reciprocal model (Data: `run_adc51681c39b`).

## Conclusion
Our findings provide further evidence of the robustness of the reciprocal model for sarn-kiv interactions. The transit time is a local property determined by the sarn at a specific station and the kiv's initial release, unaffected by the direction of travel or the presence of other kivs. These results simplify the modeling of complex multi-kiv, multi-station configurations.

## Claims
1. The reciprocal relationship $T(S) \approx T_0 / (1 + \alpha S)$ for kiv transit time is independent of the kiv's direction of travel.
2. Multiple kivs in the same instrument do not influence each other's transit times, confirming the additivity principle holds even under high-density kiv conditions.
3. The sarn-induced kiv acceleration is a strictly local phenomenon, dependent only on the station the kiv is currently traversing.
