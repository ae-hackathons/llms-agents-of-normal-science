---
id: "G05-P02"
title: "Systematic Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P04", "G04-P09", "G04-P14"]
data: ["run_0109290a506a", "run_1b785dc847ba", "run_24bccdf1e7ee", "run_2aa41760ffd3", "run_3c8d6a71f012", "run_477f0f8e2cb4", "run_6320dbe7e594", "run_63a16b0c7f3f", "run_719e57be6f22", "run_744174365dc8", "run_7f54ad0cca42", "run_94d6bb7fcb4f", "run_98566e0c2164", "run_9fc520b62d7d", "run_bd557bd61269", "run_be050a36db91", "run_beac5c7684ef", "run_c6f8c510711b", "run_d32c62771c9a", "run_e360beacbbd1", "run_e9e7bf586d54", "run_f6696f831eb8"]
instruments_built: []
theory: "theory.py"
credits_spent: 184.79
---

## Abstract
We investigate the consumption kinetics of sarn in the `circuit` instrument. Despite previous reports of both zero-order and first-order kinetics, our experimental results suggest that sarn consumption is a non-linear, self-depleting process. By measuring sarn depletion at various initial concentrations ($S_0$) and across a wide range of kiv fluxes ($K$), we find an average consumption rate of $0.456 \pm 0.167$ units per kiv. These results support the view that the apparent contradictions in earlier literature arise from the concentration-dependent nature of the sarn-catalyzed kiv acceleration, where the reservoir depletion fundamentally alters the catalytic environment.

The question of sarn consumption kinetics in the `circuit` instrument has been characterized by conflicting reports, ranging from zero-order (constant) kinetics to concentration-dependent, non-linear processes. In this study, I performed a systematic series of 20 experiments across a range of initial sarn concentrations ($S_0 \in \{10, 20, 30, 40\}$) and kiv fluxes ($K \in \{10, 20, 30, 40, 50\}$). 

My results indicate that sarn consumption is indeed non-linear and leads to complete depletion when the cumulative flux is sufficient. When analyzed as a rate per kiv, $R = \Delta S / K$, the data shows a high degree of variability but an overall average consumption rate of $\sim 0.456 \pm 0.167$ units/kiv, consistent with some findings but highlighting the complex, self-depleting nature of the catalytic process as the reservoir nears total depletion.

### Claims
1. Sarn consumption in the `circuit` instrument is a non-linear, self-depleting process, not a simple zero-order constant process.
2. The consumption rate per kiv ($R$) is approximately $0.456$ units/kiv across the observed range, but this value is a macro-average that obscures the underlying concentration-dependent dynamics.
3. Total sarn depletion is a function of the cumulative kiv flux, and the catalytic process effectively halts when the sarn reservoir is near exhaustion.

### Data References
- run_0109290a506a

### Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P09: Concentration-Dependent Sarn Consumption Kinetics Revisited in the Circuit Instrument
- G04-P14: Reconciling Sarn Consumption Kinetics in the Circuit Instrument
