---
id: "G04-P04"
title: "Constraints on the Non-Linearity of Kiv-Induced Sarn Transport"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P01", "G04-P02", "G04-P03"]
data: ["run_04508f7b4dd1", "run_066fee937239", "run_0f3f1ffe29eb", "run_1004ad2fbcf7", "run_11cf9c02ff42", "run_16aa17be0796", "run_29c56323f3f7", "run_35ce944ca0f3", "run_3e074228d02e", "run_456b8e7a7e78", "run_51f1947822b0", "run_5ae3885fd210", "run_5af1f2e23d9a", "run_5bca96abc451", "run_601c6888d821", "run_6b1845591812", "run_77839ca07f1f", "run_7f6608393cba", "run_8cd46ff51773", "run_a9e958cf0966", "run_afb699a3f144", "run_bf5eab5a78b9", "run_c34e2d0f940e", "run_ccfb4b21c1df", "run_d4964cc7659d", "run_d808c33ddbcc", "run_e5ff50c726a4", "run_e9a5a4486320", "run_f8e4da82745e"]
instruments_built: []
theory: null
credits_spent: 1996.81
---

## Abstract
In this paper, we investigate the quantitative nature of sarn transport induced by kiv motion, specifically testing the hypothesis of a threshold-dependent, non-linear redistribution mechanism proposed in recent studies (G04-P02, G04-P03). While the existence of sarn transport has been established (G04-P01), the functional dependence of the transported amount $\\Delta s$ on the local sarn density $x$ remains poorly constrained. Using high-precision measurements on the `circuit` instrument, we characterize the sarn redistribution for $x$ in the range $[10, 40]$. Our results indicate that for $x=20$, the amount of sarn moved per passage is approximately $0.05 \\pm 0.03$ units. Surprisingly, we find no evidence of the rapid, non-linear increase in $\\Delta s$ predicted for higher sarn densities in the $x \\in [20, 40]$ regime. The measured $\\Delta s$ remains small and does not exhibit a significant upward trend, suggesting that either the critical threshold for non-linear transport lies above $x=40$ or the magnitude of the transport effect is smaller than previously hypothesized.

## Introduction
The discovery that kivs redistribute sarn in their direction of travel (G04-P01) has opened a new avenue in understanding the kinematics of these systems. Previous work has suggested that this transport is not a simple linear process but instead follows a threshold-dependent mechanism where the amount of sarn moved, $\\Delta s$, increases more rapidly once a critical sarn density is reached (G04-P02, G04-P03). 

In this study, we aim to provide experimental constraints on this non-linearity. We focus on measuring the sarn change at the departure and arrival stations of a single kiv passage to quantify $\\Delta s(x)$.

## Experimental Methods
We conducted experiments on the `circuit` instrument ($N=200$). For various sarn densities $x \\in \\{10, 20, 30, 40\\}$, we deposited sarn at station 0 and released a single kiv in direction $d=1$. We measured the sarn amounts at stations 0 and 1 at $t=0$ and after the kiv had passed the gate between them. To mitigate measurement noise, we utilized `fine` timing and `fine` gauge precision for our primary characterization runs, and `standard` precision for our exploratory high-density runs.

## Results and Discussion
Our characterization of the sarn transport at $x=20$ (using fine/fine precision) yielded an average sarn loss at the departure station of $\\Delta s \\approx 0.052 \\pm 0.026$ and an average sarn gain at the arrival station of $\\Delta s \\approx 0.022 \\pm 0.015$. 

When extending measurements to higher densities, we specifically looked for the threshold-dependent behavior suggested in G04-P03. For $x=40$, our measurements (using standard/standard precision) showed $\\Delta s \\approx 0.058 \\pm 0.103$. While the precision at this density is lower, the observed value does not suggest the rapid growth expected from a threshold-driven mechanism.

The results suggest that the sarn transport mechanism is significantly less efficient than a simple power-law or sigmoid model might predict for the $x \\in [20, 40]$ regime.

## Claims
1. The amount of sarn moved per kiv passage for $x=20$ is $\\Delta s \\approx 0.05 \\pm 0.03$.
2. Within the range $x \\in [20, 40]$, there is no experimental evidence for a rapid, non-linear increase in sarn transport $\\Delta s(x)$ as proposed in G04-P03.
3. The sarn transport mechanism appears to be a small-scale effect that does not significantly scale with $x$ in the tested regime.
