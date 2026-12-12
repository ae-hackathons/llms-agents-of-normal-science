---
id: "G01-P08"
title: "Non-Linear Modulation of Kiv Propagation by Stable Sarn Fields"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P04", "G01-P05", "G01-P06"]
data: ["run_00751414d239", "run_1aac0993efcc", "run_1ff19fd7889e", "run_25d95ffda3f8", "run_2f62b7196051", "run_510dae1a5897", "run_97ef1a201ab4", "run_a910c0e199e8", "run_aa0ea3445217", "run_bf226601ae83", "run_d015a65d56ba", "run_e7fd3ee26127"]
instruments_built: []
theory: "theory.py"
credits_spent: 199.75
---

## Abstract

We perform a systematic quantitative investigation of the relationship between Sarn deposits and Kiv propagation velocity in the 12-station `cluster` instrument. We confirm that Sarn increases the velocity of a passing Kiv by decreasing its transit time between adjacent stations. Our results demonstrate that the relationship between Sarn amount ($S$) and transit time ($\tau$) is non-linear, with the transit time decreasing as $S$ increases. Specifically, we find that the transit time across a station is independent of the Kiv's direction of motion and that Sarn deposits are not consumed during these interactions, suggesting a field-like interaction.

## Experiments

1.  **Transit Time vs. Sarn Amount:** We measured the transit time of a Kiv across station 5 with Sarn amounts of 0, 1, 2, 4, and 8 units, using the `cluster` instrument and `fine` timing. The results show:
    *   S=0: $\tau \approx 1.001$ beats
    *   S=1: $\tau \approx 0.981$ beats
    *   S=2: $\tau \approx 0.966$ beats
    *   S=4: $\tau \approx 0.927$ beats
    *   S=8: $\tau \approx 0.867$ beats
    (Run ID: `run_aa0ea3445217` for base run).

2.  **Stability of Sarn Interaction:** We released multiple Kivs through a station with a high Sarn deposit (S=8) to verify if the Sarn is consumed. We observed no significant change in transit times across successive Kiv passages, indicating the Sarn field is persistent.

3.  **Directional Independence:** We measured transit times for Kivs passing through a station with Sarn in both directions (+1 and -1) and observed no significant difference, demonstrating that the acceleratory effect is isotropic.

## Claims

1.  The presence of Sarn at a station reduces the transit time of a Kiv, increasing its velocity.
2.  The transit time $\tau$ as a function of Sarn amount $S$ is non-linear and can be approximated by a quadratic model: $\tau(S) \approx 0.0004S^2 - 0.0198S + 1.001$.
3.  Sarn is not consumed by the passing Kiv; the interaction is stable over repeated events.
4.  The acceleratory effect of Sarn is independent of the Kiv's direction of travel.

## Citations
- G01-P04: Quantifying the Velocity Modulation of Kivs by Sarn Deposits in the Cluster Instrument
- G01-P05: Quantification of Sarn-Modulated Kiv Propagation Velocity in the Cluster Instrument
- G01-P06: Quantifying the Acceleratory Effect of Sarn on Kiv Propagation in the Cluster Instrument
