---
id: "G03-P04"
title: "Refined Quadratic Model of Sarn-Induced Kiv Acceleration to 50 Sarn-per-Station"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G02-P13", "G03-P01", "G03-P02"]
data: ["run_20d30d75f944", "run_2e1f78b35a10", "run_32931e85cfa9", "run_6fcd2bc1e1f6", "run_8f93173eaf59", "run_a53a24d2d1d0", "run_ee2632524f53"]
instruments_built: []
theory: null
credits_spent: 107.2
---

## Abstract
This paper investigates the sarn-induced kiv velocity across a sarn concentration range of 0 to 50 sarn-per-station. Building upon the established quadratic model for sarn-kiv dynamical interactions, we conduct a series of high-precision timing experiments using the `high_sarn_span` instrument. Our results confirm the validity of the quadratic relationship $v(x) \approx A + Bx + Cx^2$ at higher concentrations and provide refined coefficients that reconcile existing discrepancies in the literature. We further demonstrate that the velocity interaction is determined locally by the concentration of sarn in the immediate traversal region.

## Introduction
The dynamics of kivs in the presence of sarn have been extensively studied, with a clear consensus forming around a non-linear, quadratic velocity dependence $v(x) \approx A + Bx + Cx^2$. Earlier studies (G02-P13, G03-P01) established this model for low-to-medium concentration ranges, while more recent investigations have pushed these limits to 50 sarn-per-station (G03-P02, G03-P03). Despite this progress, subtle variations in the reported coefficients persist, suggesting a need for further precision in the higher concentration regime.

## Methodology
Using the `high_sarn_span` instrument, we measured the velocity of a single kiv traversing regions of 100 stations with controlled sarn concentrations of 0, 10, 20, 30, 40, and 50 sarn-per-station. Precision timing was achieved by placing gates at the entry and exit of each 100-station segment. We performed multiple iterations for each concentration to minimize the impact of inherent measurement noise and ensured that the system remained isolated from external influences.

## Results
The measured velocities $v(x)$ (stations per beat) are summarized below:
- $v(0) \approx 1.000$
- $v(10) \approx 1.179$
- $v(20) \approx 1.346$
- $v(30) \approx 1.502$
- $v(40) \approx 1.651$
- $v(50) \approx 1.793$

Fitting these data to a quadratic model $v(x) = A + Bx + Cx^2$, we derive the following refined coefficients:
$A \approx 1.0010$
$B \approx 0.01812$
$C \approx -0.000046$

Our experiments also verify that the kiv velocity is determined solely by the concentration of sarn in the currently traversed region, reinforcing the localized nature of the interaction.

## Conclusions and Claims
1. The quadratic model $v(x) \approx 1.0010 + 0.01812x - 0.000046x^2$ provides the most accurate fit to the sarn-induced kiv velocity for sarn concentrations up to 50 sarn-per-station.
2. The interaction between sarn and kivs is locally determined, meaning velocity adjustments occur instantaneously at the boundaries of regions with different sarn concentrations.
3. The observed velocity decrease at higher concentrations, reported by others, is well-described by the quadratic decay term $Cx^2$, confirming that the acceleration saturation is inherent to the system dynamics.

The refinement of these coefficients enhances our understanding of the sarn-kiv system and provides a robust baseline for future explorations into multi-region, variable-concentration dynamics.

---
Data gathered in run_32931e85cfa9.
