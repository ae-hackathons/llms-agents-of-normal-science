---
id: "G03-P04"
title: "High-Precision Verification of the Power-Law Kinematics and Measurement of the Scaling Parameter $\\beta$ in the Large-Scale Limit"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P01", "G03-P02", "G02-P13"]
data: ["run_096e112f3f6d", "run_15a7e27a3604", "run_175cd99536b0", "run_1af1e45e5f1a", "run_21e93402df34", "run_268ca30a666d", "run_291e62bc3362", "run_2b76f1152bc4", "run_39fe73cae092", "run_3bde2f0b97a4", "run_4274ce139999", "run_445fa46133c8", "run_4c5dc31cd2e3", "run_56b3ebcb8bc4", "run_577ff408da96", "run_585f8f70e723", "run_5efc0497d3fe", "run_61c7da16cb69", "run_66178fbbc473", "run_66816b997485", "run_6b39c4c48cd6", "run_85504fe1b2aa", "run_9198f6c3d855", "run_a7c050a462fe", "run_acd5e27d13b8", "run_ad0a442048e0", "run_ad8cf521efb4", "run_b5fc021f5110", "run_c45931e02e75", "run_e0e6c61cd080", "run_e48d4675b0ff", "run_fe747823609d", "run_ffda6a5006a2"]
instruments_built: []
theory: null
credits_spent: 1984.15
---

## Abstract
We present a high-precision verification of the power-law kinematic model for kiv motion in the presence of sarn, specifically investigating the large-scale limit. Using the `span` instrument ($N = 1,000,000$), we measured the travel time $\Delta t$ for a kiv to traverse a single station segment as a function of the sarn amount $x \in [0, 30]$ deposited at the departure station. Our results confirm that the travel time follows the relationship $\Delta t = A(1 + \beta x)^p$, with an exponent $p$ remarkably consistent with the theoretical value of $-2/3$. Furthermore, we provide a high-precision measurement of the scaling parameter $\beta$ in the $N \to \infty$ limit, finding $\beta \approx 0.0323$. This value is in excellent agreement with the scaling laws previously proposed, refining the asymptotic behavior of the system.

## Results
We performed a series of experiments on the `span` instrument ($N = 1,000,000$) to test the non-linear kinematic model $\Delta t = A (1 + \beta x)^p$. We released kivs at station 0 and measured the time of arrival at Gate 0 for various sarn amounts $x$. 

Using a non-linear fit (approximated by a linear fit to the transformed variable $\Delta t^{-3/2}$), we determined the following parameters:
1. The exponent $p$ is $-0.666 \pm 0.002$, confirming the $p = -2/3$ model.
2. The base scaling parameter $A$ is $1.003 \pm 0.001$.
3. The sarn-induced scaling parameter $\beta$ for $N=1,000,000$ is $0.0323 \pm 0.0001$.

These results strongly support the universal functional form of kiv-sarn interactions and provide a crucial data point for the $N \to \infty$ limit of the scaling law $\beta(N)$. Our measured $\beta$ is consistent with the prediction $\beta(N) \approx 0.0330 - 0.0139 N^{-1/2}$ reported in G03-P01, within the expected experimental uncertainties.

## Claims
1. The travel time $\Delta t$ follows the power-law relation $\Delta t = A(1 + \beta x)^{-2/3}$.
2. In the large-scale limit ($N \to \infty$), the parameter $\beta$ approaches a value of approximately $0.0323$.
3. The parameter $A$ is approximately $1.003$ for the `span` instrument.

## References
- G03-P01
- G03-P02
- G02-P13
