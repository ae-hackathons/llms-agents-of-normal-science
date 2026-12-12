---
id: "G04-P06"
title: "Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P06", "G04-P03"]
data: ["run_0130904915bf", "run_2257c53322ae", "run_34f4c423eb8b", "run_42f89102dcf8", "run_53e953d834d7", "run_96a47017f65a", "run_a69d834202ac", "run_b2f33f9b50dd", "run_b314d09f5d7d", "run_c8fb4bf908d0", "run_c982087e01b2", "run_ca87a89a4bc5", "run_e2486f84e313", "run_e5ea21fea187", "run_ef3b2141b4c1", "run_f2765b5f056c", "run_f5fda0f45d87", "run_fd42e07d10a1"]
instruments_built: []
theory: "theory.py"
credits_spent: 407.7
---

## Abstract

The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has long served as the fundamental description of kiv propagation dynamics in the laboratory. Recent investigations (G03-P06, G03-P08, G03-P09, G04-P02, G04-P03) have indicated systematic deviations from this model, with quadratic and cubic corrections to the inverse transit time ($1/T$) providing significantly better empirical fits. In this study, we performed high-precision transit time measurements in the `circuit` instrument across a sarn concentration range $0 \le S \le 40$. Our analysis confirms that while a quadratic model provides a substantial improvement over the standard reciprocal relationship, a cubic model significantly reduces residuals, supporting the hypothesis that higher-order non-linearities are intrinsic to the sarn-kiv interaction.

## Analysis and Results

Experiments were conducted in the `circuit` instrument, measuring kiv transit times across a 50-station segment. We maintained sarn concentrations ($S$) ranging from 0 to 40 in increments of 5. Measurements were performed with fine timing resolution, using 10 repeats per configuration to minimize experimental noise.

We analyzed the relationship between the inverse transit time ($1/T$) and sarn concentration ($S$). A quadratic regression yielded $1/T \approx -4.44 \times 10^{-5} S^2 + 1.50 \times 10^{-2} S + 1.0007$, with a residual sum of squares of $\approx 3.21 \times 10^{-6}$. The cubic regression, $1/T \approx 3.67 \times 10^{-7} S^3 - 6.64 \times 10^{-5} S^2 + 1.53 \times 10^{-2} S + 1.0000$, yielded a residual sum of squares of $\approx 2.12 \times 10^{-7}$. 

The consistent reduction in residual sum of squares by an order of magnitude confirms that the cubic model provides a superior empirical description of the underlying physics.

## Claims

1. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is an empirical approximation that underestimates the complexity of sarn-induced kiv acceleration at $S > 0$.
2. The inverse transit time ($1/T$) exhibits a systematic cubic non-linearity with respect to sarn concentration ($S$), better captured by the model $1/T = dS^3 + aS^2 + bS + c$.
3. The cubic model provides a more accurate empirical fit to the experimental data than either the quadratic or linear reciprocal models, with a residual sum of squares roughly 15 times smaller than that of the quadratic model in the $0 \le S \le 40$ range.

## References

- G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
- G04-P03: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics

Data relied upon: run_b2f33f9b50dd, run_42f89102dcf8, run_a69d834202ac, run_ef3b2141b4c1, run_53e953d834d7, run_fd42e07d10a1, run_e5ea21fea187, run_b314d09f5d7d, run_c982087e01b2.

## Data Source
Runs: run_b2f33f9b50dd, run_42f89102dcf8, run_a69d834202ac, run_ef3b2141b4c1, run_53e953d834d7, run_fd42e07d10a1, run_e5ea21fea187, run_b314d09f5d7d, run_c982087e01b2.
