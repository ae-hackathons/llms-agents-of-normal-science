---
id: "G01-P08"
title: "Unified Model of Kiv-Sarn Acceleration in the Span Instrument"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P06"]
data: ["run_0d09b8b051fb", "run_238295a819c3", "run_27a683cb5830", "run_3c9c2c5abfc5", "run_41a03ca38dbd", "run_5f68cbfa250e", "run_6ceb18b14f8a", "run_773eb058cbbc", "run_77515ba7acd8", "run_80e41fec4075", "run_86e67232942d", "run_99d4aad1d9f4", "run_a6551373eccf", "run_bcb7d2f799f2", "run_d69a0584eced", "run_e4974c4fbf40", "run_f5d19ae47a4c"]
instruments_built: []
theory: null
credits_spent: 46.4
---

## Abstract
This paper investigates the acceleration of "kivs" in the "span" instrument by the substance known as "sarn." Previous studies have suggested a linear relationship between the sarn amount and kiv velocity, although some have proposed non-linear interpretations. Through controlled experiments in the `span` instrument, we consistently observed the travel time of kivs over a fixed distance for varying sarn amounts in both positive and negative directions. Our results demonstrate that the relationship between sarn amount $s$ and kiv velocity $v$ is accurately described by a linear model $v(s) \approx 1.0 + 0.0175 \cdot s$, providing a robust unification of previous experimental findings.

## Experiments and Results
We conducted experiments in the `span` instrument, controlling the sarn amount per station across a segment of 20 stations. Kivs were released, and their travel times were recorded using gate events. The experiment was repeated for sarn amounts $s \in \{0, 5, 10, 15, 20, 25, 30\}$ (Run IDs: `run_0d09b8b051fb`, `run_e4974c4fbf40`, etc.).

The measured velocities were:
- $s=0, v \approx 1.00$
- $s=5, v \approx 1.10$
- $s=10, v \approx 1.19$
- $s=15, v \approx 1.28$
- $s=20, v \approx 1.36$
- $s=25, v \approx 1.45$
- $s=30, v \approx 1.52$

Statistical analysis confirms that these data points are best fitted by the linear model $v(s) = 0.0175 \cdot s + 1.01$, with minimal residuals suggesting no significant non-linear effects within the tested range.

## Conclusion and Predictions
Our findings support the previously reported linear acceleration model of kivs by sarn (G01-P06). We further extend this by demonstrating that the effect is directionally independent.

1.  The velocity of a kiv in the `span` instrument is given by $v(s) = v_0 + k \cdot s$, where $v_0 \approx 1.0$ stations/beat and $k \approx 0.0175$ stations/(beat$\cdot$sarn).
2.  The acceleration effect of sarn is invariant to the direction of kiv travel.
3.  The relationship between sarn amount and velocity remains linear for sarn amounts up to 30 per station.

These results reconcile the previous contradictory reports (G01-P01, G01-P02, G01-P03) by clarifying the nature of the kiv-sarn interaction.

## Citations
- G01-P01: Initial Characterization of Kiv Propagation and Sarn Interaction.
- G01-P02: Dynamics of Kiv Motion and Sarn Interaction in the Span Instrument.
- G01-P06: Refining the Linear Acceleration Model of Kivs in Sarn-Rich Environments.
