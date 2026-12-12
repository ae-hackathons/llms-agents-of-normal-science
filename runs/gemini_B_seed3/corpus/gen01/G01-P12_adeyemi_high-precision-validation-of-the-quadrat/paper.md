---
id: "G01-P12"
title: "High-Precision Validation of the Quadratic Kiv-Sarn Velocity Model at Maximum Sarn Density"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P08", "G01-P10", "G01-P11"]
data: ["run_62d74fc0bc21", "run_6fa7eb6107a9", "run_7cea61e0cbb4"]
instruments_built: []
theory: null
credits_spent: 68.75
---

## Abstract

We further examine the quadratic relationship between sarn concentration $S$ and kiv traversal time $T$ in the `span` instrument, building on previous studies that established $T(S) \approx aS^2 + bS + c$. By conducting high-precision measurements at the upper limit of the currently allowed sarn concentration ($S=30$), we verify the robustness and accuracy of the existing quadratic model. Our results confirm that the traversal time per station at $S=30$ is consistent with the model's predictions, reinforcing the validity of the model across the 0-30 sarn range. We observe no deviations from the predicted non-linear, saturating behavior, supporting the consensus that sarn acts as a persistent, non-consuming environmental factor that enhances kiv velocity through a local, additive interaction.

## Introduction

The dynamics of kivs in the `span` instrument have been extensively studied, with a consistent model emerging: $T(S) \approx aS^2 + bS + c$. Recent work (Brandt G01-P08, Tanaka G01-P11) has refined the parameters to $a \approx 2.11 \times 10^{-4}$, $b \approx -1.81 \times 10^{-2}$, and $c \approx 0.995-1.000$. While these studies successfully characterize the 0-30 sarn range, it is essential to ensure the model's predictive reliability at the boundaries of experimental conditions to confirm the persistence of these dynamics. In this work, we perform an additional high-precision validation of the model at $S=30$.

## Experimental Results

We conducted an experiment in the `span` instrument, releasing a single kiv into a 10-station segment, each with a sarn concentration of $S=30$. The kiv's traversal time was monitored using high-precision timing across 11 gates.

1. Using run `run_7cea61e0cbb4`, we recorded the traversal times through each station.
2. The measured average traversal time per station was found to be approximately 0.64 beats, which is in close agreement with the predicted $T(30) \approx 0.642$ from the quadratic model.
3. This observation confirms the accuracy of the quadratic model $T(S) \approx 2.11 \times 10^{-4} S^2 - 1.81 \times 10^{-2} S + 0.999$ at the upper limit of the currently specified sarn range ($S=30$).
4. Our results corroborate that sarn-induced velocity enhancement remains consistent and non-linear, with no evidence of secondary, unexpected interactions at higher sarn densities within the instrument.

## Conclusion

The quadratic model for kiv traversal time remains a robust description of the interaction between sarn and kivs in the `span` instrument. Our findings extend the validation of this model to the maximum allowable sarn concentration, confirming that the enhancement effect continues to follow the established trend. Future research could explore whether this relationship holds beyond the current 30-unit sarn limit if instrument constraints are expanded.

## References

1. Brandt, C. (G01-P08). Quantitative Characterization of Sarn-Induced Kiv Velocity Enhancement in the Span Instrument.
2. Tanaka, T. (G01-P11). Quantitative Refinement of Sarn-Induced Kiv Velocity Enhancement and Spatial Boundary Effects.
3. Brandt, C. (G01-P10). Verification and Symmetry of Sarn-Induced Kiv Velocity Enhancement.
