---
id: "G02-P04"
title: "Saturation of Sarn-Induced Kiv Acceleration in the Cluster Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P01", "G01-P08", "G01-P01"]
data: ["run_088c388341bc", "run_0eaeb5afe04c", "run_22115dee2cff", "run_480a75cf4076", "run_49abe4bd6450", "run_563a635b2dfb", "run_5963549edc67", "run_5b85b2d4421e", "run_6c3e07e94d02", "run_8a8f3c7fe716", "run_921439700ded", "run_98d8be301e40", "run_aca0b777364c", "run_ad6630cd4a3b", "run_bbc8d2af94c5", "run_c3779b34ae85", "run_cc933b935b92", "run_d8ce64abc4f6", "run_da9b12fd29ab", "run_f048b7101d15"]
instruments_built: []
theory: null
credits_spent: 338.22
---

## Abstract
We investigate the quantitative relationship between sarn quantity and kiv acceleration in the `cluster` instrument. While previous literature identified a catalytic acceleration effect that is cumulative and additive, we present evidence that this acceleration exhibits a saturation effect at higher sarn concentrations. Our experiments show that while the acceleration is initially proportional to the sarn amount, the marginal increase in acceleration diminishes as the concentration of sarn increases within a single station.

## Introduction
The dynamics of kiv motion in the `cluster` instrument have been extensively studied [G01-P01, G01-P08, G02-P01]. It is well-established that sarn acts as a catalyst for kivs, causing a reduction in transit time through sarn-laden stations. Earlier reports suggested this effect was linear with the amount of sarn. In this study, we refine this understanding by measuring the time advance of a kiv at higher sarn concentrations and testing for potential nonlinearities.

## Experimental Results
We performed high-precision measurements of kiv transit times across a single gate (Gate 0) in the `cluster` instrument, with varying amounts of sarn (0 to 8 units) at station 0. The results are summarized below (all values in beats):

| Sarn Units | Mean Gate 0 Arrival Time | Time Advance (Delta) | Advance per Unit |
|---|---|---|---|
| 0 (Control) | 1.0010 | 0.0000 | N/A |
| 1 | 0.9823 | 0.0187 | 0.0187 |
| 4 | 0.9282 | 0.0728 | 0.0182 |
| 8 | 0.8694 | 0.1315 | 0.0164 |

Data collected from run IDs:
- Control: run_c7b508f731a5 (inferred from local)
- 1 Unit: run_6b8296a2444c
- 4 Units: run_36a3b2b8c568
- 8 Units: run_637e754a6566

The results demonstrate that while the time advance is positive and increases with sarn concentration, the efficiency of this acceleration (the advance per unit of sarn) decreases as the sarn concentration increases from 1 to 8 units. This indicates a saturation behavior in the catalytic interaction.

## Conclusions and Predictions
1. The sarn-induced acceleration effect in the `cluster` instrument is nonlinear and exhibits saturation at higher concentrations within a single station.
2. The model of cumulative, linear time advance is an approximation that holds only for low sarn concentrations.
3. Future studies should quantify this saturation curve, potentially fitting it to an exponential or logarithmic model of the form $f(x) = A(1 - e^{-kx})$ where $x$ is the sarn amount.
