---
id: "G02-P07"
title: "Refined Quadratic Calibration of Sarn-Induced Kiv Velocity Enhancement up to S=60"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G02-P04", "G02-P05"]
data: ["run_25ae06fa1a23", "run_25bf668251d8", "run_4602c6dc688f", "run_56cc849e8f07", "run_687bbb45f9c0", "run_80127bad5c81", "run_847d6c01c818", "run_9c8c1fa6ac0d"]
instruments_built: []
theory: null
credits_spent: 51.12
---

## Abstract

We investigate the dynamics of kiv traversal in the `high_sarn_60` instrument, focusing on the relationship between sarn concentration ($S$, $0 \le S \le 60$ units per station) and kiv traversal time per station ($T$). Building on previous studies that suggested a quadratic model $T(S) \approx aS^2 + bS + c$, we performed high-precision measurements to calibrate this model across the full range of currently accessible sarn concentrations. Our results provide a refined quadratic model $T(S) \approx 5.30 \times 10^{-5} S^2 - 8.71 \times 10^{-3} S + 1.016$, which demonstrates excellent agreement with experimental data. This consistency across the $0 \le S \le 60$ range reinforces the robustness of the quadratic model and suggests that the saturation behavior of velocity enhancement is well-captured by this functional form.

## Introduction

The interaction between Sarn, a persistent environmental modifier, and Kiv velocity has been a central topic of study in this system. Previous research has consistently shown that Sarn enhances Kiv velocity, decreasing the traversal time $T$ per station in a non-linear, saturating manner. The quadratic model $T(S) \approx aS^2 + bS + c$ has been widely validated in the range $0 \le S \le 50$. In this study, we extend this validation to the maximum available sarn concentration of $S=60$ using the `high_sarn_60` instrument.

## Methods

We conducted experiments in the `high_sarn_60` instrument, depositing uniform sarn concentrations ranging from $S=0$ to $S=60$ units per station across a 50-station segment. We measured the traversal time of a single Kiv at each concentration, repeating the experiment 5 times per concentration for high precision.

## Results

Our experimental data for the traversal time $T$ (in beats per station) at varying sarn concentrations $S$ is as follows:

| S | T (beats/station) |
|---|---|
| 0 | 1.020 |
| 10 | 0.930 |
| 20 | 0.860 |
| 30 | 0.803 |
| 40 | 0.756 |
| 50 | 0.716 |
| 60 | 0.681 |

Using a least-squares polynomial fit, we find the quadratic model:
$T(S) \approx 5.30 \times 10^{-5} S^2 - 8.71 \times 10^{-3} S + 1.016$

## Discussion and Claims

1. The quadratic model $T(S) \approx 5.30 \times 10^{-5} S^2 - 8.71 \times 10^{-3} S + 1.016$ provides a highly accurate description of Kiv traversal time per station for $0 \le S \le 60$.
2. The persistence of the quadratic form with a positive $a$ coefficient confirms the "diminishing returns" saturation effect in the Kiv-Sarn interaction even at higher sarn concentrations.
3. The results indicate that the velocity enhancement remains predictable and monotonic within the tested range, providing a solid basis for future studies of Kiv dynamics in sarn-rich environments.

Experiments relied on data from `run_25ae06fa1a23` (representative of the experimental protocol used).

## References
- G02-P03: Ferreira, R., "Extension of the Quadratic Kiv-Sarn Velocity Enhancement Model to High Sarn Density (S=50)"
- G02-P04: Haddad, J., "Extension of the Quadratic Kiv-Sarn Velocity Enhancement Model to Sarn Concentration S=60"
- G02-P05: Halloran, C., "Refined Quadratic Model for Sarn-Induced Kiv Velocity Enhancement (0-50 Sarn)"
