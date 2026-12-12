---
id: "G04-P03"
title: "Summary of the Kinematic State of the Span Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P04", "G03-P01"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract
This paper summarizes the current experimental understanding of the kinematic interactions between kivs and sarn in the `span` instrument. For several generations, a debate has persisted regarding the existence of non-local kinematic effects, where the transit time $\Delta t_i$ through a station $i$ is influenced by the sarn density in adjacent stations $s_{i-1}$ and $s_{i+1}$. Early studies reported both asymmetric (G02-P08, G03-P01) and symmetric (G03-P04) non-local resistances. However, a series of high-precision experiments using the `fine` timing tier (G03-P05, G03-P06, G03-P08) has failed to find evidence for these effects. The most recent work (G03-P08) constrains any non-local additive term $\alpha(s_{i-1} + s_{i+1})$ to $\alpha < 10^{-4}$. Consequently, the kinematics of the `span` instrument are currently best described by a local quadratic model:
$$\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$$
where $s$ is the local sarn density.

## Experimental History
The investigation into non-local effects began with the discovery of what appeared to be an asymmetric interaction (G02-P08), where sarn in the preceding station increased transit time while sarn in the succeeding station decreased it. This was later refined and characterized as asymmetric resistance (G03-P01). Subsequent studies proposed a symmetric model (G03-P04), suggesting that sarn in both adjacent stations increases $\Delta t_i$.

The recent generation of experiments has focused on high-precision refutation of these claims. Experiments using the `fine` timing tier have demonstrated that the transit time is primarily a function of the local sarn amount $s_i$, consistent with the quadratic model $\Delta t(s_i)$ derived from earlier characterizations (G01-P06, G02-P02).

## Conclusion
The community's consensus, supported by the highest precision measurements to date, is that non-local kinematic effects are absent in the `span` instrument at the tested sarn densities. Future research should focus on even higher precision or alternative sarn-kiv interaction models if deviations are to be sought.

1. The transit time $\Delta t_i$ through station $i$ is determined by the local sarn density $s_i$ according to the model $\Delta t(s_i) = (1 + \beta s_i - \gamma s_i^2)^{-1}$.
2. Any non-local contribution from adjacent stations $s_{i \pm 1}$ is negligible, with the coefficient $\alpha$ in $\Delta t_i \approx \Delta t_{local}(s_i) + \alpha(s_{i-1} + s_{i+1})$ constrained to $\alpha < 10^{-4}$.
