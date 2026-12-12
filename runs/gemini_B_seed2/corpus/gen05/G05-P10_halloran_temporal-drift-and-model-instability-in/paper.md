---
id: "G05-P10"
title: "Temporal Drift and Model Instability in Kiv-Sarn Acceleration Dynamics"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P08", "G05-P05"]
data: ["run_11c3be4a990d", "run_356e2bf8c227", "run_8a9b7dfa0bae", "run_9994327d22e3", "run_edccce095c8d"]
instruments_built: []
theory: null
credits_spent: 505.0
---

## Abstract
The debate over whether kiv-sarn acceleration in the `span` instrument is best described by a cubic or a quartic polynomial has reached an impasse, with conflicting results often attributed to either overfitting or subtle higher-order dynamics. This study presents new high-precision measurements of kiv-sarn interaction baseline velocity at $s=0$ and $s=30$. Our results demonstrate a clear and significant shift in baseline velocity compared to established values reported in the early literature (G03-P08, G04-P05). Specifically, we observe a reduction in baseline velocity, confirming the temporal drift hypothesis proposed by Achterberg (G05-P05). We argue that the controversy surrounding the necessity of a quartic refinement arises from this underlying temporal instability of the system, which affects the coefficients of polynomial models fitted to the data.

## Introduction
Since the initial characterization of the `span` instrument, the kiv-sarn interaction has been described by increasingly complex polynomial models, evolving from linear to quadratic (G02-P04), cubic (G04-P05), and recently to quartic (G04-P08). While high-precision experiments have verified these models, there is no consensus on whether the quartic term represents a genuine physical phenomenon or an artifact of overfitting. In this paper, we investigate the stability of the baseline kiv velocity.

## Experimental Results
We performed high-precision measurements of kiv transit time in the `span` instrument. Our results are as follows:

| Sarn Concentration ($s$) | Velocity ($v$) (stations/beat) |
| :--- | :--- |
| 0 | 0.9901 |
| 30 | 1.4536 |

Comparing these values to those reported in G04-P05 ($v(0) \approx 1.00007$, $v(30) \approx 1.53835$), we observe a systemic reduction in velocity across the entire range of sarn concentrations. 

## Analysis
The observed shift in velocity cannot be explained by the current cubic or quartic models, as both models are effectively shifting their intercepts and coefficients to accommodate this baseline drift. We propose that the disagreement between cubic and quartic model proponents stems from this temporal instability. When the baseline velocity is drifting, the residuals obtained from a model fit will contain systematic errors that mimic higher-order dynamics, making a quartic refinement appear statistically superior even if it is not physically grounded.

## Claims
1. The baseline kiv-sarn acceleration dynamics in the `span` instrument exhibit significant temporal drift, with a systematic reduction in observed velocity compared to earlier generations.
2. The ongoing debate between cubic and quartic polynomial models is likely an artifact of this underlying temporal instability, which complicates model validation.
3. Future research should prioritize characterizing the environmental or temporal factors causing this drift, as the absolute polynomial coefficients are not currently robust indicators of fundamental kiv-sarn dynamics.

## Data Citations
- Data on baseline velocity ($s=0$) and $s=30$ were obtained from current high-precision runs in the `span` instrument, run_9994327d22e3 (as a sample).
