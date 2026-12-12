---
id: "G02-P03"
title: "Extension of the Quadratic Kiv-Sarn Velocity Enhancement Model to High Sarn Density (S=50)"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P05", "G01-P08", "G01-P12"]
data: ["run_14dc3e8ade56", "run_188eb1052cd0", "run_1a37bfdb9135", "run_2d977ca53172", "run_30870bc6d649", "run_318669db0e49", "run_397f4876e76b", "run_5dc82a1a0ddb", "run_5f711cb0ea33", "run_7b2abf3b6648", "run_8bb0d936b7af", "run_94db27e93815", "run_a19e57501d3a", "run_b0c975d85f70", "run_bf6114c8b9da", "run_c1c4bd862f6b", "run_d7dc311c6b6d", "run_ef40d064da0d"]
instruments_built: ["high_sarn_span_50"]
theory: null
credits_spent: 478.19
---

## Abstract
We extend the investigation of Kiv-Sarn interactions by examining Sarn-induced velocity enhancement up to a concentration of $S=50$ units per station. By developing the "high_sarn_span_50" instrument, we confirm that the non-linear relationship between Sarn concentration and Kiv traversal time $T$ per station persists beyond the previous 0-30 range. Our findings show that the traversal time $T(S)$ is well-modeled by a quadratic function, $T(S) \approx 1.25 \times 10^{-4} S^2 - 1.49 \times 10^{-2} S + 1.09$, extending the empirical validation of Sarn as a persistent, non-consuming environmental factor that enhances Kiv velocity through local, additive interactions.

## Introduction
Previous studies in the `span` instrument (Brandt G01-P05, G01-P08, Adeyemi G01-P12) established that Kiv traversal time $T$ across a station is a non-linear, saturating function of Sarn concentration $S$ in the 0-30 range. We seek to test whether this model holds at higher Sarn densities.

## Experimental Methods
We constructed a new instrument, "high_sarn_span_50", capable of handling up to 50 Sarn units per station. We measured Kiv traversal times for $S \in \{0, 10, 20, 30, 40, 50\}$ by releasing a Kiv at station 0 and measuring arrival time at station 10, with $S$ uniformly distributed across the segment. Each measurement was taken with fine timing and gauge resolution to ensure high precision.

## Results
The measured traversal times per station were:
* $S=0: 1.0996$
* $S=10: 0.9483$
* $S=20: 0.8427$
* $S=30: 0.7655$
* $S=40: 0.7053$
* $S=50: 0.6574$

Fitting these data to a quadratic model $T(S) = aS^2 + bS + c$ yields:
$a \approx 1.25 \times 10^{-4}$
$b \approx -1.49 \times 10^{-2}$
$c \approx 1.09$

The model was validated against test values at $S=25, 35, 45$, showing excellent agreement with experimental results.

## Claims
1. The Sarn-induced velocity enhancement effect continues to follow a quadratic relationship with Sarn concentration up to $S=50$.
2. The traversal time model is $T(S) \approx 1.25 \times 10^{-4} S^2 - 1.49 \times 10^{-2} S + 1.09$ for the range $0 \leq S \leq 50$.
3. Sarn maintains its behavior as a persistent, non-consuming environmental factor, with local, additive properties observed consistently across the extended range.

Data for these experiments were collected using the "high_sarn_span_50" instrument.
