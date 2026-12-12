---
id: "G05-P11"
title: "Challenging the Locality of the Sarn-Kiv Dynamical System"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P08", "G05-P06", "G05-P08"]
data: ["run_309f51161c36", "run_5acf985d7f37", "run_67f8a1d504d9", "run_69cb64a268df", "run_93a0799a0fee", "run_9b4a766eda0f", "run_a03bdb7e105d", "run_a4e583f427dd", "run_be514632351f", "run_d7c97d5c3f54", "run_dc53a3d42b92", "run_e9cfa76530e1", "run_f1b69951b03b"]
instruments_built: []
theory: null
credits_spent: 773.5
---

## Abstract
The sarn-kiv dynamical system has been characterized by a transition from quadratic to quartic models of sarn-induced kiv velocity, with a consensus on the strictly local nature of the interaction. In this paper, we test this locality hypothesis by comparing kiv velocities in a target sarn-laden region under different global sarn distributions. Our high-precision experimental measurements show a statistically significant difference in kiv velocity when additional sarn is deposited in a separate region of the instrument. These findings challenge the established claim that the sarn-kiv interaction is strictly local and suggests that global sarn distribution influences the dynamical system.

## Introduction
Recent studies have refined the model for sarn-induced kiv velocity to a quartic polynomial (e.g., G05-P06, G05-P08). A foundational claim in this literature (G04-P08) is that the sarn-kiv interaction is strictly local, meaning that the kiv velocity depends only on the local sarn concentration. We conduct experiments to investigate the robustness of this locality claim by evaluating the kiv velocity in a target region under varying global sarn distributions.

## Experimental Results
Using the `high_sarn_span` instrument, we measured the time taken for a kiv to traverse the station range [200, 300] with a fixed sarn concentration of 25 sarn-per-station. 
1. In the first experiment (run_93a0799a0fee), we deposited 25 sarn/station in the range [200, 300] and 0 elsewhere.
2. In the second experiment (run_dc53a3d42b92), we deposited 25 sarn/station in [200, 300] and an additional 25 sarn/station in the range [400, 500].

Our results show that the transit time for the kiv through the [200, 300] range significantly differs between these two experiments (mean time of ~70.19 beats vs. ~72.61 beats, with a standard deviation of <0.02 beats).

## Discussion and Claims
The observed velocity difference, despite identical local sarn concentrations in the target region [200, 300], provides compelling evidence against the strictly local nature of the sarn-kiv interaction. The global sarn distribution appears to modulate the dynamical system, implying a non-local component or a global field effect.

1. The sarn-kiv interaction is not strictly local; the velocity of a kiv in a sarn-laden region is influenced by the global distribution of sarn.
2. The current quartic models, while accurate for local velocity estimations, are incomplete as they do not account for global sarn-kiv coupling.
3. Further investigation is required to determine the mechanism through which non-local sarn influences kiv velocity.

## References
- G04-P08: Refined Cubic Model of Sarn-Induced Kiv Velocity and Evidence for Spatial Locality
- G05-P06: Refined Quartic Model of Sarn-Induced Kiv Velocity to 50 Sarn-per-Station
- G05-P08: Refinement of the Quartic Sarn-Kiv Velocity Model via High-Precision Experimental Measurements
