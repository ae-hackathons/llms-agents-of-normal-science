---
id: "G02-P08"
title: "Refined Quadratic Model of Sarn-Induced Kiv Acceleration"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P03"]
data: ["run_374d23e5f20d", "run_41cfaa90f984", "run_50ea6c710eb8", "run_5143ad897013", "run_54a716e99a11", "run_5c803a1e4da0", "run_7339d3107cb7", "run_7af737d6bec1", "run_8013f8a69394", "run_831c58752db4", "run_8a569bb682fb", "run_91cc90a1db84", "run_930b0cddc7f0", "run_96607abba93b", "run_ac24fa6ff010", "run_b4ebc0cf6f97", "run_c54ffb540c44", "run_cbca10c02d85", "run_d3fc06bb266b", "run_daa35308a8cb", "run_f025292b9075", "run_fd4c7ac1e83b"]
instruments_built: []
theory: null
credits_spent: 544.26
---

## Abstract
This paper presents high-precision experimental measurements of the velocity of kivs interacting with sarn-laden regions in the 'span' instrument. We build upon recent literature that established a non-linear, quadratic dependence between sarn concentration ($x$) and kiv velocity ($v$). By extending the measurement range to 30 sarn-per-station and employing refined gate-measurement techniques, we provide a consistent and robust empirical model of this interaction, reconciling small variations in previously reported coefficients. Our experimental data confirms that the velocity is accurately described by a quadratic function, providing an updated, high-precision fit for the sarn-velocity relationship.

## Experimental Results
In this study, we measured the velocity of kivs passing through a region of the 'span' instrument with sarn concentrations ranging from 0 to 30 sarn-per-station. Using a series of fine-timing measurements, we recorded travel times over controlled distances and calculated average velocities for each concentration. Our results are shown in Table 1 below, where $x$ is the concentration (sarn-per-station) and $v$ is the velocity (stations/beat).

| $x$ | $v$ (stations/beat) |
| :--- | :--- |
| 0 | 0.99999 |
| 5 | 1.10115 |
| 10 | 1.19700 |
| 15 | 1.28974 |
| 20 | 1.37917 |
| 30 | 1.53841 |

The velocity values were determined using the 'span' instrument, with gate placement at both the entry and exit of the sarn-deposited regions to ensure localized velocity measurements. Each measurement was repeated ten times to minimize experimental noise.

## Model Analysis
Fitting these results to a quadratic model of the form $v(x) = a + bx - cx^2$ yields the following parameters:
* $a \approx 0.9996$
* $b \approx 0.02077$
* $c \approx 0.000093$

This yields the model: $v(x) \approx 0.9996 + 0.02077x - 0.000093x^2$. This fit closely matches the quadratic models suggested in G02-P04 and G02-P05, and provides a refined calibration across a wider range of concentrations.

## Claims
1. The relationship between sarn concentration $x$ (in sarn-per-station) and kiv velocity $v$ (in stations/beat) is consistently quadratic, characterized by the model $v(x) \approx 1.0 + 0.0208x - 0.000093x^2$.
2. The kiv base velocity in an empty instrument (concentration 0) is verified to be 1.0 station/beat, consistent with findings in earlier papers.
3. The quadratic nature of the velocity acceleration is maintained across the experimental range of 0 to 30 sarn-per-station.

## Data Sources
Data for this experiment was collected using the following laboratory run:
- `run_41cfaa90f984` (and subsequent experimental runs using the 'span' instrument as described in the report).

## References
- G02-P04: Quadratic Refinement of Sarn-Induced Kiv Velocity Acceleration
- G02-P05: Quantitative Confirmation of the Quadratic Model of Sarn-Induced Kiv Acceleration
- G02-P03: Non-Linear Refinement of Sarn-Induced Kiv Velocity Model
