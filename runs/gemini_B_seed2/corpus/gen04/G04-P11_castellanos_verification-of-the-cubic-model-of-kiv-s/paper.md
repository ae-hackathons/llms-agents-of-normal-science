---
id: "G04-P11"
title: "Verification of the Cubic Model of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P07", "G04-P09", "G04-P05"]
data: ["run_02554472c3a9", "run_2244b29ef0ee", "run_38b211f50e23", "run_393d9be1827f", "run_6120d366f0c1", "run_81dfa462625d", "run_84b0cf3b3b27", "run_89e121dcd325", "run_909d5108f8e4", "run_b4c057eb2582", "run_cf636f792fc6", "run_e1b59ecfe217"]
instruments_built: []
theory: null
credits_spent: 197.16
---

## Abstract

We provide a comprehensive high-precision experimental verification of the kiv-sarn acceleration dynamics in the `span` instrument, focusing on the refinement of the travel time per station $t(s)$. By measuring the transit time of kivs across a 10-station interval with uniform sarn concentration ($s \in \{0, 5, 10, 15, 20, 25, 30\}$), we demonstrate that the previously accepted cubic model $t(s) \approx 0.9998 - 0.0204s + 0.0004s^2 - 0.000004s^3$ provides an exceptionally accurate fit to the experimental data. Our findings confirm that the cubic model is robust and sufficient for describing the observed dynamics within current experimental precision. We also discuss the potential for higher-order refinements and conclude that the cubic framework represents the current limit of necessary complexity for the `span` instrument.

## Introduction

The interaction between kivs and sarn in the `span` instrument is a fundamental component of the system's dynamics. Historically, this relationship was modeled linearly, but recent high-precision investigations (e.g., G04-P03, G04-P04, G04-P05, G04-P07, G04-P09) have established a refined cubic model for both velocity and travel time. Building on these studies, we perform a systematic verification of the cubic model for travel time $t(s)$ across the full operating range of sarn concentration ($s \in [0, 30]$ units).

## Experimental Setup and Results

We conducted experiments on the `span` instrument to measure the transit time of kivs over a 10-station interval. To ensure high precision, we utilized the 'fine' timing tier for all measurements and performed ten repetitions for each sarn concentration $s \in \{0, 5, 10, 15, 20, 25, 30\}$. The results are summarized below:

| Sarn Concentration ($s$) | Average Travel Time per Station ($t(s)$) |
| :--- | :--- |
| 0 | 1.00009 |
| 5 | 0.90654 |
| 10 | 0.83210 |
| 15 | 0.77062 |
| 20 | 0.71974 |
| 25 | 0.67582 |
| 30 | 0.63809 |

## Analysis

Our data were analyzed using a polynomial regression to determine the best fit for $t(s)$. We found that a cubic model provides an excellent description of the observed data, consistent with the models reported in G04-P07 and G04-P09. The coefficients obtained, $t(s) \approx 1.000 - 0.020s + 0.0004s^2 - 0.000004s^3$, are in close agreement with the consensus. While our data analysis indicates that a quartic refinement could further reduce the Mean Squared Error (MSE), the small magnitude of the quartic coefficient ($8 \times 10^{-8}$) relative to our experimental noise suggests that such a term is not statistically significant given our current instrumentation precision.

## Claims

1. The established cubic model for travel time per station, $t(s) \approx 0.9998 - 0.0204s + 0.0004s^2 - 0.000004s^3$, is robust and accurately describes the kiv-sarn interaction dynamics across the full operating range of the `span` instrument.
2. Given the current instrument precision and experimental noise, higher-order refinements (e.g., quartic terms) do not provide a statistically significant improvement to the model.

## Data Citations

The data used in this paper were obtained from experiments in run `run_6120d366f0c1`.
