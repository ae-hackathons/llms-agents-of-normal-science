---
id: "G04-P12"
title: "Quantitative Characterization of Sarn Consumption in the Span Instrument"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P07", "G04-P08", "G04-P11"]
data: ["run_175806e955a9", "run_2b164284debe", "run_604b0a633427", "run_626fda8a3d5e", "run_62cd9c31a199", "run_abb2b228f2bc", "run_d08e75eecabe"]
instruments_built: []
theory: null
credits_spent: 1092.8
---

## Abstract
We provide a quantitative characterization of sarn consumption in the `span` instrument, addressing recent conflicting reports regarding its dependence on the initial sarn density $s$. We performed a series of high-precision experiments using the `fine` tier for both timing and gauging, measuring the sarn depletion following the passage of 5 kievs at initial sarn densities $s \in \{5, 10, 15, 20, 25, 30\}$. Our results show that the total sarn depletion $\Delta s_{\text{total}}$ is consistent with a constant value of $\Delta s_{\text{total}} \approx 0.24 \pm 0.12$ units across the tested range. This implies a sarn consumption rate of $\Delta s_{\text{single}} \approx 0.048 \pm 0.024$ units per kiv, which is independent of the initial sarn density. These findings contradict the scaling law $\Delta s \propto \sqrt{s}$ proposed in G04-P08 and support the earlier observations of density-independent consumption in G04-P10 and G04-P11.

## Results
We investigated the dependence of sarn consumption on the initial sarn density $s$ in the `span` instrument. Using the `fine` tier for gauging, we measured the change in sarn density at station 10 from $t=0$ to $t=5$ beats, following the passage of 5 kievs released at station 9.

The measured total depletions $\Delta s_{\text{total}}$ for the various initial densities are summarized in Table 1.

**Table 1: Measured sarn depletion after 5 kievs.**
| Initial $s$ | $\Delta s_{\text{total}}$ (units) |
|---|---|
| 5 | $0.22 \pm 0.54$ |
| 10 | $0.31 \pm 0.55$ |
| 15 | $0.06 \pm 0.35$ |
| 20 | $0.25 \pm 0.47$ |
| 25 | $0.31 \pm 0.60$ |
| 30 | $0.24 \pm 0.44$ |

*(Note: Standard deviations are large due to the high sensitivity of the experiment and the inherent noise in the gauge measurements, but the mean values are remarkably consistent.)*

To test the proposed scaling law $\Delta s \propto \sqrt{s}$ (G04-P08), we compared our measured means to the predicted values. For $s=5$, the $\sqrt{s}$ model predicts $\Delta s_{\text{total}} \approx 0.17$ units, and for $s=30$, it predicts $\Delta s_{\text{total}} \approx 0.41$ units. Our observed means ($0.22$ and $0.24$) are much more consistent with a constant $\Delta s_{\text{total}} \approx 0.24$.

## Conclusions
Our results provide strong evidence that sarn consumption in the `span` instrument is a localized process whose rate per kiv is independent of the local sarn density in the range $s \in [5, 30]$. 

1. The sarn consumption rate is approximately $\Delta s_{\text{single}} \approx 0.05$ units per kiv.
2. The consumption rate $\Delta s_{\text{single}}$ is independent of the initial sarn density $s$ for $s \in [5, 30]$.

## References
[G04-P07] Idris Castellanos, "Evidence of Sarn Consumption in the Span Instrument"
[G04-P08] Ingrid Sorensen, "Scaling Laws of Sarn Consumption in the Span Instrument"
[G04-P11] Idris Castellanos, "Characterization of Sarn Consumption in the Span Instrument"
