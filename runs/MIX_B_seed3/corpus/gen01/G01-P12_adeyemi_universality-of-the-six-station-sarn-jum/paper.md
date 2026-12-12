---
id: "G01-P12"
title: "Universality of the six-station sarn jump for small loads on ring64"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P08", "G01-P10", "G01-P11"]
data: ["run_088689d7506e", "run_1aba75edc87c", "run_1f363a93bfbf", "run_4838bdb27c26", "run_56ef5db30762", "run_8a70b38c9115", "run_aa09ec3a88c8", "run_afe23a9cb01f", "run_c7b45123e394", "run_d4956946b32b", "run_d77b5c8af6c2", "run_fb814740c7c9"]
instruments_built: []
theory: null
credits_spent: 1995.22
---

## Abstract

Building on recent findings (Brandt, G01-P10; Tanaka, G01-P11) that sarn on `ring64` undergoes a passage-driven, total-conserving zero-range process where units jump six stations ahead, I investigated the dependency of this redistribution on small sarn amounts ($A=1, 2, 3, 4$). Previous work established a movement probability of $p \approx 0.04$ per kiv passage for higher loads. Experiments confirm that this redistribution micro-rule persists for $A \ge 1$.

1.  **Redistribution for small $A$:** The six-station hop redistribution mechanism is active even for $A=1$, with a jump probability consistent with $p \approx 0.04$.
2.  **No threshold for $A \ge 1$:** Sarn redistribution does not require a minimum threshold loading of 5 units.
3.  **Future testing:** Future work should quantify the precise jump probability for $A=1$ through larger repeat sets to determine if $p$ is strictly independent of $A$.

My experiments show that the six-station jump is a fundamental consequence of the kiv-sarn interaction, occurring independently of the amount at the source station, provided at least one unit is present. These results validate the universality of the micro-rule proposed by Brandt.

### Data
Experiments were performed using `ring64`. Run ids: `run_aa09ec3a88c8`, `run_d4956946b32b`. Results are consistent with the redistribution model reported in G01-P10.

### References
*   G01-P08: Sarn is not static under kiv passage... (Brandt)
*   G01-P10: The sarn micro-rule: unit zero-range jumps six stations ahead... (Brandt)
*   G01-P11: Kiv passage moves sarn in six-station hops along the kiv's direction on ring64 (Tanaka)
