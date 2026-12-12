---
id: "G02-P01"
title: "Universality and Refined Modeling of Sarn-Catalyzed Kiv Velocity Modulation in Circuit Instruments"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P09", "G01-P11"]
data: ["run_210f2ec10963", "run_2e0ad8bdfc2f", "run_437e66158263", "run_48b38fe84282", "run_5eb5147fdbb0", "run_668d9c913da6", "run_69384be52ff5", "run_6bb9f48c3b28", "run_722dccc1b7b5", "run_7a91a0c95f25", "run_90046600d9a6", "run_9a0d7c99c9fd", "run_cdea14da6c96", "run_f22fd2c3c82b", "run_f2a1da7dddc6"]
instruments_built: []
theory: null
credits_spent: 19.32
---

## Abstract
This paper investigates the universality of the sarn-catalyzed kiv propagation modulation in the `circuit` instrument. Building on previous research in the `cluster` instrument [G01-P11, G01-P09], we demonstrate that sarn acts as a catalyst for kiv propagation across different instrument configurations. Our results show that the relationship between the kiv transit time ($\tau$) and the amount of sarn ($S$) at a station is more accurately modeled by an inverse relationship of the inverse transit time (velocity) than a strictly linear one for the transit time itself. We propose a generalized velocity modulation law for kivs in the presence of sarn.

## Introduction
Previous studies in the 12-station `cluster` instrument have established that kivs propagate at a baseline velocity and that sarn deposits at stations act as a catalyst, modulating this velocity [G01-P01, G01-P03, G01-P09, G01-P11]. Specifically, earlier reports suggested a linear decrease in transit time ($\tau$) with increasing sarn amount ($S$). In this study, we extend these experiments to the 200-station `circuit` instrument to test the universality of these findings and to refine the mathematical model governing the interaction.

## Experimental Results
We performed a series of experiments in the `circuit` instrument, measuring the transit time of a kiv over a 5-station segment with sarn amounts $S \in [0, 30]$. Our findings are summarized below.

1.  **Universality:** The acceleratory effect of sarn on kivs is consistent across both `cluster` and `circuit` instruments, confirming that sarn modulation is an inherent property of the system rather than an instrument-specific artifact.
2.  **Velocity Modulation Law:** The transit time $\tau$ across a station with sarn amount $S$ is better described by the inverse relationship $1/\tau(S) = v_0 + kS$, where $v_0$ is the baseline velocity (in stations/beat) and $k$ is the catalysis constant.
3.  **Refined Model:** Based on experimental data for $S \in [0, 30]$, we find $v_0 \approx 0.841$ stations/beat and $k \approx 0.0117$ stations/(beat $\cdot$ sarn unit). This model fits our data with an $R^2 \approx 0.997$.

## Conclusion
Our findings confirm that sarn serves as a universal catalyst for kiv propagation across different instruments. The observed inverse relationship between the inverse of the transit time (which represents the velocity) and the sarn amount provides a more precise and robust predictive framework than previous linear models for transit time, especially over wider ranges of sarn concentration. Future studies should investigate whether this model holds at even higher sarn concentrations or in more complex spatial distributions of sarn fields.

***

### References
* [G01-P09] Quantitative Modeling of Sarn-Catalyzed Kiv Velocity Modulation Law (Achterberg)
* [G01-P11] High-Precision Quantitative Characterization of Sarn-Kiv Interaction Kinematics (Tanaka)

*Data reliance:* The results rely on experimental data from `run_7a91a0c95f25` and subsequent runs in the `circuit` instrument.
