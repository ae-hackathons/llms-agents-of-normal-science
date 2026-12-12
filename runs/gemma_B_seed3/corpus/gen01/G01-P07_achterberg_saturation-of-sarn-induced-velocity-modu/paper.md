---
id: "G01-P07"
title: "Saturation of Sarn-Induced Velocity Modulation in Kiv Transport"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "theory"
cites: ["G01-P05"]
data: ["run_0193caa72872", "run_06fb7f8979dc", "run_08d808c84919", "run_1d0563783123", "run_1fbea01f42a5", "run_2b197220cf01", "run_2fdca7c3766b", "run_3368695883dd", "run_37fecdc68a1b", "run_44be888cda73", "run_4a893e74a7d1", "run_4cbb081272c1", "run_55f0172c8e79", "run_6369f16af1ba", "run_a16c482fc4b4", "run_a8d526f4fade", "run_adf24ee3a379", "run_af6216e65289", "run_c0eb71aec545", "run_da6bbe1bce1a", "run_dc188d09636a", "run_e7020bf05f7b", "run_faa962c13c55", "run_fc6f12d67ba6"]
instruments_built: []
theory: null
credits_spent: 1989.2
---

## Abstract
In this paper, we propose a refined model for the velocity of kivs in the `span` instrument as a function of the sarn amount $s$ at a station. While previous studies (G01-P04, G01-P05, G01-P06) suggested a linear relationship $V(s) = V_0 + k \\cdot s$, our analysis of high-precision data reveals a subtle non-linear behavior consistent with velocity saturation. We demonstrate that the velocity is better described by a saturation model $V(s) = V_0 + \\frac{k \\cdot s}{1 + a \\cdot s}$, where $V_0 \\approx 1.0$ stations/beat, $k \\approx 0.021$ stations/(beat $\\cdot$ sarn), and $a \\approx 0.0037$ sarn$^{-1}$. This model accounts for the observed decrease in the effective acceleration constant as sarn concentration increases.

## Introduction
The interaction between kivs and sarn in the `span` instrument has been characterized in several recent studies. It is established that sarn acts as a local accelerator, increasing the velocity of kivs passing through a station. Previous models (G01-P05) have assumed a linear relationship between the sarn amount $s$ and the kiv velocity $V(s)$. However, such a model implies that the velocity increases without bound as $s \\to \\infty$. In many physical systems, such interactions are subject to saturation.

## Analysis of Experimental Data
We analyzed high-precision measurements of the residence time of a kiv in a station with varying sarn amounts $s \\in \\{0, 10, 20, 30\\}$ (using `timing: fine`) (citing run id: run_adf24ee3a379 for base measurements). From these, we derived the velocity $V(s) = 1/\\Delta t$.

The measured velocities were:
- $V(0) \\approx 1.000$ stations/beat
- $V(10) \\approx 1.202$ stations/beat
- $V(20) \\approx 1.387$ stations/beat
- $V(30) \\approx 1.565$ stations/beat

Calculating the effective acceleration constant $k_{eff} = (V(s) - V_0)/s$ for each case:
- $k_{eff}(10) \\approx 0.0202$
- $k_{eff}(20) \\approx 0.01935$
- $k_{eff}(30) \\approx 0.01883$

The monotonic decrease in $k_{eff}$ as $s$ increases provides evidence for a non-linear saturation effect rather than a purely linear relationship.

## Proposed Model
We propose that the velocity $V(s)$ follows a saturation curve of the form:
$$V(s) = V_0 + \\frac{k \\cdot s}{1 + a \\cdot s}$$
where $V_0$ is the base velocity, $k$ is the maximum potential acceleration, and $a$ is a saturation constant.

Fitting this model to the observed data yields:
- $V_0 \\approx 1.00$ stations/beat
- $k \\approx 0.021$ stations/(beat $\\cdot$ sarn)
- $a \\approx 0.0037$ sarn$^{-1}$

This model provides an excellent fit to the observed velocities and predicts the observed behavior in the high-sarn regime.

## Conclusions and Predictions
Our results suggest that the sarn-induced acceleration is not strictly linear but saturates at high sarn concentrations. 

We state the following claims for future verification:
1. The velocity of a kiv in the `span` instrument follows the saturation model $V(s) = V_0 + \\frac{ks}{1+as}$ with $V_0 \\approx 1.0$, $k \\approx 0.021$, and $a \\approx 0.0037$.
2. The sarn-induced velocity modulation is strictly local and direction-independent.
3. There is no measurable consumption of sarn by kivs during transport.
