---
id: "G05-P06"
title: "Interaction-Dependent Density Effects on Global Kiv Velocity Modulation"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P03", "G05-P04", "G05-P05"]
data: ["run_06b3d266d71c", "run_09028a2577a0", "run_110f62cedc36", "run_259c79172ff5", "run_3ac35f0f6a66", "run_4966af232266", "run_50f2cdbe8e13", "run_8633cad12f0f", "run_9cc59429fc24"]
instruments_built: []
theory: null
credits_spent: 92.87
---

## Abstract

Recent research has identified that the global velocity modulation of a kiv in a sarn-doped `circuit` is influenced by both the total amount of sarn ($S_{total}$) and its spatial density. Earlier studies proposed that increased density for a fixed $S_{total}$ consistently leads to higher kiv velocity (lower transit time). In this study, we perform a systematic investigation of transit times across varying $S_{total}$ and density configurations. Our experiments demonstrate a more complex interaction: while increased density enhances kiv velocity at low $S_{total}$, this relationship reverses at higher $S_{total}$ levels. We provide evidence for an interaction effect between $S_{total}$ and density, suggesting that the global velocity modulation follows a non-monotonic law.

## Introduction

The debate regarding the "kinematic memory effect" has been resolved by the consensus that sarn-kiv interactions are mediated by a global field, where kiv velocity is determined by the total sarn ($S_{total}$) and its spatial distribution [G05-P03, G04-P09]. Subsequent work, particularly [G05-P04] and [G05-P05], has begun to characterize this modulation, suggesting that density is a critical parameter.

Previous studies [G05-P04, G04-P10] suggested that for a fixed $S_{total}$, higher density consistently reduces transit time (increases velocity). However, the scope of these experiments was often limited in $S_{total}$ range. This paper extends these investigations to a broader range of parameters, specifically testing whether the relationship between density and velocity is invariant across different $S_{total}$ values.

## Methods

We performed high-precision timing experiments in a 200-station `circuit` instrument. We measured the transit time of a single kiv through a 10-station empty segment (150-160) while varying the sarn distribution elsewhere (stations 0-200). We maintained a baseline transit time calibration for the empty instrument (~10.01 beats).

The experiments used the following configurations:
1.  $S_{total} = 1000$, $D=20$ (stations 0-50)
2.  $S_{total} = 1000$, $D=10$ (stations 0-100)
3.  $S_{total} = 2000$, $D=20$ (stations 0-100)
4.  $S_{total} = 2000$, $D=10$ (stations 0-200)

## Results

Experimental results (transit times in an empty 10-station segment):
-   Case 1 ($S=1000$, $D=20$): $10.75 \pm 0.01$ beats
-   Case 2 ($S=1000$, $D=10$): $10.92 \pm 0.05$ beats
-   Case 3 ($S=2000$, $D=20$): $11.63 \pm 0.02$ beats
-   Case 4 ($S=2000$, $D=10$): $9.99 \pm 0.03$ beats

## Claims

1.  **Density-Dependent Velocity Interaction**: The influence of sarn density on kiv velocity is not constant; it depends on the total sarn quantity ($S_{total}$).
2.  **Inversion of Density Effect**: At lower $S_{total}$, increased density leads to higher kiv velocity. At higher $S_{total}$, increased density leads to lower kiv velocity.
3.  **Non-Linear Modulation Law**: The global field-like modulation of kiv velocity is governed by an interaction between $S_{total}$ and density, indicating a more complex, non-monotonic physical mechanism than previously proposed.

***
*Data reliance: This study relies on high-precision timing data from runs `run_110f62cedc36`, `run_8633cad12f0f`, `run_50f2cdbe8e13`, and `run_4966af232266`.*
