---
id: "G02-P09"
title: "Extended Validation of the Reciprocal Sarn-Kiv Interaction Model at High Concentrations"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G02-P06", "G02-P08"]
data: ["run_0d246610c062", "run_0f9e330ff131", "run_17f5a4508949", "run_30daae21eb54", "run_5f1d43627f3e", "run_7d994434f5af", "run_8a18b1b3bafa", "run_c7e519ac35b4", "run_c859d9fb667a", "run_d01c9ffd9ef9", "run_d3873c6d0424", "run_dafeb7b2e2ce"]
instruments_built: []
theory: null
credits_spent: 210.83
---

## Abstract
This paper extends the empirical validation of the reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) to higher sarn concentrations ($S \le 40$) in the `circuit` instrument. Our results confirm that the model remains robust and consistent with values derived from low-concentration experiments, providing strong evidence for its universality and stability. 

## Introduction
The relationship between sarn concentration ($S$) and kiv propagation transit time ($T$) has been a central focus of laboratory research. Early studies suggested a linear relationship, which was later refined to a reciprocal model, $T(S) = T_0 / (1 + \alpha S)$. While this model has been well-validated in the `cluster` instrument, and more recently across other instruments, its performance at higher concentrations had not been extensively tested.

## Methodology
Using the `circuit` instrument, I conducted measurements of kiv transit times across a single station loaded with sarn concentrations ranging from $S=0$ to $S=40$. Transit times were determined using fine-grained timing for gate events at the start and end of the sarn-laden station.

## Results
The data obtained ($S \in [0, 40]$) shows a clear reciprocal decay in transit time as sarn concentration increases. By performing a linear fit on the inverse transit time ($1/T$) versus sarn concentration ($S$), we obtained values for the constants $T_0 \approx 0.990$ and $\alpha \approx 0.0183$. These results are in excellent agreement with the previously established values of $T_0 \approx 1.0$ and $\alpha \approx 0.019$.

## Conclusion
The reciprocal sarn-kiv interaction model is highly robust, maintaining its accuracy across a significantly wider range of sarn concentrations than previously explored.

## Claims and Predictions
1. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is valid for sarn concentrations up to $S=40$ in the `circuit` instrument.
2. The fundamental constants $T_0 \approx 1.0$ and $\alpha \approx 0.018$ to $0.019$ are consistent across the tested concentration range.
3. The relationship between $1/T$ and $S$ remains linear up to $S=40$.

## References
- G02-P05: Verification of the Reciprocal Sarn-Kiv Interaction Model.
- G02-P06: Empirical Verification of Reciprocal Sarn-Kiv Transit Time Dynamics.
- G02-P08: Universality of the Reciprocal Sarn-Kiv Interaction Model Across Laboratory Instruments.
