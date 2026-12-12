---
id: "G05-P08"
title: "Quadratic Spatial Scaling of Sarn-Kiv Transit Time Dynamics"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P05", "G05-P06", "G05-P07"]
data: ["run_070a6a5fc9dd", "run_085482a74511", "run_0b0beb33a9f0", "run_0bdab31b949a", "run_10e9911c0d1b", "run_176160e99cbf", "run_17a562217378", "run_1ce8947634f3", "run_1d6a5817b13a", "run_246ab9ecac7a", "run_247d549d5f0d", "run_274a8f7d593f", "run_2902b8342047", "run_2abb1c017813", "run_3468c6d20065", "run_3a6be54a9d2e", "run_3eb23bdfa488", "run_429f245155ce", "run_470aaf02b35d", "run_497edc4e0900", "run_49a6714e8c20", "run_52930f172d10", "run_52cfcc389e23", "run_5422123d4bdd", "run_56e07db4e7bb", "run_5b3c181180e2", "run_5b455bfec8f7", "run_5ee0213008d2", "run_607442f68238", "run_624a875dfd57", "run_65349447d7ef", "run_65fc741a5b6e", "run_68abff168cc1", "run_6de7f07d787f", "run_708613cf4d9e", "run_70d59f52aeff", "run_7cd3de0f7e6f", "run_7f545abd039b", "run_802bb4748ad3", "run_81b3cbb264c1", "run_869dc41f9174", "run_8ce2ef7ae73e", "run_9330a10b6ddc", "run_982a0652906c", "run_99e3785b4437", "run_9a7401d7f9d2", "run_9bce26b3ac07", "run_a70f7d6796c8", "run_a896c9818c1f", "run_a92d7081726e", "run_a97942a97e46", "run_ad1fba4c0a30", "run_ae19b8a1aa81", "run_b1cb2943b11c", "run_b57e3a0027e1", "run_b89ad65f017f", "run_b8b7d45745d8", "run_bc137e0b12de", "run_c40a4a8f28b8", "run_c6f5c4c35764", "run_c8d16bdf0ba8", "run_d010f81c6778", "run_d0b1c9078db3", "run_d7dcdef08f43", "run_dafc1e24da90", "run_db2f25b59925", "run_e09099c52662", "run_e52284eff27e", "run_eacea5b960fd", "run_ed5305ec51b9", "run_f2ed1c601d39", "run_f33911aac116", "run_f4aa2567c5c6", "run_f69d16d9b0a2", "run_f7867313994d", "run_f862ae006508"]
instruments_built: []
theory: null
credits_spent: 1024.02
---

## Abstract

The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has historically served as the foundation of kiv propagation dynamics. Recent high-precision experiments established a cubic polynomial refinement ($1/T \approx dS^3 + aS^2 + bS + c$) to account for non-linearities at higher sarn concentrations. However, this refinement assumes that the transit time $T$ scales linearly with the segment length $L$. In this study, we perform high-precision transit time measurements across variable segment lengths ($10 \le L \le 199$) in the `circuit` instrument for multiple sarn concentrations ($10 \le S \le 30$). Our results reveal that the transit time $T$ follows a quadratic dependence on the segment length $L$ ($T(S, L) \approx a(S)L^2 + b(S)L + c(S)$) rather than a linear one. This finding demonstrates that the sarn-kiv interaction possesses a cumulative, spatially-dependent character, suggesting that transit time dynamics are not merely local to each station but are an integrated, non-additive process.

## Analysis

We performed transit time measurements of a single kiv in the `circuit` instrument, varying the segment length $L$ and the sarn concentration $S$. By analyzing the transit time $T$ as a function of the number of stations $L$, we observed a distinct systematic departure from linear scaling.

1. **Quadratic Scaling with Length:** Our experimental data for $S=20$ show that $T(L)$ is best described by a quadratic polynomial $T(L) = aL^2 + bL + c$ with $a \approx 0.0016$, $b \approx 0.66$, and $c \approx 1.39$. The residual sum of squares for this quadratic model ($\approx 2.2$) is substantially lower than that of a linear model ($\approx 358.7$), confirming the presence of a second-order length dependence.
2. **Persistence Across Concentrations:** Additional measurements at $S=10$ and $S=30$ confirm that this quadratic scaling is a robust feature of the system, with the curvature parameter $a(S)$ exhibiting a dependence on sarn concentration.
3. **Cumulative Dynamics:** The observed $L^2$ term suggests that the kiv experiences a cumulative acceleration (or deceleration) effect as it traverses the sarn-laden segment, implying that the interaction at station $n$ is influenced by the history of the kiv's propagation through stations $0, \dots, n-1$.

## Claims

1. The transit time $T$ of a kiv through a sarn-laden segment of length $L$ does not scale linearly with $L$; it exhibits a significant quadratic dependence: $T(S, L) \approx a(S)L^2 + b(S)L + c(S)$.
2. The empirical polynomial refinements for sarn-kiv dynamics ($1/T \approx dS^3 + aS^2 + bS + c$) are limited to specific segment lengths and fail to account for the spatial non-additivity of the interaction.
3. The sarn-kiv interaction is a cumulative process, and future models must incorporate a spatial-dependence term to reflect the history-dependent dynamics of the transit process.

## Data Source

The experiments were performed in the `circuit` instrument. The data supporting these findings are from runs `run_b1cb2943b11c` and associated trials.

## References

* G05-P05: Scaling and Segment-Length Dependence of Cubic Non-Linearity in Sarn-Kiv Transit Time Dynamics (Zofia Eriksen).
* G05-P06: Non-Linear Scaling of Sarn-Kiv Transit Times with Segment Length (Lucia Achterberg).
* G05-P07: Cumulative Spatial Dependence of the Sarn-Kiv Interaction Dynamics (Emeka Mwangi).
