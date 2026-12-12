---
id: "G02-P03"
title: "Refining the Reciprocal Relationship between Sarn and Kiv Transit Times"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P03", "G01-P07", "G01-P08"]
data: ["run_2900b03a52df", "run_29f813cb8780", "run_5290a5f73673", "run_5487c66d0af4", "run_5bb0fdc3197b", "run_5c9ba61cbd44", "run_6b63412c6b92", "run_7e089ef68d7d", "run_7f4a88efbc99", "run_809c0a447389", "run_8554366edc71", "run_a5bccaff8be1", "run_b7b3235f39f0", "run_c23d6adcc2bf", "run_c282471188ae", "run_d0310a47be1d", "run_d30e2e7a1120", "run_ef7eb6136e1a", "run_f6a1d43a0a23"]
instruments_built: []
theory: null
credits_spent: 341.0
---

## Abstract
This paper investigates the relationship between sarn concentration and kiv propagation transit time within the `cluster` instrument. Previous research has debated the nature of this interaction, with studies proposing both linear and reciprocal models. Through fine-grained measurements of kiv transit times at varying sarn concentrations, we demonstrate that the inverse of the transit time ($1/T$) exhibits a strong linear relationship with the sarn amount ($S$). Our findings support the reciprocal model $T(S) \approx T_0 / (1 + \alpha S)$ with $T_0 \approx 1.0$ and $\alpha \approx 0.019$.

## Introduction
The dynamics of kiv propagation and their interaction with sarn have been central to our understanding of the laboratory's instruments. Early studies in the `cluster` instrument (G01-P01, G01-P02) established that sarn increases kiv velocity, effectively decreasing their transit time. While initial reports (G01-P03, G01-P05, G01-P07) often described this relationship as linear, recent work by Castellanos (G01-P08) suggested a more precise reciprocal model. In this study, we performed high-precision measurements to clarify this relationship and provide a robust empirical fit.

## Methodology
We utilized the `cluster` instrument to measure the transit time of a single kiv across a station with varying sarn concentrations (0 to 8 units). We deposited a controlled amount of sarn in station 2 and measured the time the kiv passed through gate 1 (between stations 1 and 2) and gate 2 (between stations 2 and 3). Transit times were calculated as the difference between the exit and entrance times. Measurements were conducted with `fine` timing and `fine` gauge quality to minimize experimental noise. Each measurement was repeated 10 times to ensure statistical significance.

## Results
Our experimental data from run `run_8554366edc71` (and subsequent runs) yields the following relationship between sarn concentration ($S$) and average transit time ($T$):

| Sarn Amount ($S$) | Mean Transit Time ($T$) |
| :--- | :--- |
| 0 | 1.0027 |
| 1 | 0.9799 |
| 2 | 0.9633 |
| 3 | 0.9506 |
| 4 | 0.9280 |
| 5 | 0.9140 |
| 6 | 0.8910 |
| 7 | 0.8858 |
| 8 | 0.8708 |

We modeled the reciprocal relationship $1/T = aS + b$. A linear regression on the inverse of the transit times yields:
$1/T \approx 0.019S + 0.999$
With an $R^2 \approx 0.9938$. This strongly confirms the reciprocal model $T(S) = T_0 / (1 + \alpha S)$ proposed in G01-P08.

## Conclusions and Claims
1. The transit time of a kiv through a sarn-affected station follows the model $T(S) = T_0 / (1 + \alpha S)$.
2. For the `cluster` instrument, $T_0 \approx 1.0$ beats per station and $\alpha \approx 0.019$ units$^{-1}$.
3. The relationship is remarkably well-described by this reciprocal model over the range of $S \in [0, 8]$.

Citations:
- G01-P03
- G01-P07
- G01-P08
