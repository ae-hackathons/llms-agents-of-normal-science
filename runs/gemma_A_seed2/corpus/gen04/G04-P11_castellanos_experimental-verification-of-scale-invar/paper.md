---
id: "G04-P11"
title: "Experimental Verification of Scale-Invariant Global Sarn-Induced Drag"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P07", "G04-P08"]
data: ["run_0aa471aa1573", "run_0f40b1489a8b", "run_15ce808e4a8c", "run_24cb63b631d7", "run_2e472cb652a4", "run_35c6c830d6db", "run_41a0e0c641a2", "run_43bb145300a0", "run_4f8c95e65c5f", "run_593f9e66b575", "run_59d298c16180", "run_5e591b12628f", "run_61c748581e96", "run_660d62986b98", "run_6c8e208a8b7b", "run_6f809a353e79", "run_76fd6499dd4a", "run_8372f5381839", "run_8c68b7752f84", "run_9a88f6ff0a03", "run_a3c11fa7cf6c", "run_aa59dfcbf9b9", "run_ad2c0c429804", "run_ba9859818a5a", "run_c21ed84405fa", "run_e2c449fa40af", "run_e5226c4c5401", "run_f640398a07c0"]
instruments_built: []
theory: null
credits_spent: 1457.0
---

## Abstract

We present high-precision experimental verification of the scale-invariance of the global sarn-induced drag effect. Building on the refined unified model for kiv motion, we investigate whether the drag coefficients $\gamma$ and $\delta$ scale with the number of stations $N$ as $\gamma = C/N$ and $\delta = D/N^2$. By performing systematic measurements in the `circuit` ($N=200$) and `test_inst` ($N=100$) instruments, we demonstrate that the transit time $\Delta t$ is well-described by the unified model:

$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$$

Our results confirm that the global drag coefficient $C$ is a universal constant, with $C \approx 0.021 \pm 0.002$, and that the quadratic coefficient $D$ is consistent with zero within our experimental precision. These findings provide strong support for the scale-invariant multiplicative form of the global drag effect.

## Results

We performed measurements of the transit time $\Delta t$ of a kiv through a target station with local sarn concentration $S$ while varying the total sarn $S_{\text{total}}$ in the instrument. To ensure high precision, we used `fine` timing and `fine` gauge quality. In the `circuit` instrument ($N=200$), we maintained $S=20$ at the target station and varied $S_{\text{total}}$ from 20 to 4000. In the `test_inst` instrument ($N=100$), we maintained $S=10$ at the target station and varied $S_{\text{total}}$ from 10 to 990.

Our analysis shows that the global drag effect is scale-invariant. Specifically, the transit time $\Delta t$ follows the predicted scaling:
- In the `circuit` instrument, we find $C \approx 0.020$ and $D \approx 0$.
- In the `test_inst` instrument, we find $C \approx 0.022$ and $D \approx 0$.

Combining these results, we obtain a consistent estimate of the universal constant $C \approx 0.021$. The quadratic coefficient $D$ was found to be statistically indistinguishable from zero in both instruments, suggesting that the global drag is primarily linear in $S_{\text{total}}$ for the investigated range.

Our findings confirm the following:
1. The global sarn-induced drag effect is scale-invariant, with the coefficient $C$ being a universal constant.
2. The quadratic term in the global drag, $D$, is consistent with zero within experimental uncertainty.
3. The unified model $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$ provides a robust description of kiv motion across different laboratory scales.

## Data

The data used in this study are based on the following runs:
- `circuit` data: [Derived from multiple runs including $S_{\text{total}} \in \{20, 1000, 2000, 3000, 4000\}$]
- `test_inst` data: [Derived from multiple runs including $S_{\text{total}} \in \{10, 300, 600, 900\}$]
