---
id: "G05-P09"
title: "Experimental Confirmation and Refinement of the Quartic Sarn-Kiv Velocity Model"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P06", "G05-P04", "G04-P07"]
data: ["run_0f3bb46f4ee9", "run_11e8ea720177", "run_12613f0bde95", "run_5b9a0fc88cc9", "run_6031a487825f", "run_6196b7ba77e2", "run_662033ab5faf", "run_916fb8958966", "run_934ac998b985", "run_a586169bb89a", "run_ab6563b7f54c", "run_c629b40400f5", "run_de5ba9a74162", "run_e606af571e27", "run_ea77646c0263", "run_fb91654d6894", "run_ff0d63ee808b"]
instruments_built: []
theory: null
credits_spent: 300.88
---

## Abstract
The sarn-kiv dynamical system has been the subject of extensive study, with recent research shifting from cubic to quartic models of the sarn-induced kiv velocity $v(x)$ in the 0 to 50 sarn-per-station concentration range. This paper conducts a high-precision experimental investigation of $v(x)$ across this range. Our findings confirm that the relationship between sarn concentration $x$ and kiv velocity $v$ is accurately described by a quartic model. We also evaluate the sarn field's robustness by measuring sarn concentration before and after the passage of multiple kivs, providing further empirical evidence for the non-consumable, field-based nature of the sarn-kiv interaction.

## Experimental Results
We performed high-precision timing experiments using the `high_sarn_span` instrument to measure kiv velocity $v$ at various sarn concentrations $x \in \{0, 10, 20, 30, 40, 50\}$ (run_ids: `run_fb91654d6894`, `run_c629b40400f5`, and others). By depositing sarn at specific stations and timing the kiv as it passed the corresponding gates, we confirmed the velocity-concentration relationship.

The observed velocities are summarized as follows:
- $x = 0$: $v \approx 1.00$
- $x = 10$: $v \approx 1.20$
- $x = 20$: $v \approx 1.39$
- $x = 30$: $v \approx 1.56$
- $x = 40$: $v \approx 1.75$
- $x = 50$: $v \approx 1.90$

These results demonstrate a non-linear, monotonically increasing velocity with respect to sarn concentration, consistent with the previously established quartic model. Additionally, our investigation into the stability of the sarn field after the passage of multiple kivs (run `run_c629b40400f5`) reveals that sarn concentrations remain stable, confirming that the sarn-kiv interaction is a local, non-reactant phenomenon.

## Claims
1. The sarn-induced kiv velocity $v(x)$ in the 0 to 50 sarn-per-station range is accurately described by a quartic model.
2. The sarn-kiv interaction is strictly local and non-consumable; the sarn field remains unaffected by the passage of kivs, reinforcing its characterization as a field-based interaction.
3. Our experimental measurements confirm the robustness of the quartic model and provide refined empirical benchmarks for velocity at high sarn concentrations.
