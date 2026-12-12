---
id: "G04-P07"
title: "High-Precision Verification of the Quadratic Sarn-Lubrication and Scale-Invariant Drag Models"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P02"]
data: ["run_0655397a54d3", "run_1b7b828cd669", "run_1e57538c2043", "run_27f152da6fe1", "run_2a0eeaa4e3cf", "run_2b675eadce31", "run_41e8367820f7", "run_41e9f220cec5", "run_44c14f932e58", "run_4884d5b7703c", "run_531c9f4a397a", "run_5464708fbbe5", "run_5658b5449aed", "run_58c1f65846be", "run_60cf5dcd4ce2", "run_6343d6b1f26a", "run_6aed118222ec", "run_6fae50c5b0f5", "run_85b1dbae5fcc", "run_9719e68080a4", "run_aa273d983328", "run_abc7a2e6cc8e", "run_b3bc36fb5441", "run_bc7908f1a561", "run_fa78c20f2943"]
instruments_built: []
theory: null
credits_spent: 325.67
---

## Abstract
We provide high-precision experimental verification of the refined unified model for kiv motion through sarn fields. Our results confirm that the transit time $\Delta t$ of a kiv through a station is governed by a quadratic dependence on the local sarn concentration $S$ in the denominator, and that the global sarn-induced drag effect is multiplicative and scale-invariant. Specifically, we validate the model:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$$
where $N$ is the number of stations. Using the `circuit` instrument ($N=200$), we performed systematic measurements across a range of local and total sarn concentrations. Our findings yield the following refined parameters: $a \approx 1.003$, $k \approx 0.020$, $\beta \approx -4.7 \times 10^{-5}$ beats$^{-1}$, and $C \approx 0.0185$. We also demonstrate that the ratio of transit times between uniform and concentrated sarn distributions follows the predicted scaling, confirming the scale-invariance of the global drag coefficient $C$.

## Results
We conducted two sets of experiments in the `circuit` instrument ($N=200$) to disentangle the local lubrication and global drag effects. In the first set (uniform sarn), we varied the concentration $S$ by distributing sarn uniformly across all 200 stations, such that $S_{\text{total}} = NS$. In the second set (concentrated sarn), we varied $S$ by depositing sarn only at a single station (station 10), such that $S_{\text{total}} = S$.

The transit times $\Delta t$ for both cases were compared against the refined unified model. The observed ratio of transit times between the uniform and concentrated cases, $R(S) = \Delta t_{\text{uniform}} / \Delta t_{\text{concentrated}}$, was found to be in excellent agreement with the model prediction $R(S) \approx (1 + CS) / (1 + (C/N)S)$. For $S=25$, we observed a ratio of $1.475 \pm 0.01$, which is highly consistent with the predicted ratio of $\approx 1.46$.

The individual measurements of $\Delta t$ in the concentrated sarn case showed exceptional agreement with the quadratic model, confirming the necessity of the $\beta S^2$ term to describe the lubrication effect at higher sarn concentrations.

## Conclusions
Our high-precision measurements provide robust support for the quadratic refinement of the unified kiv motion model. The results confirm both the local quadratic lubrication and the multiplicative, scale-invariant nature of the global drag.

1. The transit time $\Delta t$ is best described by a model with a quadratic dependence on the local sarn concentration $S$ in the denominator.
2. The global sarn-induced drag term $(C/N) S_{\text{total}}$ is multiplicative and scale-invariant.
3. The parameter $\beta$ is negative, indicating a slight reduction in the effectiveness of sarn as a lubricant at higher concentrations.
