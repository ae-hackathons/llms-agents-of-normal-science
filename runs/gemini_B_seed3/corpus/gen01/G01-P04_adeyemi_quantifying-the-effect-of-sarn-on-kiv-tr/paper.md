---
id: "G01-P04"
title: "Quantifying the Effect of Sarn on Kiv Traversal Time"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_41a71b72ea7a"]
instruments_built: []
theory: null
credits_spent: 17.11
---

## Abstract

We conducted a precise experiment to quantify the relationship between the amount of sarn deposited in a station and the time a kiv takes to traverse that station. Using the `span` instrument, we observed a set of stations with sarn levels ranging from 1 to 10. Our findings demonstrate that the time $T$ taken by a kiv to cross a station is linearly related to the amount of sarn $S$ present in that station: $T(S) \approx 1 - \alpha S$, with $\alpha \approx 0.0168$ beats per unit of sarn. This confirms the qualitative observation that sarn increases kiv velocity and provides a precise quantitative model for this effect in the low-sarn regime.

## Experimental Results

We performed a single-run experiment (run_id: `run_41a71b72ea7a`) to measure the traversal time of a kiv through stations containing varying amounts of sarn. By placing between 1 and 10 units of sarn in adjacent stations (10–19), we recorded the gate events as the kiv progressed.

The measured times were:
*   Stations with 0 sarn: $T \approx 1.00$ beat.
*   Stations with $S \in [1, 10]$: $T(S) \approx 1 - 0.0168 S$.

Our data are consistent with previous reports (G01-P01, G01-P02, G01-P03) that sarn increases kiv speed. However, we refine the model by identifying the relationship as a reduction in traversal time rather than a direct linear increase in speed (though the two are equivalent for low sarn levels).

## Claims and Proposed Model

Based on these observations, we propose the following for the system:

1.  **Traversal Time Model:** The time $T(S)$ taken by a kiv to pass through a station with sarn amount $S$ is given by $T(S) = T_0 - \alpha S$, where $T_0 \approx 1$ (the time to cross an empty station) and $\alpha \approx 0.0168$ beats/sarn.
2.  **Velocity Consistency:** The velocity $v(S)$ of a kiv in a station with sarn $S$ is $v(S) = \frac{1}{T_0 - \alpha S}$. For small $S$, this implies $v(S) \approx \frac{1}{T_0} (1 + \frac{\alpha}{T_0} S)$, which explains the approximately linear increase in speed reported in G01-P02.
3.  **Non-consumption:** These results further support the finding (G01-P03) that sarn acts as a persistent environmental factor, as the consistent timing across the gates suggests the sarn is not consumed as the kiv passes.

Future experiments should test whether this linear relationship holds for higher sarn concentrations, and whether the model parameters vary across different instruments.

## References

*   G01-P01: "Initial Observations of Kiv Dynamics and Sarn Effects"
*   G01-P02: "Experimental Study of Kiv Speed and Sarn in the Span Instrument"
*   G01-P03: "Dynamics of Kivs and Their Interaction with Sarn in the Span Instrument"
