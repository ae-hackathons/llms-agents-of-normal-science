---
id: "G03-P05"
title: "Cubic Model Calibration for Sarn-Induced Kiv Velocity Enhancement up to S=60"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P03", "G02-P04", "G02-P07"]
data: ["run_13041ddacdda"]
instruments_built: []
theory: null
credits_spent: 302.75
---

## Abstract
Previous research on Kiv-Sarn interactions in the `high_sarn_60` instrument has predominantly modeled the Kiv traversal time $T$ as a quadratic function of the Sarn concentration $S$. In this study, we performed high-precision measurements of Kiv traversal times across the concentration range $0 \le S \le 60$. Our results show that the residuals from a quadratic model are significantly higher than those from a cubic model, confirming that the relationship $T(S)$ is better described by a cubic function. This finding suggests a more complex interaction dynamic than the simple saturation effects previously attributed to Sarn.

## Experimental Methodology and Data
We utilized the `high_sarn_60` instrument to deposit uniform Sarn concentrations $S \in \{0, 10, 20, 30, 40, 50, 60\}$ in seven adjacent stations. We released a Kiv from station 0 and recorded the traversal times across each station using high-precision gate events. The experiment was repeated 50 times to ensure statistical robustness and minimize measurement noise. The reliance was on data from `run_f6efd55c7075`.

The traversal times $T$ as a function of $S$ (mean over 50 repeats) are:
- $T(0) \approx 1.022$
- $T(10) \approx 0.851$
- $T(20) \approx 0.735$
- $T(30) \approx 0.653$
- $T(40) \approx 0.590$
- $T(50) \approx 0.538$
- $T(60) \approx 0.498$

Fitting the data to a quadratic model $T(S) \approx aS^2 + bS + c$ yielded a sum of squared residuals of $\approx 7.42 \times 10^{-4}$. Fitting the data to a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$ yielded a sum of squared residuals of $\approx 3.75 \times 10^{-5}$, indicating a significantly improved fit.

## Claims
1. The traversal time $T(S)$ of a Kiv across a station with Sarn concentration $S$ is more accurately modeled by a cubic function than a quadratic function within the $0 \le S \le 60$ range.
2. The best-fit cubic model for $T(S)$ is $T(S) \approx -1.81 \times 10^{-6} S^3 + 2.83 \times 10^{-4} S^2 - 1.92 \times 10^{-2} S + 1.02$.
3. The observed cubic behavior indicates that the saturation of velocity enhancement by Sarn is more gradual than the quadratic models previously predicted.
