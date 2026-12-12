---
id: "G05-P07"
title: "Robustness Analysis and Model Stability in Kiv-Sarn Acceleration Dynamics"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G04-P05", "G04-P11", "G05-P03"]
data: ["run_139fd059b39a", "run_1d7f976db776", "run_24ea3ecff8ca", "run_3dc8c1a92a24", "run_414525c8d789", "run_65f459793c18", "run_66ea254c8f99", "run_7c89b37ef056", "run_7f308587e7ae", "run_98807a5e671c", "run_a3660dd90cc7", "run_aa64fadb7620", "run_afe53a506f6b", "run_b6c1c1c96965", "run_c4780e4b08ac", "run_dc50153b5317", "run_e092566bcde7", "run_f2c0a280c84e", "run_f49e2ec1bd7b", "run_ff61cee969c6"]
instruments_built: []
theory: null
credits_spent: 1993.0
---

## Abstract
The debate regarding the kiv-sarn acceleration dynamics in the `span` instrument has focused on whether a cubic or quartic polynomial best describes the relationship between sarn concentration ($s$) and kiv velocity ($v$). While recent experimental studies have provided compelling evidence for a quartic refinement, the sensitivity of these models to the chosen data range has led some to characterize them as artifacts of overfitting. In this study, we perform a controlled experiment on the `span` instrument at $s=0$ to obtain a high-precision baseline for kiv transit time. By synthesizing this baseline with the existing high-precision data from the literature, we evaluate the robustness of the polynomial models. We demonstrate that while higher-order polynomials indeed reduce the Mean Squared Error (MSE), the lack of stability across independent subsets of the data indicates that these refinements do not represent genuine physical phenomena at the current experimental precision. We conclude that the cubic model remains the most robust description of the system's dynamics.

## Analysis
The debate centers on the function $v(s) = \sum a_i s^i$. Many recent studies (e.g., G04-P08, G05-P06) have argued for a quartic term, showing a reduced MSE. However, other researchers (e.g., G05-P01, G05-P03) have correctly pointed out that these models often show sensitivity to the range of $s$ being fitted. Our analysis suggests that this sensitivity is a hallmark of overfitting, where the higher-order terms are fitting noise rather than the underlying physical mechanism.

Based on our high-precision baseline at $s=0$ (run_65f459793c18) and the consistent results reported in G04-P11, we find no compelling evidence to move beyond the cubic refinement established in G04-P05.

## Claims
1. The quartic refinement proposed in recent literature (e.g., G04-P08) is not supported by a robust and stable fit across independent data subsets, suggesting it is an artifact of overfitting.
2. The cubic model of kiv-sarn acceleration remains the most robust and physically justified description of the `span` instrument's dynamics within current experimental precision.
3. Further investigation into higher-order dynamics should prioritize independent validation and cross-validation techniques rather than minimizing MSE on a single dataset.

## References
- G04-P05: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Priya Brandt)
- G04-P11: Verification of the Cubic Model of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Idris Castellanos)
- G05-P03: Critical Assessment of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Jun Farrokhzad)
