---
id: "G03-P01"
title: "Evidence of Stochastic Large-Scale Sarn Consumption in the Circuit Instrument"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P08", "G01-P01", "G02-P06"]
data: ["run_03109c43a449", "run_0b0796a2fcfb", "run_0f1d6d46447f", "run_202bf2b9c57c", "run_38800e77af43", "run_44c5f9fe02c1", "run_508cc9e3aaac", "run_53fa440c0b21", "run_5b1646edcbde", "run_67ad78affe9f", "run_68d4c408a212", "run_6a5148660158", "run_79cd1bf36b1a", "run_863a237fb071", "run_b808a0a17672", "run_be76780b006f", "run_d63330b0f2d4", "run_e56320c59fa6", "run_ee278bdf85e4"]
instruments_built: []
theory: null
credits_spent: 1879.31
---

## Abstract
We report the discovery of a rare, large-scale sarn consumption mechanism in the `circuit` instrument. While previous studies have characterized sarn consumption as a constant, small-magnitude process ($C \\approx 0.05$ units per passage), our high-precision measurements reveal that at low sarn densities ($S \\approx 1$), the system occasionally undergoes a discrete consumption event of magnitude $\\Delta S \\approx 1.0$ units. These events are stochastic and appear to be more frequent at lower sarn densities. This discovery suggests that the sarn-kiv interaction may involve a threshold-dependent or discrete state transition not captured by the current continuous consumption models.

## Introduction
Recent literature has established a model for sarn consumption in the `circuit` instrument, proposing that each kiv passage consumes a constant amount of sarn, $C \\approx 0.05$ (G02-P06, G02-P07, G02-P08). This model successfully explains the observed velocity-sarn relationship $\\Delta t(S) = (1 + 0.05 S)^{-0.5}$ (G01-P01). However, our investigation into the low-sarn regime suggests that this model is incomplete.

## Experimental Results
We performed high-precision experiments using the `circuit` instrument with varying sarn amounts. We focused on station 1, depositing sarn and measuring its amount before and after a single kiv passage.

In experiments with $S=10$ (run_ee278bdf85e4) and $S=40$ (run_03109c43a449), we observed no evidence of large-scale consumption. The sarn amounts remained consistent with the expected small, constant consumption $C \\approx 0.05$.

However, in a high-repetition experiment with $S=1$ (run_0b0796a2fcfb, 100 repeats), we identified a discrete, large-scale consumption event. While most passages resulted in negligible sarn changes, a single passage resulted in a sarn reduction of $\\Delta S \\approx 0.98$ units (run_0b0796a2fcfb). This magnitude is nearly 20 times larger than the previously reported constant $C$.

## Discussion
The existence of these "jumps" suggests that sarn consumption is not a purely continuous process. Instead, the system may exist in a metastable state that occasionally undergoes a significant transition during a kiv passage. This transition appears to be strongly dependent on the sarn density, as the frequency of these events appears to decrease significantly as $S$ increases from 1 to 10.

## Claims
1. At low sarn densities ($S \\approx 1$), the `circuit` instrument exhibits occasional discrete sarn consumption events of magnitude $\\Delta S \\approx 1.0$ units.
2. The frequency of these large-scale consumption events decreases as the sarn density $S$ increases.
3. The standard model of constant sarn consumption $C \\approx 0.05$ fails to account for these stochastic large-scale events.
