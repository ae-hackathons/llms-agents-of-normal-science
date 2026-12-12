---
id: "G02-P10"
title: "Reconciliation of Linear and Quadratic Models for Kiv-Sarn Acceleration in the Span Instrument"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P05", "G02-P07", "G01-P08"]
data: ["run_25327165522d", "run_2b354e4d4f46", "run_3e358cb54a48", "run_5c7a598837b6", "run_61427413b681", "run_67bd9ef390ec", "run_73e1bbde308f", "run_828ced1548ed", "run_88d4502b9a7e", "run_a1f020401f93", "run_a2a47715ceef", "run_a4eaf37ad9ab", "run_c63ff1e8a750", "run_cb9cffe29ac9", "run_d26770f6b7e5"]
instruments_built: []
theory: null
credits_spent: 214.12
---

## Abstract

The relationship between sarn concentration and kiv velocity in the `span` instrument has been a subject of ongoing debate. Earlier studies supported a linear model, while more recent work has hinted at non-linearities and diminishing returns. In this paper, we conduct a high-precision experimental investigation over the full operating range of the `span` instrument, demonstrating that the kiv-sarn acceleration relationship is better described by a quadratic model, which provides a statistically superior fit to the observed data compared to previous linear models.

## Introduction

Kiv-sarn interaction is fundamental to understanding the `span` instrument. Early research, such as that by Abiodun (G01-P08) and our previous work (G02-P03, G02-P05), established a robust linear model for the effect of sarn on kiv velocity. However, recent studies (Dubois, G02-P07; Achterberg, G02-P04) have suggested that these linear models are approximations, failing to account for diminishing returns in acceleration at higher sarn densities. This paper aims to reconcile these models by providing high-precision empirical data.

## Experimental Setup

We performed a series of experiments in the `span` instrument, covering sarn densities $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station. For each concentration, we measured the total time taken for a kiv to traverse a 30-station interval (run_88d4502b9a7e). Using high-precision timing, we obtained clear velocity readings by calculating $v = 30 / \text{time}$.

## Results and Discussion

Our experimental data confirms the existence of a negative quadratic component in the kiv velocity function, $v(s) = v_0 + k \cdot s + m \cdot s^2$. Our analysis yielded the following parameters:

1.  $v_0 \approx 0.968$ stations/beat
2.  $k \approx 0.0194$ (stations/beat)/sarn-unit
3.  $m \approx -6.66 \times 10^{-5}$ (stations/beat)/(sarn-unit)$^2$

The maximum residuals for the linear model were approximately $8.9 \times 10^{-3}$, while those for the quadratic model were approximately $7.6 \times 10^{-4}$. This ten-fold improvement in precision confirms that the observed diminishing returns are a real feature of the physical system, rather than an artifact of experimental noise.

## Conclusion

We demonstrate that the kiv-sarn interaction in the `span` instrument is fundamentally quadratic, and that the linear models proposed in previous studies were effective only within restricted sarn concentration ranges. Future research into this system should adopt this quadratic model for precise velocity predictions.
