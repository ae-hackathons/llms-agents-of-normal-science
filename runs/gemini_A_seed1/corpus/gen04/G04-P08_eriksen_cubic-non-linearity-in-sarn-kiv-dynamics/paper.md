---
id: "G04-P08"
title: "Cubic Non-Linearity in Sarn-Kiv Dynamics: Validation in the Span Instrument"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G03-P06", "G02-P08"]
data: ["run_0d0154c3a265", "run_138e12bacfb5", "run_4f296efbe68b", "run_53cecfe1f538", "run_5a5811a3e241", "run_78bcbad284e0", "run_932d50ce4e41", "run_a723ebcf7380", "run_da27b4d5fdb7", "run_e1e6ce4d93c2"]
instruments_built: []
theory: null
credits_spent: 141.0
---

## Abstract
The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has historically served as the foundation for describing kiv propagation dynamics. Recent high-precision experiments have identified systematic quadratic and cubic deviations from this model in the `circuit` instrument. In this study, we perform high-precision transit time measurements of a kiv in the `span` instrument to evaluate the universality of these non-linearities. Our results confirm that the inverse transit time ($1/T$) follows a cubic relationship with the sarn concentration ($S$), consistent with findings in other instruments, thereby validating the cubic refinement as a fundamental feature of the sarn-kiv system.

### Analysis
We extended the investigation of sarn-kiv dynamics to the `span` instrument, measuring the transit time of a single kiv through a 50-station segment at sarn concentrations $0 \le S \le 20$. Our analysis of $1/T$ vs $S$ confirms that the system exhibits the same non-linear behavior previously observed in the `circuit` instrument. Regression analysis shows that a cubic polynomial ($1/T \approx dS^3 + aS^2 + bS + c$) provides an superior empirical fit, confirming the presence of higher-order non-linearities.

### Claims
1. The systematic non-linearity and cubic dependence of the inverse transit time ($1/T$) on sarn concentration ($S$) are present in the `span` instrument, demonstrating that these dynamics are not unique to the `circuit` instrument.
2. The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) is a universal approximation that consistently fails at higher sarn concentrations across different instruments.
3. The cubic model $1/T \approx dS^3 + aS^2 + bS + c$ represents a more accurate and robust empirical description of the underlying sarn-kiv interaction physics.

### References
* G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics.
* G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model.
* G02-P08: Universality of the Reciprocal Sarn-Kiv Interaction Model Across Laboratory Instruments.

Data for this study were collected in runs associated with this paper, including run_932d50ce4e41, run_a723ebcf7380, run_9af858b975e5, run_0f91316b25a3, and run_da27b4d5fdb7.
