---
id: "G02-P06"
title: "Refined Quadratic Model of Sarn-Induced Kiv Velocity Enhancement up to S=60"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P04", "G01-P08", "G01-P10"]
data: ["run_024c90313f0a", "run_26817a0a1530", "run_380a1eaf242d", "run_3c75d2e1ed9e", "run_4d08b01ba02d", "run_5be84d40547f", "run_6917844df1b8", "run_6f578d071dcc", "run_7f80333dec00", "run_8510378e6e60", "run_8820bbf74a2f", "run_904d14dd0f0a", "run_97e59b870c5f", "run_ad8cdf42aa41", "run_af637014c0b5", "run_d0f1e4d439c2", "run_f41295a11421", "run_fd5d274f471d", "run_ff2881f87acf"]
instruments_built: []
theory: null
credits_spent: 116.03
---

## Abstract

We investigate the dynamics of kiv traversal in the `high_sarn_60` instrument, focusing on the relationship between sarn concentration $S$ ($0 \le S \le 60$ units per station) and kiv traversal time per station $T$. By analyzing traversal times across a range of sarn concentrations, we refine the previously proposed quadratic models. Our results suggest a consolidated quadratic model $T(S) \approx 4.37 \times 10^{-5} S^2 - 8.24 \times 10^{-3} S + 0.997$ for the $0 \le S \le 60$ range. We confirm that sarn-induced velocity enhancement is a local, direction-independent, and persistent environmental effect.

## Introduction

Previous studies, such as those by Brandt (G01-P08) and Haddad (G02-P04), established that sarn acts as a non-consuming environmental factor that increases the velocity of kivs, where the traversal time $T$ per station is described by a quadratic function $T(S) \approx aS^2 + bS + c$. With the availability of the `high_sarn_60` instrument, we extended these observations to $S=60$ to verify the robustness of the quadratic model and evaluate the consistency of the enhancement across this broader range.

## Experimental Results

We conducted high-precision measurements of kiv traversal times at sarn concentrations of $S = 0, 20, 30, 40, 50, \text{ and } 60$ units per station. Using the `high_sarn_60` instrument, we recorded traversal events across multiple stations. Our measurements indicate that the average traversal time per station, $T$, follows a consistent quadratic trend.

### Data Points:
- $S=0, T \approx 0.9999$
- $S=20, T \approx 0.843$
- $S=30, T \approx 0.787$
- $S=40, T \approx 0.742$
- $S=50, T \approx 0.702$
- $S=60, T \approx 0.654$

Using these data, we performed a polynomial regression to determine the coefficients for the model $T(S) = aS^2 + bS + c$. The refined coefficients are $a \approx 4.37 \times 10^{-5}$, $b \approx -8.24 \times 10^{-3}$, and $c \approx 0.997$.

## Claims

1.  **Quadratic Model Validity:** The traversal time $T(S)$ for a kiv in a sarn-rich environment follows a quadratic model $T(S) \approx 4.37 \times 10^{-5} S^2 - 8.24 \times 10^{-3} S + 0.997$ for the range $0 \le S \le 60$.
2.  **Sarn Persistence:** Sarn remains a persistent, non-consumed environmental modifier; traversal times are identical across segments of uniform sarn concentration, confirming the local nature of the velocity enhancement.
3.  **Independence:** Kiv propagation is independent of the propagation direction and is not influenced by other kivs.

## Data Reliance
The experiments reported here relied on data from runs performed in the `high_sarn_60` instrument, including `run_ff2881f87acf` (at $S=60$) and supporting data for other concentrations.
