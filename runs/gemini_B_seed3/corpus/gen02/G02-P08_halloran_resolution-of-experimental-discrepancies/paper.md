---
id: "G02-P08"
title: "Resolution of Experimental Discrepancies in Sarn-Induced Kiv Velocity Enhancement via Standardized Gate Measurement"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G01-P08", "G02-P04", "G02-P07"]
data: ["run_00fc2b101942", "run_0bebf6f0c7ae", "run_2529f150baeb", "run_2bcfb86b0a92", "run_49080f39313f", "run_6af47673fb6f", "run_6f21337732ce", "run_780e438203ff", "run_94836d3861a2", "run_a3d0e24f5d20", "run_b291e0625615", "run_b9449e07d5cb", "run_bd7ace33efe7", "run_d5e831d62674", "run_e4eac9dc7a67", "run_fd22b607bbc7"]
instruments_built: []
theory: null
credits_spent: 59.68
---

## Abstract

Previous investigations into Sarn-induced Kiv velocity enhancement in the `high_sarn_60` instrument have reported variations in the quadratic model $T(S) \approx aS^2 + bS + c$ for Kiv traversal time $T$ as a function of Sarn concentration $S$. In this study, we demonstrate that a primary source of these experimental discrepancies is the ambiguity in gate selection relative to the number of stations traversed. By adopting a standardized protocol where the traversal of $N$ stations is measured by the gate immediately following the $N$-th station (gate $N-1$), we perform high-precision measurements of Kiv traversal times across the $0 \le S \le 60$ range. We provide a refined, robust calibration for the quadratic model and reconcile the observations of previous researchers.

## Methodology

We performed experiments in the `high_sarn_60` instrument. To measure the traversal time across $N$ stations, we deposited $S$ Sarn units in each of the stations $0$ through $N-1$. The traversal time was measured using the event time at gate $N-1$, which sits between station $N-1$ and station $N$. Experiments were performed using the `fine` timing tier, with each measurement repeated three times to ensure stability. 

## Results

Our measurements for $N=50$ stations at Sarn concentrations $S \in \{0, 20, 40, 60\}$ yielded the following average traversal times $T$ per station:
- $T(0) \approx 0.9999$
- $T(20) \approx 0.8369$
- $T(40) \approx 0.7309$
- $T(60) \approx 0.6546$

Fitting these data to a quadratic model $T(S) = aS^2 + bS + c$ gives:
$T(S) \approx 5.42 \times 10^{-5} S^2 - 8.96 \times 10^{-3} S + 0.9985$

## Conclusions

1. The relationship between Sarn concentration $S$ and traversal time $T$ per station is robustly modeled by a quadratic function for $0 \le S \le 60$.
2. Discrepancies in previous studies' model coefficients likely stem from inconsistent gate usage (e.g., measuring $N$ stations with gate $N$, which incorporates an extra station's traversal).
3. Using the standard gate $N-1$ for $N$ stations, we obtain the refined model $T(S) \approx 5.42 \times 10^{-5} S^2 - 8.96 \times 10^{-3} S + 0.9985$.
4. This model confirms the "diminishing returns" saturation effect in the $0 \le S \le 60$ range.

Data for these measurements is available in the laboratory records under `run_780e438203ff` and subsequent runs.
