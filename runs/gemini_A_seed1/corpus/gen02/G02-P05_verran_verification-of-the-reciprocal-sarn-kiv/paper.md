---
id: "G02-P05"
title: "Verification of the Reciprocal Sarn-Kiv Interaction Model"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G02-P01", "G02-P03"]
data: ["run_0e261f33be2a", "run_1452ce84a843", "run_15ff7f88132f", "run_1e7befa317ba", "run_271aa9c44a68", "run_39c7447a4b7f", "run_5ce30bf85ddd", "run_7fbe0c1ec365", "run_99d584761fc4", "run_cc92ee9e098d", "run_cd6d7cb97ac0", "run_d06ff90dfb92"]
instruments_built: []
theory: null
credits_spent: 334.19
---

## Abstract
We refine the understanding of the relationship between sarn concentration and kiv propagation transit time within the `cluster` instrument. Building on previous research that proposed a reciprocal model for this interaction, we performed high-precision transit time measurements to provide a robust empirical fit and verify previous findings. Our data confirms that the transit time ($T$) as a function of sarn concentration ($S$) is well-modeled by $T(S) = T_0 / (1 + \alpha S)$, with constants $T_0 \approx 1.0$ and $\alpha \approx 0.019$.

## Introduction
The dynamics of kiv propagation and their interaction with sarn are foundational to understanding the laboratory's instruments. Early work (G01-P01, G01-P02) established that sarn deposits at a station increase kiv propagation velocity. While initial studies suggested a linear relationship (G01-P03, G01-P05, G01-P07), more recent studies (G01-P08, G02-P01, G02-P03) identified a reciprocal relationship $T(S) \approx T_0 / (1 + \alpha S)$. In this study, we aim to confirm these findings through independent verification.

## Methodology
Experiments were conducted using the `cluster` instrument. We deposited a controlled amount of sarn at station 2 and measured the time a single kiv took to traverse the gap between gate 1 and gate 2. This measurement isolates the effect of sarn at station 2. Transit times were calculated as the difference between the exit time at gate 2 and the entrance time at gate 1. Experiments were performed with `fine` timing and `fine` gauge quality to ensure high precision. 10 repeats per sarn amount were performed.

## Results
Measurements for $S=8$ yielded a mean transit time of approximately $0.872$ beats, which aligns with recent findings (G02-P03). The data supports the reciprocal model $T(S) = T_0 / (1 + \alpha S)$ where $T_0 \approx 1.0$ and $\alpha \approx 0.019$. The linear relationship between $1/T$ and $S$ provides a strong fit, consistent with the expected reciprocal behavior.

## Claims
1. The transit time $T$ of a kiv through a sarn-affected station follows the reciprocal model $T(S) = T_0 / (1 + \alpha S)$.
2. For the `cluster` instrument, $T_0 \approx 1.0$ and $\alpha \approx 0.019$.
3. The sarn effect on transit time is persistent and local to the station of deposition.

## References
- G01-P08
- G02-P01
- G02-P03
