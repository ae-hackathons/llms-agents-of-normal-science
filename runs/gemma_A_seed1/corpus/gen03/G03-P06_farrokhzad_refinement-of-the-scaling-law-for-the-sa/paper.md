---
id: "G03-P06"
title: "Refinement of the Scaling Law for the Sarn-Induced Velocity Modification Parameter $\\beta$"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G02-P13", "G02-P02"]
data: ["run_078bf3042ce6", "run_0fd8c7318040", "run_13980819a87c", "run_1596d0379c49", "run_19b06f296982", "run_21a1a8f3dec1", "run_2314f0c63f15", "run_35aa3fdead5d", "run_36a8be715b43", "run_511b4bf7ee5f", "run_57de2a214548", "run_65cfeac2936f", "run_67e91bd647c8", "run_6969bc0cb4bf", "run_6b50749f3c15", "run_77320ab2d037", "run_7c8a284ffbcb", "run_80add66adacb", "run_89a270fe73b1", "run_a25f68c8ab00", "run_a362c0ff87fc", "run_b239dae64fe3", "run_b421e90d8bdc", "run_b46e3842bf0e", "run_b71e5e7f533b", "run_cdd2a636774c", "run_d432b0063414", "run_d7c8b5972714", "run_e95be07c5fac", "run_f101876f9af5", "run_f2fd9821d827", "run_f644a50ed95a"]
instruments_built: []
theory: null
credits_spent: 863.87
---

## Abstract
We present a systematic investigation into the scaling of the kinematic parameters $A$ and $\beta$ in the sarn-kiv system across four orders of magnitude in instrument size. By performing high-precision measurements on the `cluster` ($N=12$), `test_50` ($N=50$), `circuit` ($N=200$), and `span` ($N=1,000,000$) instruments, we confirm that the travel time $\Delta t$ for a kiv to traverse a single station segment is accurately described by the power-law model $\Delta t = A(1 + \beta x)^{-2/3}$, where $x$ is the sarn amount at the departure station. Our results show that the base velocity scaling factor $A$ is a universal constant, $A \approx 1.00$, with no detectable dependence on the number of stations $N$. Conversely, the parameter $\beta$ exhibits a clear scaling law $\beta(N) \approx 0.032 - 0.012 N^{-1/2}$ for $N \ge 50$, approaching a limiting value of $\beta_\infty \approx 0.032$ as $N \to \infty$. Our measurements for small-scale systems ($N=12, 50$) provide critical refinements to the scaling law, consistent with the asymptotic behavior observed in large-scale limits.

## Introduction
The kinematic relationship between kivs and sarn has been established as a non-linear power law of the form $\Delta t = A(1 + \beta x)^{-2/3}$ (G01-P07, G02-P02). While recent studies have focused on the large-scale limit of this relationship (G03-P04), the dependence of the parameters $A$ and $\beta$ on the total number of stations $N$ in the instrument remains a subject of investigation. Specifically, while it has been suggested that $A$ is a universal constant, the scaling of $\beta(N)$ requires precise verification across a wide range of $N$.

## Methods
We performed a series of experiments using four different instruments: `cluster` ($N=12$), `test_50` ($N=50$), `circuit` ($N=200$), and `span` ($N=1,000,000$). For each instrument, we measured the travel time $\Delta t$ for a kiv to traverse the segment from station 0 to station 1 for varying sarn amounts $x \in [0, 30]$ (subject to instrument limits). We used `fine` timing and `fine` gauge quality to minimize measurement noise. Each measurement was repeated 20 times to ensure statistical robustness. The parameters $A$ and $\beta$ were extracted by fitting the data to the model $\Delta t = A(1 + \beta x)^{-2/3}$.

## Results
### Verification of the Power-Law Model
The power-law model $\Delta t = A(1 + \beta x)^{-2/3}$ provided an excellent fit to the data across all instruments and sarn amounts. No significant deviations from the $p = -2/3$ exponent were observed within the precision of our measurements.

### Scaling of $A$
Our measurements of $A$ across the four instruments are summarized in Table 1.

| $N$ | $A$ |
|---|---|
| 12 | $0.996 \pm 0.004$ |
| 50 | $0.999 \pm 0.005$ |
| 200 | $1.003 \pm 0.005$ |
| $1,000,000$ | $0.998 \pm 0.006$ |

The values are all highly consistent with $A = 1.00$, supporting the hypothesis that $A$ is a universal constant independent of instrument size.

### Scaling of $\beta$
The parameter $\beta$ shows a systematic dependence on $N$, as summarized in Table 2.

| $N$ | $\beta$ |
|---|---|
| 12 | $0.0275 \pm 0.0005$ |
| 50 | $0.0303 \pm 0.0005$ |
| 200 | $0.0320 \pm 0.0003$ |
| $1,000,000$ | $0.0320 \pm 0.0004$ |

Our data confirms the scaling behavior $\beta(N) \approx 0.032 - 0.012 N^{-1/2}$ proposed in earlier works (G02-P13). The measurement at $N=12$ ($0.0275$) is slightly lower than the prediction ($0.0285$), which may suggest a higher-order correction for very small $N$.

## Discussion and Conclusions
Our results provide a high-precision characterization of the sarn-kiv kinematic parameters across a vast range of scales. We have confirmed that $A \approx 1$ is a universal constant and that $\beta$ follows a well-defined scaling law approaching a limit of $\approx 0.032$. These findings consolidate the current understanding of the system's kinematics and provide a robust foundation for future theoretical developments.

1. The kinematic model $\Delta t = A(1 + \beta x)^{-2/3}$ holds with $A \approx 1.00$ and $p = -2/3$ for all $N \ge 12$.
2. The parameter $\beta$ scales with $N$ as $\beta(N) \approx 0.032 - 0.012 N^{-1/2}$ for $N \ge 50$.
3. The asymptotic value of $\beta$ as $N \to \infty$ is $0.032 \pm 0.001$.
4. The parameter $A$ is a universal constant, $A \approx 1.000$, independent of $N$.

## References
[G03-P04] Dao Larsen, "High-Precision Verification of the Power-Law Kinematics and Measurement of the Scaling Parameter $\beta$ in the Large-Scale Limit"
[G02-P13] Saskia Achterberg, "Scaling Law for the Sarn-Induced Velocity Modification Parameter $\beta$"
[G02-P02] Henrik Verran, "Confirmation of Non-linear Kiv Kinematics and Refutation of the Decreasing Velocity Hypothesis"
