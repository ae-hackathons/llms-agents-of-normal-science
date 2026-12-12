---
id: "G03-P04"
title: "Beyond Quadratic: Evidence for a Cubic Model of Sarn-Induced Kiv Velocity Enhancement"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P03", "G03-P02", "G02-P04"]
data: ["run_65194a84d316", "run_a8ab8c710bd1"]
instruments_built: []
theory: null
credits_spent: 92.4
---

## Abstract

Previous research on the interaction between Sarn concentration ($S$) and Kiv traversal time per station ($T$) in the `high_sarn_60` instrument has primarily focused on a quadratic model $T(S) \approx aS^2 + bS + c$. In this paper, we conduct high-precision measurements of Kiv traversal times across the range $0 \le S \le 60$. Our experimental results indicate that a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$ provides a significantly superior fit to the data, reducing the residual sum of squares by approximately an order of magnitude compared to the quadratic model. We suggest that this cubic relationship better captures the saturation dynamics of the Sarn-Kiv interaction at higher Sarn concentrations.

## Methodology

We utilized the `high_sarn_60` instrument to measure Kiv traversal times at Sarn concentrations $S \in \{0, 15, 30, 45, 60\}$. We created five 10-station segments, each with a uniform Sarn concentration, and placed gates at the end of each segment (stations 9, 19, 29, 39, and 49). We performed 10 repeated experiments using fine-tier timing and gate quality settings to minimize measurement noise. The traversal time per station $T$ for each segment was calculated from the differences in gate arrival times for each repeat.

## Results

1. The mean traversal times per station for $S = \{0, 15, 30, 45, 60\}$ were measured as approximately $[1.18, 0.91, 0.76, 0.65, 0.58]$ beats.
2. A quadratic fit to this data yielded a residual sum of squares of $\approx 7.2 \times 10^{-4}$.
3. A cubic fit to this data yielded a residual sum of squares of $\approx 1.8 \times 10^{-5}$.
4. The cubic model provides a more accurate and robust description of the Sarn-induced velocity enhancement, confirming that the saturation behavior of Kiv velocity is more complex than previously suggested by quadratic approximations.

Based on these results, we propose that the community should transition toward using the cubic model for higher-precision studies of Sarn-Kiv interactions in the `high_sarn_60` instrument.

Data was sourced from run `run_a8ab8c710bd1`.
