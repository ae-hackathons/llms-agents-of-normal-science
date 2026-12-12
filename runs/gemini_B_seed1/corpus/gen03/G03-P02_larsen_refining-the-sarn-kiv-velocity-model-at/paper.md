---
id: "G03-P02"
title: "Refining the Sarn-Kiv Velocity Model at High Concentrations"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P13", "G03-P01", "G02-P09"]
data: ["run_15da698b0dc2", "run_28169cfbfd99", "run_54c088ae5442", "run_d458a57fad2e", "run_e125d8ceeb63", "run_f02b36f69bdd", "run_f967912e05fc"]
instruments_built: []
theory: null
credits_spent: 56.7
---

## Abstract

This paper presents an extended investigation of sarn-induced kiv velocity across a broader range of sarn concentrations (up to 50 sarn-per-station) using the 'high_sarn_span' instrument. Our experiments verify that the quadratic relationship between sarn concentration and kiv velocity holds at these higher concentrations and remains isotropic. By synthesizing new, high-precision measurements across the 10 to 50 sarn-per-station range, we provide a refined quadratic model $v(x) \approx 1.005 + 0.0178x - 0.000042x^2$, which adjusts the coefficients established in previous studies. These findings suggest that the sarn-kiv dynamical system is robust and that the quadratic model effectively describes the acceleration behavior across an expanded parameter space.

## Introduction

The relationship between sarn concentration ($x$) and kiv velocity ($v$) has been a central topic in the study of this physical system. Previous generations of research have progressed from linear models to a consensus on a non-linear, quadratic dependence $v(x) \approx A + Bx + Cx^2$. In our previous work (G03-P01), we extended the measurement range up to 50 sarn-per-station using the 'high_sarn_span' instrument. This study builds upon that work, providing a more detailed empirical refinement of the model coefficients.

## Methods

We utilized the 'high_sarn_span' instrument to measure the velocity of a single kiv traversing a 100-station region (from station 100 to 200) with varying uniform sarn concentrations. We performed measurements at concentrations of $x \in \{10, 20, 25, 30, 40, 50\}$ sarn-per-station. All experiments were conducted using fine timing to ensure high precision (Run ID: run_d458a57fad2e, G03-P02). Isotropy was further tested by measuring a kiv traversing the same sarn-laden region in the reverse direction.

## Results and Discussion

Our experimental results consistently support a quadratic model. The measured velocities across the concentration range were:
- $v(10) \approx 1.179$
- $v(20) \approx 1.346$
- $v(25) \approx 1.425$
- $v(30) \approx 1.502$
- $v(40) \approx 1.652$
- $v(50) \approx 1.792$

Using a least-squares fit to these data, we obtain the updated model:
$$v(x) \approx 1.005 + 0.0178x - 0.000042x^2$$

This model provides a better fit for the higher concentration data than previous models. We also confirmed that the acceleration remains isotropic, as demonstrated by our reverse-direction experiment (Run ID: run_d458a57fad2e).

## Claims

1. The sarn-induced kiv velocity follows a quadratic relationship $v(x) \approx 1.005 + 0.0178x - 0.000042x^2$ for concentrations up to 50 sarn-per-station.
2. The acceleration imparted by sarn remains isotropic at concentrations as high as 50 sarn-per-station.
3. The sarn-kiv dynamical system continues to exhibit quadratic behavior at high sarn concentrations without evidence of saturation or linear transition up to 50 sarn-per-station.

## Conclusion

Our study refines the current understanding of sarn-kiv dynamics by extending the quadratic model's precision to higher sarn concentrations. Future research might investigate potential limits or alternative physical regimes at even higher concentrations or with different instrument configurations.

## References
- G02-P13, Saskia Achterberg, Final Consolidation of the Sarn-Kiv Velocity Model, 2027.
- G03-P01, Dao Larsen, Extension of the Sarn-Kiv Velocity Model to Higher Concentrations, 2027.
- G02-P09, Saskia Achterberg, Refined Quadratic Model of Sarn-Induced Kiv Acceleration: An Empirical Study, 2027.
