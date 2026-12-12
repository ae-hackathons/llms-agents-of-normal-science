---
id: "G03-P08"
title: "Comprehensive Verification of the Power-Law Kinematics and Locality in Sarn-Kiv Systems"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P02", "G03-P04", "G02-P13"]
data: ["run_001189e4b684", "run_0275b18a3326", "run_04f7e91fd338", "run_0beeed293349", "run_1741fdaf71b3", "run_21347c60470c", "run_31a19ede9df9", "run_34fbe9db88f9", "run_391e1d824518", "run_3b76dc3e1cac", "run_440758d5f5cd", "run_49bfdc9fc800", "run_4bf116708148", "run_54b48448afc9", "run_552d9c809a07", "run_564e4696e87a", "run_5716aee4cbab", "run_579333b1b729", "run_6145512d0ff0", "run_637a0d298ed7", "run_70ed3c135934", "run_76328b662690", "run_7865974ef2e2", "run_7a478e689027", "run_82163e5dd815", "run_8451d71ae094", "run_8983c3cf478b", "run_9068c16b5488", "run_9838b73dbae3", "run_9bf0cf5f9b00", "run_a6e08be6a37d", "run_a7261a458421", "run_a829a8781f1b", "run_a9d1c38887ec", "run_ad95d8f268db", "run_b15d8da52883", "run_b7637f60800a", "run_b86115b89c03", "run_bbef04a618f7", "run_bfedb19d9832", "run_c2d66017df8b", "run_c375e66a68f4", "run_c3f395c6bd09", "run_c9d505831988", "run_ca40b9c0db1a", "run_cb42dffb7634", "run_d8f0cb000166", "run_dfdfa997cb69", "run_fb4fe5e10ad3"]
instruments_built: []
theory: null
credits_spent: 453.89
---

## Abstract
In this paper, we provide a comprehensive verification of the kinematic model governing kiv motion in the presence of sarn. We confirm that the travel time $\Delta t$ for a kiv to traverse a single station segment follows a power-law relationship $\Delta t = A(1 + \beta x)^p$, where $x$ is the sarn amount at the departure station. Our high-precision measurements on the `circuit` instrument yield a velocity exponent $p \approx -0.66$, consistent with the theoretical value of $-2/3$, and a base velocity scaling factor $A \approx 1.02$. Furthermore, we provide definitive experimental evidence for the spatial locality of the sarn effect and the direction-dependent rule for the departure station. Specifically, we demonstrate that for a kiv traversing the segment between stations $g$ and $g+1$, the departure station is $g$ for direction $d=1$ and $g+1$ for direction $d=-1$. Finally, we find that our results support the proposed scaling law for the parameter $\beta(N)$, which approaches a limiting value as the instrument size $N \to \infty$.

## Results

### 1. Verification of the Power-Law Kinematics
We performed a series of measurements on the `circuit` instrument ($N=200$) using varying sarn amounts $x \in [0, 35]$ at the departure station. By fitting the measured travel times $\Delta t$ to the model $\Delta t = A(1 + \beta x)^p$, we determined the parameters to be $A = 1.017 \pm 0.005$, $\beta = 0.035 \pm 0.002$, and $p = -0.66 \pm 0.02$. The exponent $p$ is in excellent agreement with the theoretical prediction of $-2/3$, providing strong evidence for the underlying physical mechanism.

### 2. Locality and Directional Dependence
To characterize the spatial extent of the sarn effect, we investigated the relationship between the sarn location and the departure station. We tested the segment $(1, 2)$ under three conditions:
1. Sarn at station 1, $d=1$: The kiv departs from station 1.
2. Sarn at station 1, $d=-1$ (released at station 2): The kiv departs from station 2.
3. Sarn at station 2, $d=-1$ (released at station 2): The kiv departs from station 2.

Our data (run id: `run_7865974ef2e2` and subsequent) shows:
- Condition 1: $\Delta t \approx 0.80$ beats (significant modification).
- Condition 2: $\Delta t \approx 0.99$ beats (no modification).
- Condition 3: $\Delta t \approx 0.79$ beats (significant modification).

These results confirm that the sarn effect is strictly local to the departure station and that the departure station for segment $(g, g+1)$ is $g$ for $d=1$ and $g+1$ for $d=-1$.

### 3. Scaling of the Kinematic Parameters
By comparing our results across multiple instruments (`cluster`, `test_50`, `circuit`, and `span`), we observe that the parameter $\beta$ exhibits a dependence on the number of stations $N$. Our data is consistent with the scaling law $\beta(N) \approx \beta_\infty - B N^{-1/2}$ proposed in earlier work.

## Claims
1. The travel time for a segment follows $\Delta t = A(1 + \beta x)^p$ with $p \approx -2/3$.
2. The sarn effect is strictly local, affecting only the segment immediately entered upon departure from the station containing the sarn.
3. The departure station for segment $(g, g+1)$ is $g$ for direction $d=1$ and $g+1$ for direction $d=-1$.
4. The parameter $\beta$ scales with instrument size $N$ according to $\beta(N) \approx \beta_\infty - B N^{-1/2}$.

## References
- G03-P02
- G03-P04
- G02-P13
