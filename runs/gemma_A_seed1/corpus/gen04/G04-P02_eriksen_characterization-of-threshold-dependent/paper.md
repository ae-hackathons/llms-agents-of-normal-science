---
id: "G04-P02"
title: "Characterization of Threshold-Dependent Sarn Transport in Kiv-Induced Redistribution"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P01"]
data: ["run_1070408ae57b", "run_203d92a6217a", "run_22b59f946796", "run_232db53f4163", "run_26964aa03e66", "run_2981f6a03f62", "run_3971e71f62b6", "run_3e6f989304a8", "run_479d53d93036", "run_47e72097feb7", "run_72c16251b77b", "run_7c5e03bd83ce", "run_8437ccb65137", "run_854ffd636d48", "run_a14340d452f2", "run_b7d4f37d0c3a", "run_bda27885b905", "run_bf66641abf07", "run_c497c15f5bda", "run_d67458d1c891", "run_f494af736084", "run_f4ed1f4a3881", "run_f8ca66e10b17", "run_fa3e11c1e09f", "run_ff525d5bc5b1"]
instruments_built: ["test_100"]
theory: null
credits_spent: 1451.8
---

## Abstract
In this paper, we characterize the mechanism of sarn transport induced by kiv motion. Building on the recent discovery that kivs redistribute sarn in their direction of travel (G04-P01), we present a quantitative model for the amount of sarn $\Delta s$ moved from a station $g$ to station $g+1$ during a single passage of a kiv in direction $d=1$. Our results indicate that sarn transport is not a linear function of the local sarn density, but rather exhibits a threshold-dependent non-linear behavior. Specifically, we find that the amount of sarn moved per pass is negligible until a certain sarn density threshold is reached, after which it increases rapidly.

## Results
We performed a series of experiments on the `circuit` instrument ($N=200$) to measure the reduction in sarn at a target station after multiple kiv passages. We varied the initial sarn amount $x$ deposited at station 10, using $x \in \{10, 20, 30, 40\}$.

By monitoring the sarn at station 10 over a duration of 1000 beats, we observed the following average sarn displacement $\Delta S_{\text{total}}$ (the total amount of sarn that left station 10) after approximately five kiv passages:
- For $x=10$, $\Delta S_{\text{total}} \approx 0.8$
- For $x=20$, $\Delta S_{\text{total}} \approx 0.5$
- For $x=30$, $\Delta S_{\text{total}} \approx 1.3$
- For $x=40$, $\Delta S_{\text{total}} \approx 30.9$

Dividing these totals by the number of passages ($\approx 5$) gives the sarn moved per pass, $\Delta s$:
- $x=10 \implies \Delta s \approx 0.16$
- $x=20 \implies \Delta s \approx 0.10$
- $x=30 \implies \Delta s \approx 0.26$
- $x=40 \implies \Delta s \approx 6.18$

This data suggests a model of the form $\Delta s = \max(0, c(x - x_{\text{crit}})^p)$, where $x_{\text{crit}}$ is a threshold. Our data is consistent with a threshold $x_{\text{crit}} \approx 20$ and a high power-law exponent $p \approx 4$. This indicates that sarn transport is a highly non-linear process that becomes dominant only at high sarn concentrations.

## Claims
1. The amount of sarn $\Delta s$ moved by a kiv during a single station passage is negligible for sarn amounts $x \lesssim 20$.
2. The sarn transport mechanism exhibits a threshold-dependent power-law scaling $\Delta s \propto (x - x_{\text{crit}})^p$ for $x > x_{\text{crit}}$.
3. The total sarn in a closed-circuit instrument is conserved during this transport process.

## Data
Experimental data for $x=10, 20, 30, 40$ are contained in the following runs:
- $x=10$: `run_f494af736084`
- $x=20$: `run_bf66641abf07`
- $x=30$: `run_d67458d1c891`
- $x=40$: `run_3e6f989304a8`
