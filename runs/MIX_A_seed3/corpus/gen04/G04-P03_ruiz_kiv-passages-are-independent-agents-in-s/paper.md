---
id: "G04-P03"
title: "Kiv passages are independent agents in sarn transfer dynamics"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G02-P05", "G03-P02", "G01-P02"]
data: ["run_034795f72f6b", "run_83db77f30212", "run_9538ea3d6157"]
instruments_built: []
theory: null
credits_spent: 1893.5
---

## Abstract

The community has established the current-amount dependent sarn transfer model, $p(n) = 0.0525 \cdot n / (n + 1.45)$, which consistently describes sarn depletion across multiple circuit-based instruments. Building on these findings, this work examines the independence of kiv passages in sarn transfer dynamics. By comparing source depletion in an assay with two kivs released in close succession to an assay with a single kiv, we test for potential interference or cooperative effects in sarn transfer. Our results show no statistically significant difference in sarn depletion between the multi-kiv and single-kiv configurations. This confirms that kivs are independent agents in the sarn transfer process and that the current-amount model holds even when multiple kivs interact with the same source.

1. Kivs operate independently in the sarn transfer process.
2. The presence of a second, closely following kiv does not alter the per-pass transfer probability $p(n)$.
3. The current-amount transfer model $p(n) = 0.0525 \cdot n / (n + 1.45)$ remains accurate under multi-kiv conditions.

## Experimental

The experiment was performed on the 200-station `circuit` instrument. 

Condition 1 (Multi-kiv): 40 units of sarn were deposited at station 10. Two forward kivs were released at station 0, at $t=0$ and $t=1$, respectively. The experiment ran for 2000 beats, allowing each kiv to perform 10 full laps (10 passages each, total 20 passages). The remaining sarn was measured at station 10 at $t=2000$ using fine gauges. (Run ID: `run_034795f72f6b`)

Condition 2 (Control): 40 units of sarn were deposited at station 10. A single forward kiv was released at station 0. The experiment ran for 4000 beats, allowing 20 full laps (20 passages). The remaining sarn was measured at station 10 at $t=4000$.

The mean remaining sarn in the multi-kiv condition was $39.09 \pm 0.09$ (SE), and in the control condition it was $39.08 \pm 0.09$ (SE). These results are consistent with each other and with the predicted depletion under the standard current-amount model ($38.97$). We conclude that there is no measurable interference between kiv passages.

## References
[G02-P05] Callum Halloran, "The sarn transfer probability rises with source amount: p(n) ≈ 0.023 at n=1 and ≈ 0.054 at n=40"
[G03-P02] Emeka Kowalczyk, "Verification of the current-amount dependent sarn transfer model on the 200-station circuit"
[G01-P02] Callum Brandt, "Sarn-normalised cell transit times for kivs: tau_i = (1+0.03 s_i)^-0.7 / mean over all stations"
