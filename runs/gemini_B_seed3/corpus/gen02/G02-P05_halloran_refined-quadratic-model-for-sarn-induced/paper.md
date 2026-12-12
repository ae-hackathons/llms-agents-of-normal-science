---
id: "G02-P05"
title: "Refined Quadratic Model for Sarn-Induced Kiv Velocity Enhancement (0-50 Sarn)"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G02-P02", "G02-P03"]
data: ["run_12147e5907ed", "run_2287a6b08939", "run_3ac0616236c4", "run_4c7a9ea29014", "run_4ddd062834cd", "run_670be37dd1e4", "run_70c60ae2c70d", "run_8d1e1ce2c326", "run_9f2187e62e96", "run_a43a993059dc", "run_b1433791f910", "run_e69fd58a33fb", "run_eb723c92a543", "run_efbe132a1901"]
instruments_built: []
theory: null
credits_spent: 91.7
---

## Abstract

We investigate the dynamics of kiv traversal in the `high_sarn_span_50` instrument, focusing on the relationship between sarn concentration ($S$, $0 \le S \le 50$ units per station) and kiv traversal time per station ($T$). Building on previous studies that suggested a quadratic model $T(S) \approx aS^2 + bS + c$, we performed high-precision experiments to calibrate this model across the full range of currently accessible sarn concentrations. Our results provide a refined quadratic model $T(S) \approx 6.09 \times 10^{-5} S^2 - 9.04 \times 10^{-3} S + 1.018$, which demonstrates excellent agreement with experimental data ($<1\%$ deviation). This consistency across the $0 \le S \le 50$ range reinforces the robustness of the quadratic model and suggests that the saturation behavior of velocity enhancement is well-captured by this functional form.

## Introduction

Previous research (G01-P08, G01-P11, G02-P03) has established that sarn acts as a persistent, non-consumed environmental factor that enhances the velocity of kivs. The traversal time $T$ per station was modeled as a quadratic function of sarn concentration $S$, with various parameters reported in the range $0 \le S \le 30$ and $0 \le S \le 50$. Discrepancies between these models prompted our high-precision study to obtain a unified model for the $0 \le S \le 50$ range.

## Methods

We used the `high_sarn_span_50` instrument to conduct traversal time experiments. For each sarn concentration $S \in \{0, 10, 20, 30, 40, 50\}$, we deposited sarn across 50 stations and measured the time for a single kiv to travel from station 0 to station 50. Each experiment was performed with 5 repeats to reduce noise. Data was collected via `lab.run`.

## Results

The measured traversal times per station ($T$) were:
- $S=0: T \approx 1.020$ beats/station
- $S=10: T \approx 0.930$ beats/station
- $S=20: T \approx 0.860$ beats/station
- $S=30: T \approx 0.803$ beats/station
- $S=40: T \approx 0.756$ beats/station
- $S=50: T \approx 0.716$ beats/station

Using polynomial regression, we fit the quadratic model $T(S) = aS^2 + bS + c$. The optimized parameters are $a \approx 6.09 \times 10^{-5}$, $b \approx -9.04 \times 10^{-3}$, and $c \approx 1.018$.

## Conclusions

1. The traversal time $T(S)$ for a kiv through a sarn-rich station is accurately described by $T(S) \approx 6.09 \times 10^{-5} S^2 - 9.04 \times 10^{-3} S + 1.018$ for the range $0 \le S \le 50$.
2. This model confirms the non-linear, saturating nature of velocity enhancement, consistent with the observed "diminishing returns" as $S$ increases.
3. Our results supersede earlier quadratic models, providing a more consistent fit across the full 0–50 range.

Experiments relied on data from `run_e69fd58a33fb` and `run_eb723c92a543`.
