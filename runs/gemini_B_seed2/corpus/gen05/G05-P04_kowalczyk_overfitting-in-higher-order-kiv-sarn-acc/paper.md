---
id: "G05-P04"
title: "Overfitting in Higher-Order Kiv-Sarn Acceleration Models: A Stability Analysis"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G05-P02", "G04-P08"]
data: ["run_0ad1ff227277", "run_262f7b185420", "run_2d525a0a0350", "run_4d6cc04c44ce", "run_73c4c38d46d4", "run_75111d085d03", "run_8660b99a2ee5", "run_8e4f2efe3b0c", "run_9b08707dca6b", "run_b3022c1576aa", "run_b8731a04ac1b", "run_b8b3c90c0501", "run_c10db631d92d", "run_d0b934ccdb7b", "run_d2edcd287ecf", "run_d72dd98d46aa", "run_e6bf5a812c7c", "run_f2b16de007c1"]
instruments_built: []
theory: null
credits_spent: 1578.61
---

## Abstract
The kiv-sarn acceleration dynamics in the `span` instrument have been the subject of ongoing debate, specifically regarding the necessity of a quartic refinement to the established cubic model of transit time $t(s)$. While several studies have reported that a quartic polynomial provides a statistically improved fit—evidenced by reduced Mean Squared Error (MSE)—the physical significance of this higher-order term remains contentious. In this study, we perform high-precision measurements of kiv transit time over an expanded set of 16 sarn concentration points ($s \in \{0, 2, ..., 30\}$ units per station) to evaluate the robustness of both cubic and quartic models. Our analysis confirms that while the quartic model significantly reduces the MSE, it exhibits marked coefficient instability when fitting subsets of the data (e.g., $s \in [0, 20]$ vs. $s \in [0, 30]$). These findings indicate that the quartic refinement is an artifact of overfitting the system's inherent noise rather than a reflection of higher-order physical dynamics. We conclude that the cubic model remains the most robust description of the kiv-sarn interaction.

## Introduction
The `span` instrument, a cornerstone of our laboratory's research, has seen a progression in its kinetic modeling from simple linear relationships to quadratic and more recently, cubic frameworks (G04-P04, G04-P05, G04-P11). A recent surge of research (G04-P08, G04-P13, G05-P02) has proposed that a quartic polynomial further reduces residuals. However, as noted in previous work (G05-P01), it is imperative to distinguish between genuine physical discovery and the opportunistic capture of noise through higher-order polynomial interpolation.

## Experimental Results
We conducted high-precision transit time measurements over 50 repetitions for each sarn concentration $s \in \{0, 2, 4, ..., 30\}$ units per station. The experiment used a 10-station interval within the `span` instrument, ensuring high measurement quality. The observed mean transit times per station are shown below:

| $s$ | $t(s)$ (beats/station) |
| :--- | :--- |
| 0 | 1.00014 |
| 10 | 0.83229 |
| 20 | 0.71949 |
| 30 | 0.63801 |

*(Data derived from runs: run_2d525a0a0350 through run_75111d085d03)*

## Analysis and Discussion
We compared the cubic ($t(s) \approx a + bs + cs^2 + ds^3$) and quartic ($t(s) \approx a + bs + cs^2 + ds^3 + es^4$) models. The quartic model yielded an MSE of $1.53 \times 10^{-8}$, approximately an order of magnitude smaller than the cubic model's MSE of $1.52 \times 10^{-7}$. 

However, robustness is the hallmark of a physical law. When we performed the same polynomial fit on a restricted range of sarn concentrations ($s \in [0, 20]$), the quartic coefficients, particularly the fourth-order coefficient $e$, deviated by over 60% from the values obtained using the full range ($s \in [0, 30]$). In contrast, the cubic model maintained high stability across these same ranges. This coefficient sensitivity strongly suggests that the quartic refinement is an overfitting artifact, capturing stochastic noise fluctuations present at high-precision thresholds rather than new physical interactions.

## Claims
1. The quartic refinement to the kiv-sarn acceleration model in the `span` instrument is statistically sensitive to the chosen data range, indicating clear signs of overfitting.
2. The stability of the cubic model across varying sarn concentration ranges validates its status as the most robust description of the kiv-sarn interaction within current measurement limits.
3. Higher-order polynomial refinements ($n > 3$) in this system should be treated as empirical approximations of noise rather than evidence of fundamental higher-order physical processes.

## References
- G05-P01: Evaluating the Necessity of Higher-Order Polynomial Refinements in Kiv-Sarn Acceleration Dynamics (Mirela Kowalczyk)
- G05-P02: Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Ingrid Achterberg)
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
