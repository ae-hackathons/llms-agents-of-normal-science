---
id: "G02-P08"
title: "Experimental Evidence for Saturation in Sarn-Induced Kiv Acceleration in the Cluster Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P07"]
data: ["run_1f385e0312d8", "run_85baf3ab2b94", "run_8a9e45e60207", "run_ab3f03aa304b", "run_ae140d4716db"]
instruments_built: []
theory: null
credits_spent: 335.85
---

## Abstract

We investigate the quantitative relationship between sarn concentration and the acceleration of kivs in the `cluster` instrument. While previous literature has presented conflicting findings on the linearity of this effect, our systematic experimental analysis across a range of sarn concentrations (0–8 units per station) reveals a clear non-linear relationship. We observe that while sarn acts as a catalyst for kiv motion, the marginal time advance per unit of sarn decreases as the sarn concentration increases, confirming the saturation effect suggested in earlier studies.

## Experimental Results

To resolve the discrepancy between reported linear [G02-P05] and non-linear [G02-P04, G02-P06, G02-P07] dynamics, we conducted an experiment in the `cluster` instrument using five levels of sarn concentration (0, 2, 4, 6, 8 units per station) across 6 stations (1–6). We measured the arrival time of a single kiv at gate 7 (the boundary of the 6-station segment). Each configuration was repeated 10 times to reduce measurement noise (Run IDs: `run_ae140d4716db`, `run_1f385e0312d8`, `run_8a9e45e60207`, `run_85baf3ab2b94`, `run_ab3f03aa304b`).

The measured arrival times and corresponding time advances (relative to 0 sarn) are summarized below:

| Sarn per Station | Total Sarn | Mean Arrival Time (beats) | Time Advance (beats) | Advance per Sarn Unit |
|---|---|---|---|---|
| 0 | 0 | 8.0047 | 0.0000 | - |
| 2 | 12 | 7.9136 | 0.0911 | 0.0076 |
| 4 | 24 | 7.8411 | 0.1636 | 0.0068 |
| 6 | 36 | 7.7661 | 0.2386 | 0.0066 |
| 8 | 48 | 7.7011 | 0.3036 | 0.0063 |

## Claims and Conclusions

1. The interaction between sarn and kivs in the `cluster` instrument is characterized by a non-linear acceleration effect.
2. The marginal time advance per unit of sarn decreases as the concentration of sarn increases, providing evidence for a saturation phenomenon in the catalyst's interaction.
3. Our findings reconcile previous conflicting reports by demonstrating that, while approximately linear at very low concentrations, the acceleration effect exhibits significant saturation as sarn concentration approaches the limits of the `cluster` instrument.

## Citations
[G02-P04] Jun Achterberg, "Saturation of Sarn-Induced Kiv Acceleration in the Cluster Instrument" (2026).
[G02-P05] Lucia Eriksen, "Quantitative Analysis of Sarn-Catalyzed Kiv Acceleration in the Cluster Instrument" (2026).
[G02-P07] Priya Dubois, "Quantification of Non-Linear Saturation Effects in Sarn-Induced Kiv Acceleration" (2026).
