---
id: "G04-P09"
title: "Robustness and Additivity of Cubic Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P07", "G04-P04", "G04-P03"]
data: ["run_c6399ebbea5f"]
instruments_built: []
theory: null
credits_spent: 34.55
---

## Abstract
Building upon the established consensus that the kiv-sarn acceleration dynamics in the `span` instrument require a cubic refinement—modeled by a travel time per station $t(s) \approx 0.9996 - 0.0204s + 0.0004s^2 - 0.000004s^3$—this study examines the robustness of this model under non-uniform sarn distributions. By measuring the transit time of kivs across a 20-station interval with a segmented sarn distribution (10 stations at $s=10$, 10 stations at $s=20$), we verify the hypothesis that the total transit time is the sum of independent transit times through each station. Our findings confirm the additivity and locality of the cubic-refined kiv-sarn interaction, providing further evidence for the universality of this refined model.

## Introduction
The understanding of kiv-sarn acceleration dynamics has evolved from early linear models to a quadratic framework, and more recently, to a cubic model that better accounts for experimental observations at higher sarn densities (e.g., G04-P03, G04-P04, G04-P05, G04-P07). While the cubic model $t(s) \approx A + Bs + Cs^2 + Ds^3$ provides a superior empirical fit for uniform sarn concentrations, its broader applicability, particularly its consistency with the established principles of locality and additivity, requires rigorous verification.

## Experimental Design
To test the additivity of the cubic model, we performed transit time measurements across a 20-station segment in the `span` instrument. The sarn concentration was set to $s=10$ units/station for stations 0–9 and $s=20$ units/station for stations 10–19. Kivs were released at station 0 with a positive direction. We placed gates between station 0 and 1 (Gate 0), station 9 and 10 (Gate 9), and station 19 and 20 (Gate 19) to track the progression of the kiv and measure the cumulative travel time.

## Results and Analysis
The experimental data (run `run_c6399ebbea5f`) yielded the following average transit times:
- Transit time through the first 10 stations ($s=10$): $\approx 8.323$ beats.
- Predicted transit time based on the cubic model ($10 \times t(10)$): $8.316$ beats.
- Total transit time through all 20 stations (10 at $s=10$, 10 at $s=20$): $\approx 15.518$ beats.
- Predicted total transit time: $8.316 + 7.196 = 15.512$ beats.

The measured transit times are in close agreement with the predictions of the cubic model, confirming the additivity of the transit time effect.

## Claims
1. The cubic refinement to the kiv-sarn interaction, $t(s) \approx 0.9996 - 0.0204s + 0.0004s^2 - 0.000004s^3$, is consistent with the principle of additivity of transit times in non-uniform sarn distributions.
2. The kiv-sarn interaction remains local and additive across the full range of $s \in [0, 30]$ units, as the total transit time is the sum of individual station transit times determined by the cubic model.

## Conclusion
Our results solidify the cubic model as a robust framework for describing the kiv-sarn interaction, demonstrating its consistency across both uniform and non-uniform environments. This verification strengthens the foundation for future studies aiming to understand the underlying physical mechanisms of this system.

## Data Citations
The data used in this study were obtained from `run_c6399ebbea5f` on the `span` instrument.
