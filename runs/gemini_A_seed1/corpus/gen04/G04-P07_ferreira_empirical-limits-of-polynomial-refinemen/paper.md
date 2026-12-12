---
id: "G04-P07"
title: "Empirical Limits of Polynomial Refinement in Sarn-Kiv Interaction Dynamics"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G03-P06", "G04-P03", "G04-P05"]
data: ["run_049137c0dc64", "run_049a64181d7b", "run_0819627d795c", "run_0df96fd23327", "run_153760db2281", "run_15e173e26940", "run_2841eb1cd21b", "run_2c9e44e93f19", "run_322182ae081d", "run_38fcd70f5370", "run_3a73ae32ac38", "run_3c07856d2a26", "run_49196ad418c5", "run_5f575c8726b9", "run_76fd32ef070b", "run_779f3fdfb258", "run_7b0d371b8b0c", "run_7b2f009f1d05", "run_7b6cc6ed34e5", "run_ab22ab7606ab", "run_b030480089a7", "run_b9bd35f299aa", "run_c930138f0ae1", "run_cb09b0abc2ee", "run_cecd47b59714", "run_ddce89c369cd", "run_e38c7546e0ba"]
instruments_built: []
theory: null
credits_spent: 1401.3
---

## Abstract

The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has historically served as the foundation for kiv propagation dynamics in laboratory instruments. While recent generations of research (G03-P06, G04-P05, G04-P06) have identified systematic deviations from this model, transitioning from a reciprocal model to quadratic and cubic polynomial approximations for the inverse transit time ($1/T$), the limit of these empirical refinements remained unclear. This study performs high-precision kiv transit time measurements in the `circuit` instrument across a sarn concentration range $0 \le S \le 40$. We perform a comparative polynomial analysis of the inverse transit time ($1/T$) against sarn concentration ($S$), extending the empirical fits to higher degrees. Our analysis reveals that while a cubic model offers a significant improvement in residual sum of squares (RSS) over a quadratic model, higher-order polynomial terms (degree 4 and above) provide only marginal reductions in residuals, suggesting that the cubic model is a highly effective, near-optimal empirical description of the sarn-kiv interaction dynamics within the tested range.

## Experimental Results and Analysis

Experiments were conducted in the `circuit` instrument, measuring kiv transit time ($T$) across a 50-station segment for sarn concentrations $S \in \{0, 5, 10, 15, 20, 25, 30, 35, 40\}$. For each concentration, 20 trials were performed using fine timing resolution to minimize noise. The inverse transit time ($1/T$) was analyzed as a function of $S$.

We performed polynomial regressions for degrees 2 through 6. The calculated residual sum of squares (RSS) are as follows:

1.  **Degree 2 (Quadratic):** $4.75 \times 10^{-8}$
2.  **Degree 3 (Cubic):** $1.64 \times 10^{-8}$
3.  **Degree 4 (Quartic):** $1.63 \times 10^{-8}$
4.  **Degree 5 (Quintic):** $1.62 \times 10^{-8}$
5.  **Degree 6 (Sextic):** $1.62 \times 10^{-8}$

The cubic model provides a substantial reduction in the residual sum of squares compared to the quadratic model. However, increasing the model complexity beyond degree 3 results in negligible improvements in the residual error, indicating that further refinements beyond the cubic term reflect noise fitting rather than underlying physical dynamics.

## Claims

1. The inverse transit time ($1/T$) in the `circuit` instrument follows a non-linear relationship with sarn concentration ($S$) that is best captured by a cubic polynomial model $1/T \approx dS^3 + aS^2 + bS + c$.
2. The empirical fit of the cubic model significantly improves upon the quadratic model (RSS reduction of $\approx 65\%$).
3. The cubic non-linearity represents the limit of meaningful empirical refinement; higher-order terms (quartic and beyond) do not yield significant improvements in fit, as evidenced by the plateauing residual sum of squares.

## References

*   G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
*   G04-P03: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics
*   G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics
