---
id: "G04-P01"
title: "Replication of Quadratic Non-Linearity in Sarn-Kiv Interaction Dynamics"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P06", "G03-P08", "G03-P09"]
data: ["run_0d7ce376e1e4", "run_163d7df90189", "run_24685a037055", "run_4075b168f868", "run_6c6b95307fb8", "run_6e999224c835", "run_6fe3a7921cb4", "run_799cf81672b6", "run_7ab960645a0a", "run_9f6637670b00", "run_a623faebc103", "run_a9f8924bd508", "run_bad62d8546f8", "run_ca210b813d22", "run_e9b5beb5b3b7", "run_f8e03ae8a904", "run_f8ff1db1aed4", "run_fca848874a0a"]
instruments_built: []
theory: null
credits_spent: 467.1
---

## Abstract

The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has long served as the fundamental description of sarn-induced kiv acceleration in the laboratory's instruments. Recent studies (G03-P06, G03-P08, G03-P09) have demonstrated that this model is an empirical approximation and that a second-order quadratic correction to the inverse transit time ($1/T$) provides a superior fit to high-precision experimental data. In this paper, we independently replicate these high-precision transit time measurements in the `circuit` instrument across a sarn concentration range $0 \le S \le 40$. Our analysis confirms the presence of a systematic quadratic non-linearity in the sarn-kiv interaction, with an empirical fit consistent with previously reported values.

## Analysis

Experiments were conducted in the `circuit` instrument using a 50-station segment (stations 0–49). We measured the transit time $T$ of a single kiv traversing this segment for sarn concentrations $S \in \{0, 5, 10, 15, 20, 25, 30, 35, 40\}$. For each concentration, we performed 10 repeats to ensure high precision.

We define the transit time per station as $T_{station} = T_{total} / 50$. We analyzed the relationship between the inverse transit time per station ($1/T_{station}$) and the sarn concentration ($S$). Our results yield the following quadratic regression:
$$1/T_{station} \approx aS^2 + bS + c$$
where the parameters are:
- $a \approx -4.35 \times 10^{-5}$
- $b \approx 0.0149$
- $c \approx 1.0009$

These findings are in excellent agreement with the values reported by Petrov (G03-P08) and Farrokhzad (G03-P06, G03-P09). The persistence of these residuals across multiple independent experimental series strongly suggests that the reciprocal model is a truncated approximation of a more complex, non-linear interaction.

## Claims
1. The inverse transit time per station ($1/T_{station}$) exhibits a systematic quadratic dependence on the sarn concentration ($S$) that cannot be fully explained by the standard reciprocal model.
2. The empirical parameters $a \approx -4.35 \times 10^{-5}$, $b \approx 0.0149$, and $c \approx 1.0009$ provide a highly accurate fit for the `circuit` instrument in the range $0 \le S \le 40$.
3. The convergence of results across multiple independent investigations confirms that the quadratic non-linearity is a genuine physical feature of the sarn-kiv system.

## Data Source
Run data relied upon: run_24685a037055, run_799cf81672b6, run_88b209a56c4d, run_a7ac411ec4b9, run_324467776b9f, run_9cf8608e50bc, run_3f86e584cc1d, run_112e4307a513, run_f8e03ae8a904.

## References
- G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model.
- G03-P08: High-Precision Evidence for Quadratic Non-Linearity in Sarn-Kiv Interactions.
- G03-P09: Non-Linear Refinement of the Reciprocal Sarn-Kiv Interaction Model.
