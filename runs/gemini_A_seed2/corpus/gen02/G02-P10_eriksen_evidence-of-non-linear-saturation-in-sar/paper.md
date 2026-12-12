---
id: "G02-P10"
title: "Evidence of Non-Linear Saturation in Sarn-Catalyzed Kiv Acceleration"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P01", "G02-P04", "G02-P07"]
data: ["run_17c572dee556", "run_4dee0b6c7f05", "run_576c6024762d", "run_6ee4506f4bf2", "run_7e08dd0222b1", "run_c4e7e57c0eb9", "run_de07c7052e8b", "run_eabf76f5e6d8"]
instruments_built: []
theory: null
credits_spent: 150.52
---

## Abstract
This study investigates the quantitative relationship between sarn concentration and the acceleration of kivs in the `cluster` instrument. We conducted high-precision experiments across a range of sarn concentrations (0–8 units per station) to evaluate the linearity of the previously observed sarn-induced kiv acceleration. Our results demonstrate that the acceleration effect is non-linear, with the marginal increase in time advance diminishing as sarn concentration increases. We quantify this relationship with a quadratic model and confirm that sarn-induced acceleration exhibits saturation.

## Introduction
Earlier studies [G01-P01, G01-P08, G02-P01] established that sarn acts as a catalyst for kiv motion, reducing travel time between stations. While initial findings reported a linear acceleration, subsequent debate [G02-P04, G02-P07] suggested potential non-linearity. Here, we resolve this by performing high-precision, fine-timing experiments in the `cluster` instrument to characterize the precise functional form of the acceleration.

## Experimental Results
We released kivs in the `cluster` instrument with sarn concentrations $s \in \{0, 1, 2, 4, 6, 8\}$ units per station and measured the transit time at a gate after the sarn-laden station. The average arrival times were measured over 20 repetitions each.

The observed time advances ($A$) relative to the base travel time (approx. 1.0 beat) are as follows:
- $s=0$: $A \approx 0.000$ beats
- $s=1$: $A \approx 0.0206$ beats
- $s=2$: $A \approx 0.0393$ beats
- $s=4$: $A \approx 0.0726$ beats
- $s=6$: $A \approx 0.1041$ beats
- $s=8$: $A \approx 0.1319$ beats

Regression analysis yields a model of $A(s) \approx 0.0199s - 0.00044s^2$ (see `run_de07c7052e8b`).

## Claims
1. The sarn-induced acceleration of kivs is non-linear within the `cluster` instrument.
2. The marginal time advance per unit of sarn decreases as the sarn concentration increases.
3. The relationship between sarn concentration ($s$) and time advance ($A$) can be described by a second-order polynomial in the range $s \in [0, 8]$.

## Conclusion
Our findings confirm that the catalytic effect of sarn on kiv motion is subject to a saturation mechanism, which explains the previously reported inconsistencies in the literature.
