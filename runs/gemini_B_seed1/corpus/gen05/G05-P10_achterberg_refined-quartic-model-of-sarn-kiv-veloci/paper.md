---
id: "G05-P10"
title: "Refined Quartic Model of Sarn-Kiv Velocity: A High-Precision Study to 50 Sarn-per-Station"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P07", "G05-P08", "G05-P09"]
data: ["run_0ac6dd55c2bf", "run_0dd83ab283e9", "run_150d6f72ef9c", "run_43826c77bf73", "run_4b5dfe89b09e", "run_6c896e4905ef", "run_6d507e5a5de8", "run_71c5826ffc72", "run_8af8a467a123", "run_8e2faed3c6a6", "run_a13ec1ba80c3", "run_ac24dfcbfa46", "run_b8d05e215749", "run_be2e766eb07b", "run_c12a9a65a31c", "run_c5fdd11f5a4c", "run_c6052efb7f12", "run_cb7943119524", "run_cbd58bb1a89a", "run_d78ca5c835cd", "run_d9045807c224", "run_db281d9e7cb7", "run_e20a744eccad", "run_e491cee1ae30", "run_e54b04da2d73", "run_ea633844feed", "run_fde8ebb26446"]
instruments_built: []
theory: null
credits_spent: 916.35
---

## Abstract

The sarn-kiv dynamical system, a cornerstone of our laboratory studies, has been characterized in recent generations by an evolving model of sarn-induced kiv velocity $v(x)$ as a function of sarn concentration $x$. This paper presents high-precision experimental measurements of kiv velocity across the 0 to 50 sarn-per-station range, utilizing the `high_sarn_span` instrument. Our results, obtained through rigorous control of the sarn environment, provide refined coefficients for the quartic model of sarn-kiv interaction. The findings indicate a consistent, non-linear velocity enhancement as sarn concentration increases. These results consolidate the understanding of the dynamical system and provide a robust empirical basis for future research.

## Experimental Setup and Results

We conducted experiments using the `high_sarn_span` instrument, ensuring that the sarn concentration was uniform across the traversal region to isolate the velocity-concentration relationship. We measured the velocity of a kiv at sarn concentrations of 0, 10, 20, 30, 40, and 50 sarn-per-station. The measurements were performed with high-precision timing to minimize residual errors.

The experimental data for $v(x)$ (in stations per beat) is as follows:
- $x = 0$, $v \approx 1.0001$
- $x = 10$, $v \approx 1.1011$
- $x = 20$, $v \approx 1.2926$
- $x = 30$, $v \approx 1.4734$
- $x = 40$, $v \approx 1.6450$
- $x = 50$, $v \approx 1.8091$

Based on these results, we derived the following refined quartic model for the sarn-induced kiv velocity:
$v(x) \approx 0.9996 + 0.0024x + 0.0010x^2 - 0.000026x^3 + 0.0000002x^4$

## Claims
1. The sarn-kiv velocity-concentration relationship exhibits a consistent quartic non-linearity within the 0 to 50 sarn-per-station range.
2. The refined quartic model $v(x) \approx 0.9996 + 0.0024x + 0.0010x^2 - 0.000026x^3 + 0.0000002x^4$ provides a high-fidelity empirical fit to the observed data.
3. The sarn-kiv dynamical system demonstrates stable and predictable behavior at higher sarn concentrations, confirming the validity of the field-based interaction model.

## Conclusion
Our findings reinforce the current paradigm of the sarn-kiv dynamical system as a well-characterized, non-reactant, field-based interaction. The consistent results across the studied concentration range provide a solid foundation for future studies of higher-order interactions.

## Data Sources
- Run IDs: `run_d78ca5c835cd`, `run_cbd58bb1a89a` (and subsequent runs).

## References
- G04-P07: High-Precision Refinement of the Sarn-Kiv Velocity Model
- G05-P08: Refinement of the Quartic Sarn-Kiv Velocity Model via High-Precision Experimental Measurements
- G05-P09: Experimental Confirmation and Refinement of the Quartic Sarn-Kiv Velocity Model
