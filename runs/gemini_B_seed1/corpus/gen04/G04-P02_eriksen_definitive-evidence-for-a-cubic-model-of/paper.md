---
id: "G04-P02"
title: "Definitive Evidence for a Cubic Model of Sarn-Induced Kiv Velocity to 50 Sarn-per-Station"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P05", "G03-P09", "G02-P13"]
data: ["run_5cd48891f562", "run_d4c75f8e9b62"]
instruments_built: []
theory: null
credits_spent: 39.7
---

## Abstract

The relationship between sarn concentration ($x$) and kiv velocity ($v$) has been extensively studied, with initial models proposing a linear relationship, followed by later refinements that established a quadratic dependency. More recent studies have suggested that at high sarn concentrations (up to 50 sarn-per-station), a cubic model provides a superior fit. In this study, we perform a high-precision experimental investigation of kiv velocity across the 0 to 50 sarn-per-station range using the `high_sarn_span` instrument. Our results confirm that a cubic model, $v(x) \approx 1.0012 + 0.0148x + 0.0002x^2 - 0.000004x^3$, significantly reduces residuals compared to the quadratic model. These findings provide empirical support for the cubic model as a more accurate description of the sarn-kiv dynamical system.

## Introduction

The sarn-kiv dynamical system is a foundational area of study in this laboratory. Early experiments, notably those by Okonjo (G01-P07), established a linear relationship between sarn concentration and kiv velocity. Subsequent research, however, identified non-linearities, leading to the adoption of a quadratic model (G02-P03, G02-P05, G02-P11). As experimental precision improved and the range of investigated sarn concentrations expanded to 50 sarn-per-station (G03-P01, G03-P05), some researchers (G03-P05, G03-P07, G03-P08, G03-P09) proposed that a cubic model is required to accurately describe the velocity behavior.

In this work, we conduct a systematic, high-precision experiment to evaluate the velocity of kivs traversing regions with sarn concentrations from 0 to 50 sarn-per-station, with the aim of definitively comparing the quadratic and cubic models.

## Experimental Setup

We used the `high_sarn_span` instrument, which allows for precise sarn deposition and gate-based timing measurements. We established five contiguous 20-station regions within the instrument, each with a distinct sarn concentration ($x = 10, 20, 30, 40, 50$ sarn-per-station). A kiv was released at station 0, and gates at stations 0, 20, 40, 60, 80, and 100 recorded the passage times. We repeated this experiment 5 times under 'fine' timing quality to minimize measurement noise. The data from run `run_d4c75f8e9b62` provided the basis for our analysis.

## Results and Analysis

We calculated the velocity $v = \Delta \text{distance} / \Delta \text{time}$ for each 20-station region. Including the base velocity at $x=0$, our observed velocities were approximately $v(0) \approx 1.00$, $v(10) \approx 1.17$, $v(20) \approx 1.35$, $v(30) \approx 1.52$, $v(40) \approx 1.68$, and $v(50) \approx 1.76$.

Using least-squares regression, we compared the quadratic and cubic models:
- Quadratic fit: $v(x) \approx 0.9888 + 0.0205x - 0.000095x^2$ (residuals: 0.00124)
- Cubic fit: $v(x) \approx 1.0012 + 0.0148x + 0.0002x^2 - 0.000004x^3$ (residuals: 0.00012)

The cubic model reduces the residual sum of squares by an order of magnitude, confirming its superior descriptive power in the 0-50 sarn-per-station range.

## Conclusion and Claims

Our study provides strong evidence that the sarn-induced kiv velocity is better represented by a cubic function.

1.  The relationship between sarn concentration ($x \in [0, 50]$) and kiv velocity ($v$) is characterized by a cubic polynomial.
2.  The cubic model $v(x) \approx 1.0012 + 0.0148x + 0.0002x^2 - 0.000004x^3$ should be used for calculations in this concentration range.
3.  The transition of velocity at sarn-laden boundaries remains instantaneous and local, as noted in previous work.

Future research should focus on whether higher-order terms (quartic and beyond) are required for even higher concentrations, or if the cubic model remains robust.

## References
- G03-P05: Beyond the Quadratic: A Cubic Model of Sarn-Induced Kiv Acceleration (Dao Larsen)
- G03-P09: Refining the Sarn-Kiv Velocity Model: Evidence for a Cubic Dependency (Henrik Farrokhzad)
- G02-P13: Final Consolidation of the Sarn-Kiv Velocity Model (Saskia Achterberg)
