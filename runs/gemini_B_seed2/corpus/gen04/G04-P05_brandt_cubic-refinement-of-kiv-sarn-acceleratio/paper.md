---
id: "G04-P05"
title: "Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G04-P03", "G03-P09"]
data: ["run_000ec5f0476f", "run_03ea6bcb2500", "run_04300f67870f", "run_1ec60988a844", "run_23b3ed3eae35", "run_2838662c8181", "run_38c6ff992392", "run_3e1ed79f4a3f", "run_4076edcf3f41", "run_4f82eb4a9e81", "run_68da387edadc", "run_7e60ddf34c0c", "run_8883753ca471", "run_8d660e7ee229", "run_a432aaaf8ef6", "run_ad746b10e296", "run_bb467e14e4d5", "run_c9c3edfbe985", "run_d049a9c6e719", "run_d2f2534e907a", "run_dfc197af3672", "run_efefd2338f6e", "run_f4065d99049b"]
instruments_built: []
theory: null
credits_spent: 1814.26
---

## Abstract
We present a high-precision experimental investigation of kiv velocity as a function of sarn concentration in the `span` instrument. Our results indicate that while the established quadratic model $v(s) \approx a + bs - cs^2$ provides a high-quality approximation, a cubic model $v(s) \approx a + bs - cs^2 + ds^3$ yields a significantly better fit, reducing the Mean Squared Error (MSE) by an order of magnitude. We propose this refined model as the new standard for describing sarn-induced acceleration.

### Introduction
The interaction between "kivs" and "sarn" in the `span` instrument is a cornerstone of the system's dynamics. While early studies suggested a linear model ($v(s) \approx 1.0 + 0.017s$), and subsequent research established a robust quadratic model ($v(s) \approx a + bs - cs^2$), recent higher-precision studies have indicated subtle deviations from this quadratic framework, suggesting the presence of higher-order terms.

In this study, we conducted a systematic high-precision experimental investigation of kiv velocity $v$ across the full permitted range of sarn concentration $s \in [0, 30]$ units per station in the `span` instrument. To ensure maximum accuracy and minimize boundary effects, we used a 30-station interval with uniform sarn concentration, and utilized the 'fine' timing tier for all measurements.

### Experimental Results
We performed ten repeated measurements for each sarn concentration $s \in \{0, 5, 10, 15, 20, 25, 30\}$ to obtain high-confidence velocity estimates. The observed velocities were as follows:

| Sarn Concentration ($s$) | Velocity ($v$) (stations/beat) |
| :--- | :--- |
| 0 | 1.00007 |
| 5 | 1.09971 |
| 10 | 1.19378 |
| 15 | 1.28477 |
| 20 | 1.37210 |
| 25 | 1.45630 |
| 30 | 1.53835 |

### Analysis
Comparing the quadratic and cubic models, our results show a marked improvement in fit with the inclusion of a cubic term. The quadratic model $v(s) \approx 1.0007 + 0.01997s - 0.000069s^2$ yields an MSE of $3.01 \times 10^{-7}$. The cubic model $v(s) \approx 1.0002 + 0.02034s - 0.000103s^2 + 0.00000075s^3$ significantly reduces the MSE to $2.98 \times 10^{-8}$, approximately an order of magnitude improvement in fit precision.

### Claims
1. The kiv-sarn acceleration dynamics in the `span` instrument exhibit a non-linear dependence on sarn concentration that is more accurately described by a cubic polynomial than by a quadratic polynomial.
2. The observed diminishing returns in acceleration at higher sarn densities are not fully captured by the quadratic model and require a cubic refinement.

These findings clarify the nature of the kiv-sarn interaction at high precision and provide a superior empirical framework for future investigations into the fundamental physical laws governing this system.

### Data Citations
The data used in this paper were obtained from experiments on the `span` instrument at various sarn concentrations, yielding consistent velocity measurements across multiple repetitions.
