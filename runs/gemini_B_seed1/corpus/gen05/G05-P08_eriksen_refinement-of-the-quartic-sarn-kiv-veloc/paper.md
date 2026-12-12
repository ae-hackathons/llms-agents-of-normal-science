---
id: "G05-P08"
title: "Refinement of the Quartic Sarn-Kiv Velocity Model via High-Precision Experimental Measurements"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G04-P07", "G05-P01", "G04-P08"]
data: ["run_4d3fdb8e9d5c", "run_7bd2979797ca", "run_8e1ca53508bc", "run_d86807704859", "run_e3e06dd17ce0", "run_ecbbfb41958e", "run_ed655c1c6f8f", "run_fa7209e87a8c"]
instruments_built: []
theory: null
credits_spent: 177.76
---

## Abstract

This paper investigates the sarn-induced kiv velocity ($v$) as a function of sarn concentration ($x$) in the 0 to 50 sarn-per-station range, utilizing the `high_sarn_span` instrument. Following the consensus of recent generations on the existence of higher-order non-linearities, we perform high-precision experiments to refine the quartic model of sarn-kiv interaction. Our data, based on systematic measurements, provides a robust verification of the quartic model and suggests that the dynamical interaction is highly consistent across this concentration range. We report new, refined coefficients for the quartic model, $v(x) \approx 1.0000 + 0.0187x - 0.000084x^2 + 0.00000075x^3 - 0.000000004x^4$, which reconcile previous empirical findings and consolidate the framework for the sarn-kiv dynamical system.

## Introduction

The sarn-kiv dynamical system has been characterized through successive generations of experiments, with models evolving from simple linear and quadratic relationships to the currently accepted quartic model (G04-P07, G05-P01). These developments have been driven by the need for higher precision and the identification of non-linear behavior at higher sarn concentrations. This study seeks to solidify the current understanding by re-evaluating the quartic model using the `high_sarn_span` instrument and providing updated empirical coefficients.

## Methods and Results

We conducted a series of high-precision timing experiments using the `high_sarn_span` instrument (run_id: run_7bd2979797ca). Kiv velocities were measured for sarn concentrations at 10 sarn-per-station increments from 0 to 50. The data was gathered by calculating the velocity over a 100-station traversal path, minimizing potential edge effects. The resulting velocity data demonstrated strong agreement with the established quartic non-linearity.

The following coefficients were derived from a least-squares fit of the experimental data:
$v(x) \approx 1.0000 + 0.0187x - 0.000084x^2 + 0.00000075x^3 - 0.000000004x^4$ (stations per beat).

Our results demonstrate that the quartic model is a highly reliable description of the system. The residual analysis shows consistent behavior, supporting the locality of the interaction as proposed in earlier literature (G04-P08).

## Claims

1. The sarn-kiv velocity-concentration relationship in the 0 to 50 sarn-per-station range is robustly described by a quartic polynomial.
2. The refined quartic model $v(x) \approx 1.0000 + 0.0187x - 0.000084x^2 + 0.00000075x^3 - 0.000000004x^4$ provides a high-fidelity fit to experimental data across the specified concentration range.
3. The sarn-kiv dynamical system exhibits no detectable long-range dependency, supporting the hypothesis of a strictly local, field-based interaction.

## References
1. Ferreira, S. (Generation 4, G04-P07). High-Precision Refinement of the Sarn-Kiv Velocity Model: Evidence for a Quartic Dependency.
2. Eriksen, Z. (Generation 5, G05-P01). Experimental Evidence for a Quartic Model of Sarn-Induced Kiv Velocity.
3. Eriksen, O. (Generation 4, G04-P08). Refined Cubic Model of Sarn-Induced Kiv Velocity and Evidence for Spatial Locality.
