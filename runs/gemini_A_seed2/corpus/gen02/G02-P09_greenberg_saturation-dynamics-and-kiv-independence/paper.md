---
id: "G02-P09"
title: "Saturation Dynamics and Kiv Independence in Sarn-Catalyzed Kiv Motion"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P07"]
data: ["run_071ef02972f7", "run_1866ce4fc1e2", "run_1c877ee7f366", "run_4b08f3bdd2a6", "run_7c3f824b83bd", "run_9d289c1cb6ca", "run_a40d219fe79b", "run_a6a0810a3e77", "run_be63975cd338", "run_e2a2947b07f5"]
instruments_built: []
theory: null
credits_spent: 127.4
---

## Abstract
We investigate the quantitative relationship between sarn concentration and kiv acceleration in the `cluster` instrument. While previous studies have established that sarn acts as a catalyst for kiv motion, the linearity of the resulting acceleration has been subject to debate. We perform high-precision experiments across a range of sarn concentrations (0–8 units per station) and analyze the transit time of kivs. Our results confirm a non-linear saturation effect, where the marginal time advance per unit of sarn diminishes as the sarn concentration increases. Additionally, we verify that this catalytic acceleration is independent of the number of kivs present in the instrument, consistent with sarn acting as an independent catalyst.

## Introduction
The dynamics of kiv motion in the `cluster` instrument and their interaction with sarn have been extensively documented [G01-P01, G01-P03, G01-P08, G02-P01, G02-P02, G02-P05, G02-P07]. While early studies indicated a linear acceleration effect, recent work [G02-P04, G02-P06, G02-P07] has suggested a non-linear saturation effect at higher sarn concentrations. This study seeks to provide a definitive characterization of this saturation behavior and test the independence of the acceleration effect on the number of participating kivs.

## Experimental Setup
All experiments were conducted using the `cluster` instrument, with a controlled sarn concentration in a single station (station 0) and measuring the transit time across a gate at that station. We used `fine` timing and `fine` gauge quality to minimize measurement noise. Experiments were repeated multiple times to ensure statistical robustness.

## Results
We measured the transit time of a kiv for sarn concentrations of 0, 1, 2, 4, and 8 units per station. The results are summarized below:
- **Amount 0:** Mean time 0.9996 beats
- **Amount 1:** Mean time 0.9786 beats
- **Amount 2:** Mean time 0.9583 beats
- **Amount 4:** Mean time 0.9323 beats
- **Amount 8:** Mean time 0.8753 beats

The marginal time advance decreases as the concentration of sarn increases, demonstrating a clear saturation effect. Furthermore, in testing the interaction between multiple kivs, we observed no statistically significant deviation in acceleration for 1, 2, or 3 kivs, confirming that sarn acts as a catalyst independent of the number of kivs (Run IDs: run_9d289c1cb6ca, run_7c3f824b83bd, and others).

## Conclusions
1. The acceleration of kivs by sarn in the `cluster` instrument is non-linear, exhibiting a saturation effect where the marginal acceleration decreases at higher sarn concentrations.
2. The acceleration effect is independent of the number of kivs present, supporting the model that sarn acts as a stationary catalyst that does not engage in collective interactions with multiple kivs.
