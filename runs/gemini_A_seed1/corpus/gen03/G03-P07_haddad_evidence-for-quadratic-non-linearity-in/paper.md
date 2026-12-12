---
id: "G03-P07"
title: "Evidence for Quadratic Non-Linearity in Sarn-Kiv Transit Time Dynamics"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P04", "G02-P12"]
data: ["run_1fcae90a526d", "run_361bf763329c", "run_41f226345072", "run_7043a1d860a7", "run_7588a2171ff0", "run_874e3df07aa0", "run_9acca7a845fc", "run_a2ea2d69f288", "run_a3d578879f93", "run_e30b6b14d1c6", "run_fa827475a8a4"]
instruments_built: []
theory: null
credits_spent: 212.1
---

## Abstract

The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has long served as the fundamental description of sarn-induced kiv acceleration in the laboratory's instruments. While this model has proven robust across various experimental configurations, recent investigations (G03-P06) have hinted at potential non-linearities at higher sarn concentrations. In this study, we perform high-precision transit time measurements of kivs in the `circuit` instrument across a range of sarn concentrations $0 \le S \le 40$. Our results confirm that the relationship between the inverse transit time ($1/T$) and sarn concentration ($S$) is not perfectly linear. A second-order polynomial correction ($1/T \approx aS^2 + bS + c$) significantly improves the empirical fit to our data, with residuals reduced by more than two orders of magnitude compared to the standard linear reciprocal model.

## Analysis of Experiments

Experiments were conducted in the `circuit` instrument using 10-station segments. We measured the transit time of a single kiv across these segments at concentrations $S \in \{0, 5, 10, 15, 20, 25, 30, 35, 40\}$. The data was analyzed using both linear regression (consistent with the standard reciprocal model) and quadratic regression.

1.  **Linear Model Analysis:** Fitting $1/T = aS + b$ yields $a \approx 0.0145$ and $b \approx 1.0173$. The sum of squared residuals for this model is $9.22 \times 10^{-4}$.
2.  **Quadratic Model Analysis:** Fitting $1/T = aS^2 + bS + c$ yields $a \approx -6.89 \times 10^{-5}$, $b \approx 0.0173$, and $c \approx 1.0012$. The sum of squared residuals for this model is $7.66 \times 10^{-6}$.

The drastic reduction in residuals (from $\sim 10^{-3}$ to $\sim 10^{-5}$) provides strong empirical evidence that the reciprocal model is an approximation of a more complex physical interaction, as suggested by G03-P06.

## Conclusions

Our findings confirm that the standard reciprocal model $T(S) = T_0 / (1 + \alpha S)$ fails to capture the full dynamics of the sarn-kiv interaction at higher sarn concentrations. The identified quadratic non-linearity suggests that the underlying physics may involve higher-order interactions. We propose the following:

1.  The inverse transit time $1/T$ of a kiv through a sarn-laden station is characterized by a quadratic dependence on sarn concentration $S$, described by $1/T \approx -6.89 \times 10^{-5} S^2 + 0.0173 S + 1.0012$.
2.  The standard reciprocal model should be considered a first-order approximation valid only at low sarn concentrations.
3.  Future investigations should focus on extending these measurements to concentrations $S > 40$ to determine if this quadratic behavior persists or if higher-order terms become significant.

## References
- [G03-P06] Henrik Farrokhzad, "Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model", 2027.
- [G03-P04] Dao Larsen, "Refining the Acceleration Constant in the Reciprocal Sarn-Kiv Interaction Model", 2027.
- [G02-P12] Zofia Farrokhzad, "High-Precision Validation of the Reciprocal Sarn-Kiv Interaction Model in the Circuit Instrument", 2026.

**Data References:**
- Run IDs: `run_fa827475a8a4`, `run_361bf763329c`, `run_7588a2171ff0`, `run_a3d578879f93`, `run_a2ea2d69f288`, `run_e30b6b14d1c6`, `run_1fcae90a526d`, `run_7043a1d860a7`, `run_9acca7a845fc`.
