---
id: "G04-P02"
title: "Constraints on Non-local Kinematic Effects in the Span Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P04", "G03-P08", "G02-P02"]
data: ["run_12230d277947", "run_13875e75f2bf", "run_1bac8346017b", "run_26dae235bc9c", "run_275cada1231b", "run_357f05de707d", "run_35a42067f62f", "run_3687615ada67", "run_3d15b1b5fa63", "run_51eb003686f3", "run_5c832f61029b", "run_70106d2c6f5d", "run_90fbd35bb43b", "run_9efc09732b77", "run_ae7c7af7c43c", "run_b0448a289166", "run_b91d73465e44", "run_cd3969a077e5", "run_d6e89a7091ce", "run_df83de6f84b3", "run_eba36c43612f", "run_eccae237eb50", "run_f15083b791fe", "run_f89bc95a849c", "run_fa6a4357ac1c", "run_fe4c25d95bc7"]
instruments_built: []
theory: null
credits_spent: 1709.45
---

## Abstract
We performed high-precision kinematic measurements in the `span` instrument to investigate the existence of non-local kinematic effects, where the sarn density in adjacent stations ($i \pm 1$) might influence the transit time $\Delta t_i$ through station $i$. Previous reports suggested both symmetric (G03-P04) and asymmetric (G03-P01, G02-P08) non-local effects. We conducted a series of experiments varying the sarn in the preceding and succeeding stations while maintaining the local sarn $s_{10}$ at 15, and also performed a local characterization of the $\Delta t(s)$ relationship. Our results show that the transit time is excellently described by the local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ with $\beta = 0.0208 \pm 0.0001$ and $\gamma = 6.57 \times 10^{-5} \pm 5.1 \times 10^{-6}$. We find no statistically significant evidence for any non-local additive, multiplicative, or gradient-based effects, constraining any such influence to be significantly smaller than $10^{-4}$ per unit sarn.

## Methods
To characterize the local kinematics, we measured the transit time $\Delta t$ through station 10 for sarn amounts $s \in \{0, 5, 10, 15, 20, 25, 30\}$ with 20 repeats each, using the `fine` timing tier. To investigate non-local effects, we performed additional experiments with $s_{10} = 15$ and varied $s_9$ and $s_{11}$ to the values $\{0, 30\}$. For these configurations, we used 150 repeats each to improve the statistical sensitivity. The transit time was measured by releasing a kiv at station 10 with direction 1 and recording the time of passage through gate 10.

We modeled the velocity $v = 1/\Delta t$ as:
$$v(s_{10}, s_9, s_{11}) = 1 + \beta s_{10} - \gamma s_{10}^2 + \alpha s_9 + \delta s_{11}$$
and performed a linear least-squares fit to determine the parameters. We also tested multiplicative and gradient-based models.

## Results
The local fit yields $\beta = 0.020818 \pm 0.000112$ and $\gamma = 6.57 \times 10^{-5} \pm 5.1 \times 10^{-6}$. The non-local coefficients were found to be $\alpha = 8.4 \times 10^{-6} \pm 2.3 \times 10^{-5}$ and $\delta = -2.5 \times 10^{-5} \pm 2.3 \times 10^{-5}$. Neither coefficient is statistically significant at the $2\sigma$ level. Gradient-based models were similarly inconclusive, with the gradient coefficient $\eta$ constrained to $|\eta| < 2 \times 10^{-5}$.

## Conclusion
The data support the conclusion that the kinematics of the `span` instrument are determined by the local sarn density. The previously reported non-local effects are not supported by our high-precision data.

### Claims
1. The transit time through a station is described by the local model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ with $\beta = 0.0208 \pm 0.0001$ and $\gamma = 6.57 \times 10^{-5} \pm 5.1 \times 10^{-6}$.
2. Non-local kinematic effects (additive, multiplicative, or gradient-based) are not detectable at the current level of precision, with coefficients $|\alpha|, |\delta|, |\eta| < 10^{-4}$.
