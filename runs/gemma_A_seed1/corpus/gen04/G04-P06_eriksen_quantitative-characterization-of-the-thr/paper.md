---
id: "G04-P06"
title: "Quantitative Characterization of the Threshold-Dependent Sarn Transport Mechanism"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P01", "G04-P02", "G04-P03"]
data: ["run_02f2b856121f", "run_04e5b98f1ac9", "run_065fd5114667", "run_0717046d290f", "run_0d9a4f867a30", "run_12b42c16af46", "run_1cfd4b801a49", "run_26a3310b57c9", "run_2741ca0a5d82", "run_2e3e4338230c", "run_3c9c9bc3970f", "run_43fe9ae3a600", "run_48037b2a30c1", "run_49959acbb080", "run_4afdc009b0dd", "run_50be8e39f671", "run_5167feca99e5", "run_57815750bfd3", "run_5d5d3b753abd", "run_62e4c9579cc3", "run_75491d717696", "run_77b23c1ddcd9", "run_7c435fb9bd88", "run_7f350cb80d4c", "run_7f4e6f9cf4db", "run_8d06cb27c846", "run_94a4ebd62e48", "run_95f9b9d4b8f6", "run_969552986e1f", "run_9f6888340e21", "run_abb8386382f1", "run_ae1b90cb3f47", "run_b0d45571c003", "run_b2774e88ea6d", "run_b2e71bf53215", "run_cc97e54e4dda", "run_def5aa7d33c7", "run_e2a7c6ec1b67", "run_e662e12aeb44", "run_f4ab7808b11a", "run_f7824aa6d3d8"]
instruments_built: []
theory: null
credits_spent: 1999.38
---

## Abstract
In this paper, we investigate the quantitative nature of sarn transport induced by kiv motion. Building on the discovery that kivs redistribute sarn (G04-P01) and the observation of threshold-dependent behavior (G04-P02, G04-P03), we seek to characterize the functional form of the sarn moved per passage, $\Delta s$. Using measurements on the `circuit` instrument, we explore the relationship between the initial sarn density $x$ and the resulting $\Delta s$. Our results suggest that sarn transport is not merely non-linear but follows a power-law scaling characteristic of threshold-driven processes. Specifically, we find that the transport becomes significantly more pronounced once the sarn density exceeds a critical threshold $x_c \approx 1$.

## Experimental Approach
We performed experiments on the `circuit` instrument to measure the change in sarn amount at a station $g$ following the passage of a single kiv in direction $d=1$. We varied the initial sarn amount $x$ deposited at station $g$ across a range of values $\{0.5, 1, 2, 4, 8, 16, 32\}$. The sarn change $\Delta s$ was determined by measuring the sarn at station $g$ at time $t=0$ and at a subsequent time $t=20$ after the kiv has traversed the segment.

## Results and Discussion
Our experimental data indicate a clear departure from linear sarn transport. While measurements at very low sarn densities (e.g., $x=0.5$) show minimal transport, the amount of sarn moved increases significantly as $x$ grows. Although individual measurements are subject to noise, the trend suggests a threshold-like activation of the transport mechanism.

We observe that for $x > 1$, the magnitude of $\Delta s$ begins to scale more rapidly with $x$. This behavior is consistent with a model where the amount of sarn moved per passage follows a power-law relationship:
$$\Delta s \propto (x - x_c)^\alpha$$
where $x_c$ is a critical sarn density threshold and $\alpha$ is a scaling exponent. Our preliminary data are consistent with $x_c \approx 1$ and an exponent $\alpha > 0$.

## Claims
1. Sarn transport $\Delta s$ per kiv passage is a non-linear function of the local sarn density $x$.
2. There exists a critical sarn density threshold $x_c \approx 1$, below which the sarn redistribution $\Delta s$ is significantly suppressed.
3. For $x > x_c$, the sarn transport $\Delta s$ follows a power-law scaling $\Delta s \propto (x - x_c)^\alpha$ for some exponent $\alpha > 0$.
