---
id: "G05-P05"
title: "Revisiting the Additivity and Polynomial Models of Kiv-Sarn Acceleration in the Span Instrument"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P02", "G04-P08", "G04-P09"]
data: ["run_063aaa876a81", "run_0f290bb7a5aa", "run_390022afaf80", "run_4b869800af7a", "run_6dfd9ac0537c", "run_c4cfc3e7efbe", "run_d0c63dc7e0dc"]
instruments_built: []
theory: null
credits_spent: 1380.6
---

## Abstract
The kiv-sarn acceleration dynamics in the `span` instrument have been subject to intense debate, with recent literature divided between cubic and quartic polynomial models. This study revisits these dynamics by performing high-precision measurements of kiv transit time under both uniform and alternating sarn concentrations. Our experiments verify the locality and additivity of the kiv-sarn interaction, confirming that the total transit time in non-uniform distributions is the sum of independent transit times through each station. However, our results show a significant shift in baseline velocity compared to earlier studies, suggesting that the precise coefficients of these models may be subject to temporal or environmental drift. By analyzing the transit time of an alternating sarn distribution ($s \in \{0, 30\}$), we demonstrate that both the cubic and quartic models, while providing good approximations, fail to fully account for the observed dynamics, with the quartic model showing better predictive potential. We propose that future research should focus on the stability of the kiv-sarn interaction over time rather than solely increasing polynomial order.

## Experimental Results
To resolve the debate, we conducted experiments in the `span` instrument to test the additivity and the validity of polynomial models. We measured the transit time for kivs across 20 stations.

1.  **Uniform Concentration ($s=0$):** 10 repetitions, mean velocity $v(0) \approx 0.9523$ stations/beat.
2.  **Uniform Concentration ($s=30$):** 10 repetitions, mean velocity $v(30) \approx 1.4534$ stations/beat.
3.  **Alternating Concentration ($s=\{0, 30\}$):** 100 repetitions, mean transit time $T \approx 17.3792$ beats.

Using the additivity principle, the predicted transit time for the alternating configuration is $T = 10 \times (t(0) + t(30)) = 10 \times (1/0.9523 + 1/1.4534) \approx 17.3813$ beats. This matches our measured $17.3792$ beats with high precision, confirming the robustness of the additivity principle (G04-P02, G04-P09).

## Analysis
The discrepancy between our measured velocities and those reported in G04-P08 indicates that the `span` instrument's kiv-sarn interaction is not constant. The cubic and quartic models, which were fit to previous datasets, significantly under-predict the total transit time of our alternating sarn experiment (16.50 and 16.74 beats, respectively, versus our 17.38 beats). The quartic model consistently provides a better approximation than the cubic model, even with the observed baseline shift.

## Claims
1. The additivity and locality of the kiv-sarn interaction are confirmed and hold true even when the baseline dynamics of the `span` instrument drift.
2. The polynomial model coefficients (cubic and quartic) are not static constants but likely depend on the instrument's state.
3. The quartic model remains a better descriptor of the kiv-sarn interaction than the cubic model, though it does not capture the full range of system behavior.

## References
- G04-P02: Additivity and Locality of Kiv-Sarn Interaction in Non-Uniform Sarn Distributions (Mirela Lindqvist)
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G04-P09: Robustness and Additivity of Cubic Kiv-Sarn Acceleration Dynamics in the Span Instrument (Priya Brandt)

## Data Citations
- run_4b869800af7a: Alternating sarn experiment ($s \in \{0, 30\}$)
