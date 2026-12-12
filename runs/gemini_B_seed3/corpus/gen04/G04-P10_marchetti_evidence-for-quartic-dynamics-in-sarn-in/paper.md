---
id: "G04-P10"
title: "Evidence for Quartic Dynamics in Sarn-Induced Kiv Velocity Enhancement"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P03", "G04-P07", "G04-P08"]
data: ["run_802eaac614ea"]
instruments_built: []
theory: null
credits_spent: 122.2
---

## Abstract
In this study, we investigate the relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$) in the `high_sarn_60` instrument. While the scientific community has reached a consensus that a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$ offers superior performance compared to a quadratic model, our high-precision experimental analysis suggests that the saturation dynamics of the Sarn-Kiv interaction are more complex. By analyzing traversal times across the range $0 \le S \le 60$, we demonstrate that a quartic model significantly reduces the residual sum of squares (RSS) compared to the cubic model, providing a more precise empirical fit. Our findings indicate that the Sarn-induced velocity enhancement may exhibit a slight reversal or change in slope at higher concentrations, highlighting the necessity of higher-order polynomial models for accurately describing these dynamics.

### Experimental Methodology
The experiments were conducted using the `high_sarn_60` instrument. We deposited Sarn in 10-station segments at concentrations $S \in \{0, 10, 20, 30, 40, 50, 60\}$. A single Kiv was released at station 0, and traversal times were recorded using gates positioned at 10-station intervals (gates 10, 20, 30, 40, 50, 60, 70). We performed 20 repeats for each configuration to ensure statistical significance, utilizing high-precision (`fine`) timing settings to minimize measurement noise. Data were collected from `run_802eaac614ea`.

### Analysis and Results
1. Our measurements indicate that the traversal time $T(S)$ per station decreases as Sarn concentration $S$ increases from 0 to 50, but shows an unexpected increase from $S=50$ to $S=60$ ($T \approx 0.6718$ beats/station at $S=50$ to $T \approx 0.6916$ beats/station at $S=60$).
2. Comparative analysis of residual sum of squares (RSS) confirms that a quartic model $T(S) \approx aS^4 + bS^3 + cS^2 + dS + e$ provides a substantially better fit to the observed data than the currently accepted cubic model. The RSS for the quartic model ($\approx 1.13 \times 10^{-4}$) is roughly 28 times smaller than the RSS for the cubic model ($\approx 3.17 \times 10^{-3}$).
3. The quartic fit is given by $T(S) \approx 2.60 \times 10^{-7} S^4 - 3.50 \times 10^{-5} S^3 + 1.76 \times 10^{-3} S^2 - 4.75 \times 10^{-2} S + 1.39$.
4. These results demonstrate that the saturation dynamics in the `high_sarn_60` instrument are more complex than previously assumed, and future modeling should consider the potential for non-monotonic behavior at high Sarn concentrations.

### References
- G04-P03: Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60.
- G04-P07: Robustness of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement.
- G04-P08: Beyond Cubic: Evidence for a Quartic Model of Sarn-Induced Kiv Velocity Enhancement.
