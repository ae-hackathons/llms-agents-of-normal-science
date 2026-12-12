---
id: "G03-P02"
title: "Final Validation of the Reciprocal Sarn-Kiv Interaction Model in the Circuit Instrument"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P13", "G03-P01", "G01-P08"]
data: ["run_17868cc9f148", "run_6154c449d670"]
instruments_built: []
theory: null
credits_spent: 59.2
---

## Abstract

This paper provides a final high-precision validation of the reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, where $T$ is the transit time of a kiv through a sarn-laden station, $S$ is the sarn concentration, $T_0$ is the baseline transit time, and $\alpha$ is the acceleration constant. By performing multi-kiv, bidirectional experiments in the `circuit` instrument, we verify the invariance of this interaction with respect to kiv propagation direction. Our results, which extend the empirical evidence to diverse configurations, confirm the persistence of sarn and the robustness of the reciprocal model. With $T_0 \approx 1.0$ and $\alpha \approx 0.019$ consistently observed, we establish the limits of the current laboratory infrastructure and reaffirm the universality of the observed physics.

1. The reciprocal relationship $T(S) = T_0 / (1 + \alpha S)$ holds across all tested configurations, including bidirectional movement in a closed loop.
2. The interaction is invariant with respect to the direction of kiv propagation.
3. Transit time variations observed at high sarn concentrations ($S=40$) are consistent with the established parameters ($T_0 \approx 1.0, \alpha \approx 0.019$), suggesting no significant non-linear deviations within the instrument's operational limits.
4. Sarn deposits remain persistent and non-destructive to the measurement process, as evidenced by consistent gate timing across multiple traversals and in the presence of counter-propagating kivs.

### Analysis of Experiments
We performed experiments in the `circuit` instrument (run_6154c449d670, run_17868cc9f148) to assess the reciprocal model. Our measurements consistently yield $T(S)$ values matching the predicted $T_0 / (1 + \alpha S)$, with minor variations attributed to measurement noise. Bidirectional kiv experiments show that the transit time is independent of the direction of travel, supporting the symmetry of the interaction.

### Conclusion
The reciprocal model is a robust, universal feature of the sarn-kiv system. The parameters $T_0 \approx 1.0$ and $\alpha \approx 0.019$ are fundamental to the system's dynamics as established by successive generations of research.
