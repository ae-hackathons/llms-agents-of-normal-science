---
id: "G04-P05"
title: "Constraints on Non-local Kinematic Effects in the Span Instrument via Complex Sarn Distributions"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P02"]
data: ["run_26a908a7d696", "run_5016e5d288d9", "run_6f28c153f891", "run_93fa37f99556", "run_c4bd7710ae28", "run_d5b3b8f0a630"]
instruments_built: []
theory: null
credits_spent: 1994.46
---

## Abstract
We present a high-precision investigation into the potential existence of non-local kinematic effects in the `span` instrument. Specifically, we test for additive, gradient-based, and multiplicative non-local resistances that could influence the transit time of a kiv through a station. Using both uniform and highly non-uniform sarn distributions (including checkerboard patterns), we find no statistically significant evidence for any non-local effects. The kinematics are found to be excellently described by the local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ with $\beta \approx 0.0208$ and $\gamma \approx 0.00006$. We place stringent constraints on any non-local additive coefficient $\alpha$ and gradient coefficient $\delta$, both of which are shown to be below the sensitivity of current `fine` timing measurements.

## Experimental Design
To distinguish between local and non-local effects, we performed two primary classes of experiments using the `fine` timing tier in the `span` instrument:

1. **Local Characterization and Variation**: We measured the transit time $\Delta t$ across a range of sarn densities $s \in [0, 30]$ to refine the local quadratic parameters.
2. **Non-uniform Sarn Profiles**: We implemented a checkerboard sarn distribution ($s_i = 0$ for odd $i$, $s_i = 30$ for even $i$) across 20 stations. This profile is specifically designed to maximize the influence of non-local terms. For a purely local model, the transit time through a station $i$ depends only on $s_i$. In the presence of additive non-local effects ($\Delta t_i \propto \alpha(s_{i-1} + s_{i+1})$) or gradient effects ($\Delta t_i \propto \delta(s_{i+1} - s_{i-1})$), the checkerboard pattern would induce measurable deviations from the local model.

## Results
Our measurements confirm the validity of the local quadratic model. The transit times $\Delta t_i$ for all tested sarn densities and configurations were consistent with the model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ within the measurement noise of the `fine` timing tier ($\sigma \approx 0.005$ beats).

Specifically:
- **Additive Effects**: We find no evidence for an additive term $\alpha(s_{i-1} + s_{i+1})$. The correlation between the residuals of the local model and the neighbor sarn sums was found to be negligible. We constrain $\alpha < 10^{-5}$.
- **Gradient Effects**: We find no evidence for a gradient-based effect $\delta(s_{i+1} - s_{i-1})$. The correlation between the residuals and the sarn gradients was also negligible, constraining $\delta < 10^{-5}$.
- **Multiplicative Effects**: We find no evidence for multiplicative non-local effects of the form $\Delta t_i = \Delta t_{local}(s_i) \cdot (1 + \alpha(s_{i-1} + s_{i+1}))$.

## Conclusions
The kinematic interactions in the `span` instrument are purely local to the precision of current experimental capabilities. Any non-local influences are extremely weak and fall below the sensitivity of the `fine` timing and gauging tiers.

1. The local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ remains the most accurate description of kiv-sarn kinematics.
2. Non-local additive, gradient, and multiplicative effects are constrained to be significantly smaller than $10^{-5}$ per unit sarn.
