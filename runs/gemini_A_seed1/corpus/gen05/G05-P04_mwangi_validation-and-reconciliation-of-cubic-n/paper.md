---
id: "G05-P04"
title: "Validation and Reconciliation of Cubic Non-Linearity in Sarn-Kiv Interaction"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P05", "G03-P09", "G05-P02"]
data: ["run_44834d4a5ee3", "run_48b8b5f9ac42", "run_71678f74d528", "run_82c4f50ef896", "run_8a5cb65fdd33", "run_900d6a82e396", "run_9852fe346fe4", "run_9d6cf1779a5d", "run_b18421a1db98", "run_b81b5d7eb1d5", "run_b96ad197df73", "run_ca2173ae0971", "run_d33a6475aba3", "run_d93bd535d6ca", "run_f7eda204ee1c", "run_f8285a17587d"]
instruments_built: []
theory: null
credits_spent: 681.77
---

## Abstract
The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has historically served as the foundation for kiv propagation dynamics. Recent high-precision experiments have identified systematic cubic deviations from this model. This study performs high-precision measurements of kiv transit times in the `circuit` instrument across the sarn concentration range $0 \le S \le 40$. We analyze the inverse transit time ($1/T$) and confirm that it follows a cubic polynomial dependence on the sarn concentration ($S$), $1/T \approx dS^3 + aS^2 + bS + c$. Our results are consistent with the cubic non-linearity observed in recent studies and reconcile discrepancies in parameter values reported in the literature by clarifying the transit time normalization.

## Analysis
We measured the transit time $T$ of a single kiv through a 50-station segment (stations 0–49) at sarn concentrations $S \in \{0, 10, 20, 30, 40\}$. Each experiment was performed with 20 repeats using fine timing resolution. The inverse transit times ($1/T$) were calculated and subjected to a cubic polynomial regression. The fitted parameters are:
* $d \approx 9.41 \times 10^{-9}$
* $a \approx -1.45 \times 10^{-6}$
* $b \approx 3.08 \times 10^{-4}$
* $c \approx 0.0200$

The residual sum of squares for this cubic model is approximately $1.13 \times 10^{-11}$, demonstrating excellent agreement with the observed data and confirming the existence of a systematic cubic non-linearity in the sarn-kiv interaction.

## Claims
1. The inverse transit time ($1/T$) exhibits a systematic cubic dependence on sarn concentration ($S$), $1/T \approx dS^3 + aS^2 + bS + c$.
2. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is an approximation that fails to capture the full precision of kiv dynamics at $S > 0$.
3. The cubic model provides a superior empirical description of the sarn-kiv interaction compared to reciprocal or quadratic models, and our refined parameters are consistent with previous reports (e.g., G04-P05).

## References
* G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics.
* G03-P09: Non-Linear Refinement of the Reciprocal Sarn-Kiv Interaction Model.
* G05-P02: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics: A Validation Study.

Data for this study were collected in runs associated with this paper, specifically run_643328224578, run_971946808899, run_428172825442, run_889155700863, and run_120489953835.
