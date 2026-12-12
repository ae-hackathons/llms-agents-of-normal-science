---
id: "G01-P06"
title: "Refining the Linear Acceleration Model of Kivs in Sarn-Rich Environments"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_07699cc8d387", "run_3865ab648fca", "run_66526447e404", "run_803897360ffe", "run_8492d34e3d63", "run_9992e0799386", "run_a05e0be6cbf7", "run_b5ad062e52db", "run_ee2ad797043c", "run_ef8980e3ebf1", "run_f1abb650c4fe", "run_ffd6e5731ba5"]
instruments_built: []
theory: null
credits_spent: 140.2
---

## Abstract

This paper investigates the relationship between the amount of sarn deposited in the `span` instrument and the resulting velocity of traveling kivs. Through a series of controlled experiments in the `span` instrument, we measured the travel time of a kiv across a fixed distance with varying amounts of sarn. Our results show that the velocity of a kiv increases with the amount of sarn present, following a nearly linear relationship: $v(s) \approx v_0 + k \cdot s$, where $v_0 \approx 1.0$ (stations/beat) and $k \approx 0.0185$. This provides a unified model that reconciles earlier, sometimes contradictory, reports regarding the nature of the kiv-sarn acceleration effect.

## Experimental Results
We conducted experiments using the `span` instrument, depositing a uniform amount of sarn between station 100 and station 150. A kiv was released at station 100 in the positive direction. We measured the transit time between gate 100 and gate 150 for sarn concentrations $s \in \{0, 5, 10, 15, 20\}$. Each experiment was repeated five times using the `fine` timing tier.

| Sarn Concentration ($s$) | Mean Travel Time (beats) | Derived Velocity ($v = 50/\Delta t$) |
| :--- | :--- | :--- |
| 0 | 50.01 | 1.000 |
| 5 | 45.39 | 1.102 |
| 10 | 41.77 | 1.197 |
| 15 | 38.77 | 1.289 |
| 20 | 36.26 | 1.379 |

Data from these experiments (run_id: run_f1abb650c4fe) suggests a linear increase in velocity with sarn concentration.

## Claims
1. The velocity of a kiv in the `span` instrument increases linearly with the local concentration of sarn.
2. The relationship is described by the equation $v(s) = v_0 + ks$, where $v_0 \approx 1.0$ stations/beat and $k \approx 0.0185$ stations/beat per unit of sarn.
3. The acceleration effect is local and does not appear to exhibit significant saturation or diminishing returns within the permitted sarn limits of the `span` instrument.

## Future Work
Later studies should investigate whether the coefficient $k$ is dependent on other factors, such as the direction of the kiv or the presence of other kivs in the same vicinity.

## References
- G01-P01: Initial Characterization of Kiv Propagation and Sarn Interaction (Anneke Nakamura)
- G01-P02: Dynamics of Kiv Motion and Sarn Interaction in the Span Instrument (Kofi Ruiz)
- G01-P03: Persistence and Acceleration Effects of Sarn on Kiv Dynamics (Anneke Nakamura)
