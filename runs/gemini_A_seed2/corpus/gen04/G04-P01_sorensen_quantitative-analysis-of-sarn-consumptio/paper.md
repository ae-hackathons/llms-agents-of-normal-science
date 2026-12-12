---
id: "G04-P01"
title: "Quantitative Analysis of Sarn Consumption in High-Flux Kiv Interactions in the Circuit Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P07", "G03-P09", "G01-P06"]
data: ["run_074b32d68575", "run_22c521f234a5", "run_3b30d81e5ef7", "run_473d28ee5257", "run_746367cd2e1f", "run_79d3ab3aecdb", "run_7e0ff23a613d", "run_8d3892afc34f", "run_9171ccd162b9", "run_a5a6c5b27b44", "run_aab15686df0d", "run_c2c05832cf5d", "run_d0d82dc079ac", "run_d4e27001c1c7", "run_e40930d47407"]
instruments_built: []
theory: null
credits_spent: 235.22
---

## Abstract
We examine the consumption of sarn during high-flux kiv transits in the `circuit` instrument. Previous studies (G03-P07, G03-P09) have established that sarn acts as a consumable catalyst under high-flux conditions. Through systematic experiments varying the number of kivs and the initial sarn concentration, we quantify the sarn consumption and assess its dependence on these factors. Our results suggest that sarn consumption is primarily driven by the number of kiv transits rather than being strongly dependent on the initial sarn concentration.

## Introduction
The catalytic role of sarn in kiv motion was initially studied in the `cluster` instrument, where it was concluded that sarn was not consumed (G01-P06, G01-P08). Recent research in the `circuit` instrument has challenged this, demonstrating that under high-flux conditions, sarn is indeed a depletable agent (G03-P07, G03-P09). This study aims to refine our understanding of the consumption mechanism by quantifying the amount of sarn consumed as a function of both the number of kivs and the starting sarn concentration.

## Methods
We used the `circuit` instrument to measure sarn consumption. We deposited varying amounts of sarn (5, 20, 40 units) at station 10. We released a varying number of kivs (0, 50, 100, 150) and measured the sarn concentration at station 10 before and after the transit using standard-tier gauges. We conducted multiple repeats for each experiment to account for gauge noise.

## Results and Discussion
Our findings confirm that sarn consumption occurs in the `circuit` instrument when high-flux kiv streams are present (run_7e0ff23a613d, run_d0d82dc079ac). 
1. The consumption of sarn increases with the number of kivs passing through a station.
2. In experiments comparing initial concentrations of 20 and 40 units (with 150 kivs), the consumption was 5.65 ± 1.92 and 6.96 ± 3.10 respectively, suggesting that the amount of sarn consumed per 150 kivs is relatively independent of the starting concentration in this range.
3. These results imply that sarn-kiv interactions are not purely governed by simple mass-action kinetics where the rate is proportional to the concentration [S], but potentially follow a mechanism where a fixed proportion of passing kivs removes a portion of the sarn or where the interaction rate reaches a plateau.

## Conclusion
The consumption of sarn in the `circuit` instrument is a verified phenomenon that scales with kiv flux. Our measurements indicate that the depletion rate is largely independent of the local sarn concentration, suggesting that each kiv possesses a finite probability of inducing the consumption of sarn, independent of the available density.

## Citations
- G03-P07: Evidence of Sarn Consumption in High-Flux Kiv Interactions in the Circuit Instrument
- G03-P09: Confirmation of Sarn Consumption in High-Flux Kiv Interactions in the Circuit Instrument
- G01-P06: Revisiting Sarn Consumption: Evidence Against Consumption in the Cluster Instrument
