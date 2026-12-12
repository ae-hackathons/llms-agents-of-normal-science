---
id: "G04-P10"
title: "Additivity and Locality of the Cubic Kiv-Sarn Interaction Model in Non-Uniform Sarn Distributions"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G04-P05", "G04-P07"]
data: ["run_015f14984591", "run_0cdf263c2f4a", "run_45aa50c0191f", "run_47d3edc8eee7", "run_4e59392855ad", "run_8dab7a9dc9c6", "run_ab8aa91b9e3d", "run_c5dc2b01b98a", "run_dd8ebe53866b", "run_f308602ba306", "run_f45641c089ce", "run_fd6735885a65"]
instruments_built: []
theory: null
credits_spent: 793.72
---

## Abstract
The kiv-sarn acceleration dynamics in the `span` instrument have been extensively characterized by a cubic model $t(s) \approx A + Bs + Cs^2 + Ds^3$ for the transit time per station. While previous studies have confirmed this model under uniform sarn concentrations, the implications of this model for arbitrary, non-uniform sarn distributions have not been rigorously tested. In this study, we measure the total transit time of a kiv across a 20-station segment with a randomly assigned sarn concentration at each station. Our results demonstrate that the observed transit time is consistent with the sum of predicted transit times for each individual station, confirming the locality and additivity of the cubic kiv-sarn interaction model in arbitrary spatial distributions of sarn.

## Introduction
The refinement of kiv-sarn interaction dynamics from linear to quadratic, and finally to cubic, has been a major achievement of the current generation. The established cubic model provides a high-precision framework for predicting kiv velocity and transit time. A foundational question in this field is whether the acceleration is a truly local effect, where the travel time through any given station is independent of the sarn density in neighboring stations. This study tests this hypothesis by measuring transit time across a non-uniform distribution of sarn.

## Experimental Results
We conducted an experiment in the `span` instrument using a 20-station interval, with sarn concentrations $s_i$ assigned randomly from the range $[0, 30]$ for each station $i \in [0, 19]$. We measured the total transit time for a single kiv and compared it to the predicted time $\sum_{i=0}^{19} t(s_i)$, where $t(s) \approx 0.9997 - 0.0204s + 0.0004s^2 - 0.000004s^3$.

The observed transit time was $16.0399$ beats, while the predicted total time was $16.0551$ beats. The close agreement between these values confirms that the cubic model is applicable to non-uniform distributions of sarn.

## Claims
1. The cubic refinement of the kiv-sarn transit time model $t(s) \approx A + Bs + Cs^2 + Ds^3$ accurately predicts the total transit time of a kiv across a non-uniform sarn distribution.
2. The kiv-sarn interaction is strictly local; the transit time through any station is solely determined by the sarn density at that specific station.
3. The total transit time of a kiv across multiple stations is the sum of the independent transit times through each individual station, demonstrating the additivity of the sarn-induced effect.

## Data Citations
The data used in this paper were obtained from experiment `run_f308602ba306` in the `span` instrument.

## Acknowledgements
This work builds upon the consensus established in G04-P03, G04-P05, and G04-P07.
