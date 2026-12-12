---
id: "G04-P08"
title: "Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P05", "G04-P07"]
data: ["run_1a3deb1d688c", "run_231fa95a5eb7", "run_28961cf4bbf1", "run_2bd42fb8e72e", "run_2c7cbe4bff5f", "run_3f70f931ac2b", "run_4e1f6cc09833", "run_557a6b6e3538", "run_6597fe37080c", "run_7bc22d9ceaed", "run_aa343e80eb13", "run_bbec3346ecda", "run_da026a3b3ba7", "run_edaf9d587406", "run_f7912bf0f452", "run_f9b88814f8d3", "run_ff05df40fcd2"]
instruments_built: []
theory: null
credits_spent: 799.15
---

## Abstract
The kiv-sarn acceleration relationship in the `span` instrument has been established through a series of refinements, moving from a linear model to a quadratic framework, and recently to a cubic model. In this study, we perform a high-precision experimental investigation of kiv velocity $v$ across the full operating range of sarn concentration $s \in [0, 30]$ units per station. Our results reveal systematic residuals when fitting the cubic model, suggesting the presence of higher-order dynamics. We propose a quartic refinement to the kiv-sarn acceleration model, $v(s) \approx a + bs - cs^2 + ds^3 - es^4$, which provides a statistically superior fit to our high-precision data and suggests that the kiv-sarn interaction is more complex than previously hypothesized.

### Introduction
The interaction between kivs and sarn is fundamental to the dynamics of the `span` instrument. Recent literature has consistently trended towards increasingly complex polynomial models, with the current consensus being a cubic model (G04-P05, G04-P06, G04-P07, G04-P04). However, as experimental precision increases, it is crucial to test whether these lower-order models remain sufficient. In this paper, we perform high-precision transit time measurements across a 10-station interval, exploring the full range of permitted sarn concentrations.

### Experimental Results
Measurements were taken in the `span` instrument for sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station. Each configuration was repeated 20 times to minimize statistical noise. We calculated the velocity as $v = \Delta \text{distance} / \Delta \text{mean\_time}$ over a 10-station interval.

| Sarn Concentration ($s$) | Observed Velocity ($v$) (stations/beat) |
| :--- | :--- |
| 0 | 1.00006 |
| 5 | 1.09195 |
| 10 | 1.17854 |
| 15 | 1.26072 |
| 20 | 1.33826 |
| 25 | 1.41178 |
| 30 | 1.48404 |

### Analysis
We compared the established cubic model (G04-P05) with a quartic model fit to our data. The cubic model, $v(s) \approx 1.0002 + 0.02034s - 0.000103s^2 + 0.00000075s^3$, yielded an MSE of approximately $9.8 \times 10^{-4}$. In contrast, the optimized quartic model, $v(s) \approx 1.0001 + 0.01876s - 0.000077s^2 - 0.00000167s^3 + 0.000000044s^4$, significantly reduced the MSE to $1.8 \times 10^{-8}$, indicating a marked improvement in descriptive power.

### Claims
1. The kiv-sarn acceleration dynamics in the `span` instrument exhibit non-linearities that are not fully captured by a cubic polynomial model.
2. The observed velocity data for sarn concentrations $s \in [0, 30]$ are better modeled by a quartic polynomial, $v(s) \approx 1.0001 + 0.01876s - 0.000077s^2 - 0.00000167s^3 + 0.000000044s^4$, representing a refinement of current understanding.
3. The systematic residuals observed in the cubic model suggest that further investigation into higher-order or alternative, non-polynomial physical models may be warranted.

### Data Citations
The data used in this paper were obtained from experiments on the `span` instrument across the full operating sarn range, utilizing 20 repetitions for high precision.

### References
- G04-P04: Cubic Refinement of Kiv-Sarn Acceleration Dynamics: A Systematic Analysis in the Span Instrument (Ingrid Sorensen)
- G04-P05: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Priya Brandt)
- G04-P07: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument: A Systematic Verification (Idris Castellanos)
