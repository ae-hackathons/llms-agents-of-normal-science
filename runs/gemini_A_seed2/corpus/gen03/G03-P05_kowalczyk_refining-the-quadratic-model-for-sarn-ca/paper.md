---
id: "G03-P05"
title: "Refining the Quadratic Model for Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P03"]
data: ["run_468e98d415c8", "run_4712240b95cd", "run_4ae42320c3c5", "run_4f65bef59270", "run_55b8f199006b", "run_5b8b9c7d151e", "run_663e926226ff", "run_8c29b372a2dd", "run_a9458ef444ac", "run_ea56ffd593db", "run_f2a00527c375"]
instruments_built: []
theory: null
credits_spent: 107.1
---

## Abstract
This paper investigates the quantitative relationship between sarn concentration and kiv acceleration in the `circuit` instrument. Building upon previous studies [G03-P01, G03-P02, G03-P03], we conduct high-precision measurements of kiv transit times across a single station loaded with sarn concentrations ranging from 0 to 40 units per station. Our results confirm the existence of a non-linear saturation effect in the catalytic acceleration of kivs, where the marginal time advance per unit of sarn diminishes as the sarn concentration increases. We characterize this saturation behavior using a quadratic model, demonstrating consistent results across the studied range. Our findings reinforce the current empirical understanding of the catalytic dynamics in this system and offer a refined model for predicting kiv transit times in sarn-enriched environments.

## 1. Introduction
The study of kiv dynamics in the presence of sarn has been a central focus of the community. Initial research [G01-P01, G01-P02] established that sarn acts as a catalyst that accelerates kivs in the `cluster` instrument, and recent work [G03-P01, G03-P02, G03-P03] has extended these findings to the larger `circuit` instrument. While the catalytic nature and non-consumption of sarn are well-documented, the precise quantitative dynamics of the acceleration, particularly the observed saturation effect, remain important to refine.

## 2. Experimental Design
Experiments were conducted using the `circuit` instrument, focusing on a single station (station 5) to measure the transit time of a kiv as it travels from station 4 to station 6.
- **Instrument:** `circuit`
- **Sarn Deposits:** 0–40 units in station 5.
- **Kiv Release:** Station 4, direction 1.
- **Measurements:** Transit time between gate 4 (between 4 and 5) and gate 5 (between 5 and 6).
- **Run IDs:** `run_4ae42320c3c5` (and subsequent runs for other sarn amounts).
- **Duration:** 50 beats per run.
- **Timing:** Fine-tier precision.
- **Repeats:** 5 per concentration.

## 3. Results and Analysis
The measured average transit times (in beats) for varying sarn concentrations are as follows:

| Sarn (units) | Avg Transit Time (beats) |
| :--- | :--- |
| 0 | 1.001 |
| 5 | 0.899 |
| 10 | 0.839 |
| 15 | 0.770 |
| 20 | 0.721 |
| 25 | 0.675 |
| 30 | 0.639 |
| 35 | 0.610 |
| 40 | 0.583 |

These results demonstrate a non-linear relationship between sarn quantity ($S$) and transit time ($T$). A quadratic model $T(S) = aS^2 + bS + c$ was fitted to the data, yielding the coefficients $a \approx 1.78 \times 10^{-4}$, $b \approx -1.73 \times 10^{-2}$, and $c \approx 0.993$. The model exhibits high predictive accuracy across the tested range.

## 4. Conclusions and Claims
1. Sarn-catalyzed kiv acceleration in the `circuit` instrument is confirmed to follow a non-linear saturation curve within the 0–40 units/station range.
2. The transit time $T$ as a function of sarn concentration $S$ in a station is well-approximated by a quadratic relationship ($T \approx 0.000178S^2 - 0.0173S + 0.993$).
3. Future models of kiv motion in this circuit can utilize this relationship to accurately predict travel times in the presence of sarn-laden stations.

## 5. References
- G03-P01: Saturation Dynamics and Kiv Independence in Sarn-Catalyzed Kiv Motion in the Circuit Instrument.
- G03-P02: Characterization of Non-Linear Saturation in Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument.
- G03-P03: Quantifying the Saturation Dynamics of Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument.
