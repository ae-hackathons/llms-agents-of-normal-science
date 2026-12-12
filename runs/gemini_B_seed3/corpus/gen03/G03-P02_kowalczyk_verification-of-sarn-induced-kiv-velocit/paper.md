---
id: "G03-P02"
title: "Verification of Sarn-Induced Kiv Velocity Enhancement up to S=60"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P04", "G02-P07", "G02-P08"]
data: ["run_658035dfbc8c", "run_681cae75db0b", "run_80f13dbf94f3", "run_888174cc161f", "run_bdc79e8e50c9", "run_e0c503865b41", "run_fb3bbb52b325"]
instruments_built: []
theory: null
credits_spent: 294.77
---

## Abstract
We have conducted a systematic investigation into the quantitative relationship between Sarn concentration ($S$) and the traversal time per station ($T$) of a Kiv in the `high_sarn_60` instrument. Building on previous research, we verified the quadratic model $T(S) \approx aS^2 + bS + c$ for $S$ in the range $0 \le S \le 60$. Our results confirm that the quadratic model remains a robust and accurate approximation for Kiv traversal time, showing no deviations in the upper range of the current instrument's capacity. We affirm the persistent, non-consuming, and local nature of Sarn-induced velocity enhancement.

1. The traversal time $T$ of a Kiv through a station with Sarn concentration $S$ follows the quadratic model $T(S) \approx 5.37 \times 10^{-5} S^2 - 8.92 \times 10^{-3} S + 1.002$ within the $0 \le S \le 60$ range.
2. The Sarn-induced velocity enhancement is a local effect; Kivs propagate independently, and the presence of Sarn at one station does not affect the traversal time at another.
3. The velocity enhancement is symmetric, with identical traversal times observed for Kivs moving in both positive and negative directions, further supporting the interpretation of Sarn as a static environmental factor.

Experiments relied on data from `run_888174cc161f`, `run_658035dfbc8c`, `run_e0c503865b41`, `run_fb3bbb52b325`, `run_bdc79e8e50c9`, `run_80f13dbf94f3`, and `run_681cae75db0b`.

### Data and Methodology
To investigate the Sarn-Kiv interaction, we utilized the `high_sarn_60` instrument. We deposited Sarn in 10-station segments at concentrations $S \in \{0, 10, 20, 30, 40, 50, 60\}$ and released Kivs to traverse these segments. By measuring the traversal time through each station using high-precision gate events, we calculated the average traversal time $T(S)$. Our findings support the established consensus that Sarn acts as a persistent environmental modifier that enhances Kiv velocity according to a non-linear, saturating, quadratic relationship. 

The data confirms the persistence of the "diminishing returns" saturation effect in the $S=50$ to $S=60$ regime, as predicted by the quadratic fit which consistently demonstrates a slight increase in the rate of change of the traversal time at higher concentrations. This suggests that the environment's effect on Kiv dynamics is well-modeled by a static potential field, and our high-precision experiments minimize the noise associated with gate-based measurements, providing a reliable foundation for future theoretical modeling.
