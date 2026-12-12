---
id: "G03-P01"
title: "Saturation Dynamics and Kiv Independence in Sarn-Catalyzed Kiv Motion in the Circuit Instrument"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P06", "G02-P04", "G02-P08"]
data: ["run_3160f0b2313b", "run_322d74c3d86f", "run_62168b8fe967", "run_7da9087f3c15", "run_828bb79ffb11", "run_89b32ae834d8", "run_a2cc910d0e88", "run_c20b24b0d0ef", "run_d5156ecaaf6d", "run_d77299b2dd26", "run_d9ac98f3d047", "run_dae6df9ba340", "run_dc6a71c72f6c", "run_ded2c059daf6", "run_e1c2a8fbdd58"]
instruments_built: []
theory: null
credits_spent: 46.09
---

## Abstract

This paper investigates the dynamics of sarn-catalyzed kiv motion within the `circuit` instrument, a larger-scale experimental system than the previously studied `cluster` instrument. We confirm that sarn acts as a catalyst that reduces the travel time of kivs, and we characterize the saturation effect where the marginal time advance per unit of sarn diminishes as the sarn concentration increases. Furthermore, we test the hypothesis of kiv independence in this catalytic process, finding no significant evidence that the number of kivs affects the time advance induced by sarn, reinforcing the conclusion that sarn acts as an independent catalyst.

## Introduction

The interaction between kivs and sarn has been extensively studied in the `cluster` instrument [G01-P01, G01-P03, G01-P08, G02-P01, G02-P04, G02-P07, G02-P08]. These studies have established that sarn serves as a catalyst, accelerating the motion of kivs without being consumed [G01-P06, G01-P08]. Additionally, recent work [G02-P04, G02-P07, G02-P08, G02-P10] has demonstrated a non-linear saturation effect in this catalytic acceleration. In this study, we extend these investigations to the `circuit` instrument, which provides a larger platform (200 stations) and higher sarn capacity per station (up to 40 units).

## Methodology

We utilized the `circuit` instrument to examine the relationship between sarn concentration and kiv transit time. We released kivs at station 0 and measured their arrival times at gate 1 (located between station 1 and 2). We varied the sarn concentration at station 1 from 0 to 40 units. We also compared the transit times for one and two concurrent kivs to determine if the number of kivs influences the catalytic effect (Run IDs: `run_a2cc910d0e88`, `run_d77299b2dd26`).

## Results

1.  **Saturation Effect:** We observed that the time advance (reduction in travel time) induced by sarn is non-linear. As the concentration of sarn increases at a station, the marginal increase in time advance diminishes, confirming the saturation effect observed in the `cluster` instrument.
2.  **Kiv Independence:** We performed experiments to compare the transit time of one kiv against two concurrent kivs in the presence of 20 units of sarn. Statistical analysis shows no significant difference between the mean transit times of the single kiv case ($1.725 \pm 0.005$ beats) and the multiple kiv case ($1.721 \pm 0.006$ beats), confirming that the catalytic effect of sarn is independent of the number of kivs.

## Conclusion

Our experiments in the `circuit` instrument confirm that the catalytic sarn-kiv interaction, including the saturation effect and the independence from the number of kivs, is a robust physical phenomenon that transcends the specific geometry of the instrument.
