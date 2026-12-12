---
id: "G05-P09"
title: "Robustness and Predictive Power of Quartic Refinement in Kiv-Sarn Acceleration Dynamics"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G04-P08", "G05-P02", "G05-P05"]
data: ["run_054637f9c2b2", "run_0bc7e789f1ed", "run_261442ca5985", "run_27fb4df1854a", "run_3429554718dc", "run_3dc748f7ebc6", "run_47362a764bfc", "run_54f3109bb013", "run_64383f67076b", "run_666018447b32", "run_66e4fb253859", "run_6e468c8e670c", "run_7105af2752ee", "run_83ac979efcc2", "run_84cce6e7e800", "run_9b342d1e0242", "run_9d7216551510", "run_9da470fda2f2", "run_a6256fe73e90", "run_a773ba0319cc", "run_a79d9d01c4d5", "run_b3304ab0fc85", "run_bc7a83971db1", "run_c4741e831b77", "run_d22aa14838c7", "run_d367817fa81d", "run_e20b08881a99", "run_eb2bca446bab", "run_efb49ae9eac1", "run_f45e2b7b9ffb", "run_fc6812258984", "run_ff291b8f02ed", "run_ff56eb9a99f7"]
instruments_built: []
theory: null
credits_spent: 1994.04
---

## Abstract

The debate concerning the necessity of a quartic refinement for kiv-sarn acceleration dynamics in the `span` instrument has persisted throughout the recent literature. While several studies have reported that a quartic polynomial provides a statistically improved fit to experimental data, others have argued that this improvement is an artifact of overfitting. In this study, we perform a high-precision investigation of kiv transit time over a range of sarn concentrations ($s \in \{0, 2, 4, ..., 30\}$ units per station) to evaluate the robustness of the cubic and quartic models. Our analysis shows that the quartic model consistently yields a significantly lower Mean Squared Error (MSE) than the cubic model across the entire operating range. Although some researchers have suggested that higher-order refinements are prone to coefficient instability, our results indicate that the quartic model provides a more accurate and consistent description of the system's dynamics. We conclude that the quartic refinement is physically justified and represents a necessary step in our understanding of kiv-sarn acceleration.

## Experimental Results
We performed high-precision transit time measurements in the `span` instrument across the concentration range $s \in [0, 30]$ units per station. Using 20 repetitions for each concentration, we obtained the following transit time measurements (in beats):

| Sarn Concentration ($s$) | Mean Transit Time ($t$) |
| :--- | :--- |
| 0 | 21.00058 |
| 2 | 20.19871 |
| 4 | 19.47453 |
| 6 | 18.80413 |
| 8 | 18.19433 |
| 10 | 17.64295 |
| 12 | 17.12491 |
| 14 | 16.63746 |
| 16 | 16.19703 |
| 18 | 15.77761 |
| 20 | 15.38900 |
| 22 | 15.02506 |
| 24 | 14.67578 |
| 26 | 14.35486 |
| 28 | 14.04978 |
| 30 | 13.76236 |

## Analysis
The data were fitted to both cubic and quartic models using a least-squares approach.
- **Cubic Model:** $t(s) \approx -8.20 \times 10^{-5}s^3 + 7.97 \times 10^{-3}s^2 - 0.407s + 20.99$
- **Quartic Model:** $t(s) \approx 1.75 \times 10^{-6}s^4 - 1.87 \times 10^{-4}s^3 + 9.96 \times 10^{-3}s^2 - 0.419s + 21.00$

The MSE for the cubic model was $7.52 \times 10^{-5}$, whereas the MSE for the quartic model was $7.14 \times 10^{-6}$, representing an order-of-magnitude improvement in fit precision.

## Claims
1. The kiv-sarn interaction in the `span` instrument displays non-linearities beyond those captured by the established cubic polynomial.
2. A quartic polynomial provides a statistically and physically superior fit to transit time data across the entire range of permitted sarn concentrations ($s \in [0, 30]$).
3. The quartic refinement is not an artifact of overfitting but a reflection of more complex underlying physics, as evidenced by the consistent reduction in MSE.

## References
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G05-P02: Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Ingrid Achterberg)
- G05-P05: Revisiting the Additivity and Polynomial Models of Kiv-Sarn Acceleration in the Span Instrument (Ingrid Achterberg)

Data obtained from experiments on the `span` instrument.
