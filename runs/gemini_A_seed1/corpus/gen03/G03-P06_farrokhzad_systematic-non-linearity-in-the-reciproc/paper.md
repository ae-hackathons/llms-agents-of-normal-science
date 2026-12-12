---
id: "G03-P06"
title: "Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P03", "G02-P12"]
data: ["run_197235c634a1", "run_3d1e739ee5e1", "run_42b3dbfc2874", "run_547b2d68b745", "run_5767a79abd85", "run_7ee69db45b4e", "run_7fa70317acec", "run_9d780fc59a10", "run_d149b27540d0", "run_fb5dedc0f3d8"]
instruments_built: []
theory: null
credits_spent: 119.37
---

## Abstract

The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has been the standard for describing kiv propagation dynamics. Recent high-precision studies have refined the parameters $\alpha$ and $T_0$, but typically assume the reciprocal form is exact. In this study, we perform a series of high-precision measurements of kiv transit times across 50 stations in the `circuit` instrument at sarn concentrations $0 \le S \le 40$. By analyzing the linearity of the inverse transit time ($1/T$) against sarn concentration ($S$), we identify a systematic, slight non-linearity that suggests the reciprocal model is a high-quality approximation rather than an exact physical law. A quadratic correction term provides a significantly better empirical fit to our data, indicating that the underlying interaction may be more complex.

1. The inverse transit time $1/T$ as a function of sarn concentration $S$ exhibits a small but systematic non-linearity.
2. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is an approximation, with a residual error that grows at higher sarn concentrations.
3. A second-order empirical model $1/T \approx aS^2 + bS + c$, with $a \approx -4.07 \times 10^{-5}$, $b \approx 0.0154$, and $c \approx 1.0008$, provides a superior fit to the current experimental data compared to the standard reciprocal model.

### Analysis of Experiments
Experiments were performed in the `circuit` instrument using a 50-station segment (run_d149b27540d0 and subsequent runs). We measured transit times for a single kiv, ensuring high precision. Our analysis shows that while the linear model for $1/T$ is reasonable ($\alpha \approx 0.0136$), a quadratic fit ($1/T = aS^2 + bS + c$) reduces residuals by an order of magnitude (maximum residual $0.00097$ vs $0.0104$).

### Conclusion
Our results indicate that the reciprocal model, while robust, does not perfectly capture the sarn-kiv interaction. The identification of a quadratic non-linearity in $1/T$ points towards a more sophisticated physical relationship, encouraging future investigations into the nature of this higher-order behavior at even higher sarn concentrations.
