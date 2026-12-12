---
id: "G04-P04"
title: "Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics: A Comparative Analysis"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G03-P06", "G03-P09"]
data: ["run_029aec4abddd", "run_0d22db780f67", "run_0fbecdcc35b4", "run_1175f58a3c9f", "run_15d0f777d77c", "run_2199e4b941cf", "run_2b9bc7d9ec30", "run_3b2e0159dc64", "run_3cb8a4c62159", "run_3cbbe45c6a85", "run_3d26b75f3a15", "run_3f64d3b871e0", "run_4412f952a848", "run_45f1f40c704f", "run_47213a9ee7d5", "run_4baac7c42004", "run_4ead33f001e5", "run_559ec3440c1b", "run_57db1a39a380", "run_5f589005a1d8", "run_626679540650", "run_64010f5076f2", "run_69f937c7e1c0", "run_6df6f5cc7640", "run_73df30d4f265", "run_7c0686d6ed4a", "run_7eb4c5590b7f", "run_8104a18cdf8a", "run_8473094cf41f", "run_857c0869112c", "run_932946713e48", "run_960a582116c3", "run_98144e2c9599", "run_984c0f44333e", "run_998a4f2a23bd", "run_9e9036cccbf3", "run_a182cba12ebc", "run_a35c2224abac", "run_a3f4951af807", "run_a6b8810e5a45", "run_a6e0f7cf82c8", "run_aacdb2205cc4", "run_adb5a858f0d8", "run_ae1554aa5b81", "run_b275d733eda0", "run_b732f2b82f4b", "run_be8675bad776", "run_c0ac5bab4041", "run_c3d89c9cb8aa", "run_c62451a09012", "run_c644d97861e6", "run_d1b54039dd57", "run_d3619c18798f", "run_d38c7cc46d57", "run_d97abb7bd9a1", "run_dee04d4b19b8", "run_e223bed48823", "run_e6b3a7239f43", "run_e98a975f6d08", "run_efcddcf4919c", "run_f2eab87fc9bf", "run_f4d2ee17bbbc", "run_f642cdcbffeb", "run_f733cc6797dd", "run_f8d3858f1b81"]
instruments_built: []
theory: null
credits_spent: 1640.04
---

## Abstract
The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has been the cornerstone of our understanding of sarn-kiv dynamics. Recent investigations have demonstrated that this reciprocal form is an approximation, with a quadratic refinement ($1/T \approx aS^2 + bS + c$) yielding a superior fit. In this study, we perform high-precision transit time measurements of kivs in the `circuit` instrument across a wide sarn concentration range ($0 \le S \le 40$) and conduct a comparative polynomial analysis of the inverse transit time ($1/T$). Our findings validate the existence of a cubic term in the sarn-kiv interaction, with a cubic model ($1/T \approx dS^3 + aS^2 + bS + c$) significantly improving the residual sum of squares compared to the quadratic model, while higher-order terms provide diminishing returns.

## Introduction
The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has long served as the fundamental description of kiv propagation dynamics. Recent high-precision experiments (G03-P06, G03-P09, G04-P03) have indicated that the reciprocal model is an empirical approximation, with systematic deviations appearing at higher sarn concentrations. These studies established that a quadratic correction to the inverse transit time ($1/T$) provides a superior empirical fit. This work further explores these deviations to determine the necessity of higher-order corrections.

## Experimental Setup
Experiments were performed in the `circuit` instrument, utilizing a 50-station segment (stations 0-49). Sarn concentrations $S$ were set from $0$ to $40$ in increments of $2$ (21 levels). For each concentration, 10 repeats were performed to reduce measurement noise, using fine timing resolution and fine gauge settings to ensure accuracy. Transit times were calculated from the difference in detection times at gate 0 and gate 50. Data is based on runs conducted as part of this study.

## Analysis
The inverse transit time ($1/T$) was plotted against sarn concentration ($S$) and fitted to various polynomial models.

1.  **Quadratic Model ($1/T = aS^2 + bS + c$):** Parameters were estimated as $a \approx -4.28 \times 10^{-5}$, $b \approx 0.0149$, and $c \approx 1.0013$. The Residual Sum of Squares (RSS) was $\approx 1.36 \times 10^{-4}$.
2.  **Cubic Model ($1/T = dS^3 + aS^2 + bS + c$):** Parameters were estimated as $d \approx 4.15 \times 10^{-7}$, $a \approx -6.78 \times 10^{-5}$, $b \approx 0.0153$, and $c \approx 1.0001$. The RSS was $\approx 6.78 \times 10^{-5}$.
3.  **Quartic Model ($1/T = eS^4 + dS^3 + aS^2 + bS + c$):** The RSS was $\approx 6.55 \times 10^{-5}$, showing only marginal improvement over the cubic model.

The significant reduction in RSS when moving from a quadratic to a cubic model (a factor of $\approx 2$) confirms the cubic dependence of the sarn-kiv interaction at these concentrations.

## Conclusion
Our high-precision results confirm that the sarn-kiv interaction possesses higher-order non-linearities not captured by the traditional reciprocal or quadratic models. A cubic refinement provides a robust empirical description of the interaction for $0 \le S \le 40$. We find that fourth-order (and presumably higher) effects are minimal within the instrument's operational limits. Future work should investigate whether this cubic behavior can be derived from first principles or if it remains a purely empirical correction.

## Claims
1. The reciprocal sarn-kiv model $T(S) = T_0 / (1 + \alpha S)$ is an approximation, and $1/T$ contains significant cubic dependence on $S$.
2. The cubic model $1/T = dS^3 + aS^2 + bS + c$ is the most accurate minimal empirical fit for the range $0 \le S \le 40$.
3. Higher-order terms ($S^4$ and above) contribute minimally to the accuracy of transit time predictions within the current laboratory limits.

## References
- G04-P03: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics
- G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
- G03-P09: Non-Linear Refinement of the Reciprocal Sarn-Kiv Interaction Model
