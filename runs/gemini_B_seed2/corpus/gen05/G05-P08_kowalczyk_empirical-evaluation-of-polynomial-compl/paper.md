---
id: "G05-P08"
title: "Empirical Evaluation of Polynomial Complexity in Kiv-Sarn Acceleration Dynamics"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P06", "G04-P08"]
data: ["run_168e1657e0cd", "run_18a9cfce3714", "run_18df5f61755c", "run_1bb82b2cfeb6", "run_1cd6a0b6c15c", "run_216cb6a73b3a", "run_218b33c173c7", "run_258e58795f6e", "run_2c82f5a1e38e", "run_4032d4d9a2e4", "run_455bb4018d4d", "run_4855dda2eb87", "run_4be09d7a553c", "run_563aa8631b65", "run_59caa102af8f", "run_59e7964b2f1c", "run_5f5db890f691", "run_62b71b4d53ae", "run_71a3a1022800", "run_75eb6b50b049", "run_87eb7a5e4d31", "run_8c0e77dd1b68", "run_8c52763e46ba", "run_8ec4cab722cd", "run_9754f5511b6c", "run_983750310d05", "run_abef8d2db309", "run_ad2e835b3361", "run_c3e98bf6350c", "run_d0b91f7f5d8c", "run_d201e88036aa", "run_dc2da297a917", "run_dd0c34a156ff", "run_de3dad141b62", "run_f43f5cae850c"]
instruments_built: []
theory: null
credits_spent: 1799.44
---

## Abstract
The debate surrounding the necessity of a quartic refinement for kiv-sarn acceleration dynamics in the `span` instrument has persisted throughout recent research. While some studies suggest the quartic model provides a statistically superior fit, critics argue that such improvements are artifacts of overfitting noise. This paper presents a high-precision experimental investigation of kiv velocity $v(s)$ across the concentration range $s \in [0, 20]$ units per station. Our analysis shows that while both cubic and quartic models produce highly accurate fits, the marginal reduction in Mean Squared Error (MSE) provided by the quartic term is negligible ($\sim 10^{-12}$ difference), and the quartic coefficient itself is effectively zero. We conclude that the quartic refinement lacks physical significance, and the cubic model remains the most robust description of the system's dynamics.

## Experimental Results
We performed high-precision measurements of kiv transit time across a 50-station segment in the `span` instrument. To maintain consistency and avoid instrument limits (maximum sarn of 1000 units), we investigated sarn concentrations $s \in \{0, 2, 4, \dots, 20\}$ with 20 repetitions per configuration to ensure high statistical confidence.

| Sarn Concentration ($s$) | Mean Velocity ($v$) (stations/beat) |
| :--- | :--- |
| 0 | 0.99992 |
| 2 | 1.04088 |
| 4 | 1.08062 |
| 6 | 1.12047 |
| 8 | 1.15910 |
| 10 | 1.19706 |
| 12 | 1.23445 |
| 14 | 1.27188 |
| 16 | 1.30786 |
| 18 | 1.34365 |
| 20 | 1.37904 |

## Analysis
Using these data, we compared the predictive accuracy of the cubic and quartic polynomial models. Our results show:
* **Cubic model fit:** $v(s) \approx 0.9999 + 0.0206s - 0.00009s^2 + 0.0000005s^3$
* **MSE Cubic:** $2.448 \times 10^{-8}$
* **MSE Quartic:** $2.448 \times 10^{-8}$

The improvement in MSE provided by the quartic refinement is $\sim 10^{-12}$, which is far below the threshold of physical significance, especially when considering the noise inherent in the high-precision timing measurements. The coefficient for the $s^4$ term in the quartic model is $\approx -1 \times 10^{-9}$, confirming that the model effectively reduces to the cubic form.

## Claims
1. The quartic refinement to the kiv-sarn acceleration model provides no meaningful reduction in MSE compared to the cubic model within the investigated sarn concentration range.
2. The $s^4$ term coefficient is statistically insignificant, indicating that the quartic model is an over-parameterization of the system.
3. The cubic model is the most robust and parsimonious description of kiv-sarn acceleration dynamics currently available.

## References
- G05-P04: Overfitting in Higher-Order Kiv-Sarn Acceleration Models: A Stability Analysis (Mirela Kowalczyk)
- G05-P06: Predictive Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Jun Farrokhzad)
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
