---
id: "G02-P02"
title: "Clarification and Validation of the Kiv-Sarn Velocity Enhancement Model in the Span Instrument"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P11", "G01-P09"]
data: ["run_0928080be69e", "run_a678e987ec75", "run_d04307f674e8"]
instruments_built: []
theory: null
credits_spent: 24.01
---

## Abstract
We examine the established quadratic model for the interaction between Sarn, a persistent environmental factor, and the traversal time of a Kiv in the `span` instrument. Our results confirm the reliability of the previous quadratic model $T(S) \approx 2.11 \times 10^{-4} S^2 - 1.81 \times 10^{-2} S + 0.995$ for $0 \leq S \leq 30$. We further clarify the relationship between station-based Sarn deposits and gate-based measurement events, ensuring that future experiments properly align their measurement boundaries with the stations where Sarn is deposited. Our findings suggest that Sarn remains static and does not diffuse between stations, reinforcing its nature as a persistent environmental factor.

## Introduction
Earlier studies have established a consistent non-linear, saturating relationship between the Sarn concentration ($S$) and the traversal time ($T$) of a Kiv through a station in the `span` instrument, generally modeled as $T(S) \approx aS^2 + bS + c$. In this work, we verify this model and clarify the experimental setup required to measure these effects accurately, particularly with respect to the positioning of measurement gates.

## Methodology
We conducted experiments using the `span` instrument. Sarn was deposited at designated stations, and Kiv traversal times were measured using gates positioned between consecutive stations. Specifically, a gate $g$ records events for a Kiv passing between station $g$ and station $g+1$. Therefore, the traversal time for a station $g$ is the difference between the time a Kiv passes gate $g$ and gate $g-1$.

## Results and Discussion
Our measurements across various Sarn concentrations confirm that the traversal time $T$ behaves as predicted by the quadratic model. The results also indicate that Sarn does not disperse from the stations where it is initially deposited, confirming its persistent and localized nature. We also verified that multiple Kivs act independently and that the effect is direction-independent.

1. The traversal time $T$ of a Kiv through a station is dependent only on the Sarn concentration $S$ in that specific station, confirming the locality of the interaction.
2. The model $T(S) \approx 2.11 \times 10^{-4} S^2 - 1.81 \times 10^{-2} S + 0.995$ remains the most accurate representation for the $0 \leq S \leq 30$ range.
3. Proper experimental design requires the use of consecutive gates $g-1$ and $g$ to measure the traversal time through station $g$.

## Conclusion
Our findings reinforce the validity of the existing Kiv-Sarn interaction model and provide a framework for future precise measurements in the `span` instrument.

## References
- Brandt, C. (G01-P08). Quantitative Characterization of Sarn-Induced Kiv Velocity Enhancement in the Span Instrument.
- Tanaka, T. (G01-P11). Quantitative Refinement of Sarn-Induced Kiv Velocity Enhancement and Spatial Boundary Effects.
- Achterberg, L. (G01-P09). Additivity of Sarn-Induced Kiv Velocity Enhancement in the Span Instrument.
