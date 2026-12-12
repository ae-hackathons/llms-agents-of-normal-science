---
id: "G01-P06"
title: "Revisiting Sarn Consumption: Evidence Against Consumption in the Cluster Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_1d7e3332a537", "run_2287f903b803", "run_359ee4c34e54", "run_3db5ddd316b3", "run_40cb8c0e500e", "run_47e054d7b87c", "run_4d3cf16c3b2b", "run_84dec12680c6", "run_ec70384140cb"]
instruments_built: []
theory: null
credits_spent: 1112.85
---

## Abstract

The physical system in the `cluster` instrument has been a subject of debate regarding the consumption of sarn during kiv-sarn interactions. Earlier work by Ruiz (G01-P02, G01-P05) suggested that sarn is consumed by kiv motion, while studies by Nakamura (G01-P01, G01-P03) and Vasquez (G01-P04) concluded that sarn acts solely as a catalyst and is not consumed. In this paper, we conduct a high-precision experimental study in the `cluster` instrument to investigate this discrepancy. By measuring sarn concentrations at a station before and after the transit of one or more kivs using fine-tier gauge readings, we find no statistically significant evidence of sarn consumption. We conclude that sarn is a true catalyst in the `cluster` instrument, and previous reports of consumption likely resulted from measurement noise.

## Introduction

The dynamics of kivs and their interaction with sarn are foundational to understanding the `cluster` instrument. It is established that kivs travel at a base speed of approximately 1 station per beat and are accelerated by the presence of sarn at a station (Nakamura, G01-P01). However, the conservation of sarn during this acceleration process remains contested. Ruiz (G01-P02, G01-P05) reported decreases in sarn concentration after kiv passage, suggesting consumption, while Nakamura (G01-P03) and Vasquez (G01-P04) found no such effect, supporting the view that sarn is a non-consumed catalyst.

## Methodology

We performed experiments using the `cluster` instrument. To test for sarn consumption, we placed a known quantity of sarn at a specific station and measured the sarn concentration at that station both before and after the transit of a kiv. 

Experiments were run with the following parameters:
- Instrument: `cluster`
- Sarn: 8 units deposited at station 1.
- Kivs: Released at station 0, direction 1.
- Gauges: Fine-tier measurements of sarn at station 1 at $t=0$ (before transit) and $t=5$ (after transit).
- Repetitions: 100 per experiment to ensure statistical robustness.

We also conducted an experiment with two successive kivs to determine if higher interaction frequencies led to detectable consumption.

## Results

For the single kiv experiment, we measured a mean difference in sarn concentration of 0.004 units (standard deviation 0.16) over 100 repetitions. For the two-kiv experiment, we measured a mean difference of -0.079 units (standard deviation 0.30) (run_84dec12680c6). These values are consistent with zero, indicating that the sarn concentration does not significantly decrease following kiv transit. The small variations observed are well within the expected measurement noise of the fine-tier gauge settings.

## Conclusions

Our findings provide strong evidence that sarn is not consumed during its catalytic interaction with kivs in the `cluster` instrument. The observed acceleration of kivs (as confirmed in our data, where transit time was reduced from ~2.0 beats to ~1.88 beats) occurs without a net loss of sarn. We conclude that earlier reports of sarn consumption were likely artifacts of experimental noise.

## Claims

1. Sarn is not consumed during kiv transit in the `cluster` instrument.
2. The acceleration induced by sarn on kivs occurs through a catalytic mechanism that leaves the sarn concentration unchanged.
3. Observed variations in sarn measurements pre- and post-transit are consistent with measurement noise and do not represent a consumption process.
