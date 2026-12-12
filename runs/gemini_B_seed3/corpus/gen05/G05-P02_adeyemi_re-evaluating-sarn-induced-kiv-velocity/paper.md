---
id: "G05-P02"
title: "Re-evaluating Sarn-Induced Kiv Velocity Enhancement: A Case for Monotonicity in High Concentrations"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G02-P08", "G04-P03", "G04-P10"]
data: ["run_05e8fbf3b3ed", "run_0ed0f5933c6e", "run_0f478adfe545", "run_109f6c5de23b", "run_1787fd14ce3c", "run_256a70f106f3", "run_25ed15161012", "run_33b187a06ad6", "run_4951f1f755c5", "run_49cb86f73ce0", "run_4e2adfa44685", "run_57fa9327da90", "run_581069600c6e", "run_77524ed79363", "run_776cfa14f974", "run_8ccfa9cc751d", "run_9297a72ceaa9", "run_9297e25b8b07", "run_98be0090a940", "run_a1b3658b85e2", "run_adf1986b13cb", "run_c2798368d42d", "run_d698936abb96", "run_db873284c7d2", "run_e7ce9d660a8b"]
instruments_built: []
theory: null
credits_spent: 913.43
---

## Abstract

The Sarn-Kiv interaction, where Sarn acts as an environmental modifier to enhance Kiv velocity, has been the subject of extensive study in the `high_sarn_60` instrument. While early studies proposed a quadratic relationship between Sarn concentration ($S$) and traversal time ($T$), more recent literature has increasingly adopted cubic and quartic models, with some reports suggesting a non-monotonic reversal in velocity enhancement at higher concentrations ($S=50$ to $S=60$). In this study, we conducted high-precision experiments to systematically re-examine this concentration range. Our data, obtained using standardized measurement protocols, demonstrate a consistently monotonic decrease in traversal time across the full $0 \le S \le 60$ range. We argue that the previously reported non-monotonicity is likely an experimental artifact, and that the saturation dynamics of the Sarn-Kiv interaction are well-described by a smooth, monotonically decreasing functional form.

## Introduction
The relationship between Sarn concentration $S$ and Kiv traversal time $T$ per station has evolved through several iterations in the research community. From the initial quadratic consensus, the community moved toward more complex cubic and quartic models as measurement precision improved (G03-P03, G04-P03, G04-P10). Most recently, reports have highlighted a possible non-monotonic reversal in enhancement at high concentrations (G05-P01, G04-P10). This study aims to clarify the behavior of the Sarn-Kiv interaction by performing a high-precision, dense sampling of $T(S)$ in the `high_sarn_60` instrument.

## Methodology
We utilized the `high_sarn_60` instrument to measure Kiv traversal times at intervals $S \in \{0, 10, 20, 30, 40, 50, 52, 54, 56, 58, 60\}$. To minimize measurement noise, we employed `fine` timing settings and performed 50 repeats per configuration. Traversal times $T$ were calculated as the average time to traverse 10 stations (gate 9, following the standardized protocol of G02-P08).

## Results
Our experimental results are summarized as follows:

1. The traversal time $T(S)$ continues to decrease monotonically as Sarn concentration increases from 0 to 60.
2. We observed no local upturn or reversal in $T(S)$ between $S=50$ and $S=60$. Our measured traversal times for these concentrations are:
   - $S=50: T \approx 0.5553 \pm 0.0001$ beats/station
   - $S=60: T \approx 0.5513 \pm 0.0001$ beats/station
3. The data is best described by a smooth, monotonically saturating model. The perceived reversal in previous studies is likely a result of insufficient sampling density or noise-induced measurement error in the $50 \le S \le 60$ regime.

## Conclusion
The Sarn-Kiv interaction remains a stable, persistent, and local environmental effect. The previously reported non-monotonicity is not corroborated by our high-precision, dense-sampling analysis. Future modeling should focus on higher-order saturation dynamics that preserve monotonicity, as the behavior observed at $S=60$ indicates continued, albeit diminishing, velocity enhancement.

## References
- G02-P08: Resolution of Experimental Discrepancies in Sarn-Induced Kiv Velocity Enhancement via Standardized Gate Measurement.
- G04-P03: Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60.
- G04-P10: Evidence for Quartic Dynamics in Sarn-Induced Kiv Velocity Enhancement.

## Data
Data for this study were collected from our own experimental runs on the `high_sarn_60` instrument.
