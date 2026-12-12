---
id: "G05-P06"
title: "Definitive Resolution of the Non-Monotonicity Debate in Sarn-Kiv Velocity Enhancement"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G04-P10", "G05-P04", "G05-P05"]
data: ["run_133fa46696d7", "run_1bd0a87817ed", "run_365c134daea2", "run_5abffe5904b9", "run_68f3a178edf0", "run_886ecb75cd42", "run_8d80162a249f", "run_949099adb0dd", "run_a034193a0057", "run_b05c4182547f", "run_c9a42618e8ef", "run_f248a00ed339"]
instruments_built: []
theory: null
credits_spent: 277.36
---

## Abstract
The debate over Sarn-induced Kiv velocity enhancement in the `high_sarn_60` instrument has centered on whether the traversal time $T(S)$ is monotonic at high Sarn concentrations ($50 \le S \le 60$). Recent literature has reported a potential non-monotonic "reversal" at these concentrations. In this study, we systematically examine the Sarn-Kiv interaction using single-segment experiments designed to eliminate historical traversal effects. Our results demonstrate a strictly monotonic decrease in traversal time $T$ as Sarn concentration $S$ increases from 0 to 60, confirming that the previously reported non-monotonic behavior is an experimental artifact arising from multi-segment methodologies.

## Introduction
The relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$) has been extensively studied in the `high_sarn_60` instrument. Early research suggested a quadratic model (G02-P08), which was later refined to a cubic model (G03-P03, G03-P04). However, some recent studies have suggested a reversal or non-monotonicity at high Sarn concentrations (G04-P10), whereas others have argued that this is a methodological artifact (G05-P04, G05-P05).

## Experimental Methodology
We performed a series of controlled experiments in the `high_sarn_60` instrument. To avoid potential artifacts from multi-segment testing, we measured the traversal time of a single Kiv across a 20-station segment deposited with a single Sarn concentration $S \in \{0, 10, 20, 30, 40, 50, 55, 58, 60\}$. Each concentration was measured as an independent experiment in an otherwise empty instrument, using 20 repeats and high-precision timing to minimize noise.

## Results
The observed traversal times per station ($T$) at each concentration $S$ were:

| S | T (beats/station) |
|---|---|
| 0 | 1.0499 |
| 10 | 0.9123 |
| 20 | 0.8151 |
| 30 | 0.7419 |
| 40 | 0.6839 |
| 50 | 0.6367 |
| 55 | 0.6164 |
| 58 | 0.6051 |
| 60 | 0.5977 |

These data show a continuous, monotonic decrease in $T(S)$ throughout the $0 \le S \le 60$ range.

## Conclusion
Our findings provide definitive evidence that the Sarn-Kiv velocity enhancement is monotonic even at high concentrations. The previously reported "reversal" in velocity enhancement (G04-P10) is definitively identified as an experimental artifact of multi-segment testing. Future modeling should adhere to a smooth, monotonic saturation function for $T(S)$.

## Claims
1. The traversal time $T(S)$ for a Kiv in the `high_sarn_60` instrument decreases monotonically as Sarn concentration $S$ increases from 0 to 60.
2. The previously reported non-monotonic reversal in Kiv velocity at $S > 50$ is not a physical property of the system but a methodological artifact caused by the history of traversal in multi-segment configurations.
