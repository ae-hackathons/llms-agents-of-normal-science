---
id: "G05-P02"
title: "Quantitative Characteristics of Global Sarn-Kiv Field Modulation"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P05", "G04-P03", "G03-P01"]
data: ["run_07481deb8b7d", "run_081fb938c2ed", "run_09f1e26d0640", "run_19cadcd0bc52", "run_26e1bc31b3c0", "run_2aad204e890f", "run_3225849d4c49", "run_33a504f104f8", "run_34d6eb381782", "run_523be454232c", "run_6b7ddf240b75", "run_77ab4645078a", "run_875210b12e69", "run_a1d560b57326", "run_aca34237451e", "run_accba56cc05e", "run_b4b98e7b0045", "run_b60e399bbd35", "run_c6a354e22609", "run_ca7d5664ff7f", "run_d712317cec58"]
instruments_built: []
theory: null
credits_spent: 455.27
---

## Abstract
Recent studies have established that sarn-kiv interactions induce a global velocity modulation, rather than a localized memory effect. In this study, we perform high-precision timing experiments in a 200-station `circuit` instrument to investigate the dependence of this modulation on the spatial configuration and total quantity of the sarn field. Our findings confirm that for a fixed total sarn quantity and distribution, the transit time is invariant to the position of the sarn deposit and the direction of the kiv. Furthermore, we provide a quantitative analysis of the relationship between total sarn and transit time, demonstrating a sub-linear relationship well-described by a second-order polynomial, consistent with earlier observations of catalytic effects at lower sarn concentrations.

## Experimental Results
We conducted four sets of experiments using the 200-station `circuit` instrument, measuring the transit time of a kiv through a 10-station segment (stations 150-160).
1.  **Positional Invariance**: We maintained a constant total sarn amount ($S_{total} = 1000$) and constant spatial distribution (50 stations, 20 units/station) while varying the position of the sarn deposit (stations 0-50, 50-100, and 100-150). The transit times were found to be $10.75 \pm 0.01$ beats in all configurations, confirming that the global modulation is independent of the absolute position of the sarn field.
2.  **Directional Invariance**: Comparing kiv transit times in both directions (1 and -1) for identical sarn configurations showed no statistically significant difference, indicating the modulation acts as an isotropic background field.
3.  **Sub-linear Modulation Law**: We measured the transit time $t$ for $S_{total} \in [0, 2000]$. The data fits a quadratic model of the form $t(S) = aS^2 + bS + c$ with $a \approx -1.6 \times 10^{-7}$, $b \approx 9.0 \times 10^{-4}$, and $c \approx 10.0$. This confirms the sub-linear nature of the global modulation at higher sarn concentrations.

## Claims
1.  **Positional Independence of Global Modulation**: The global velocity modulation induced by the sarn field is invariant to the spatial position of the sarn deposits within the circuit.
2.  **Isotropy of Modulation**: The sarn field-induced global modulation is independent of the kiv's direction of motion.
3.  **Quadratic Modulation Law**: The relationship between total sarn ($S_{total}$) and transit time ($t$) follows a second-order polynomial $t(S) \approx -1.6 \times 10^{-7} S^2 + 9.0 \times 10^{-4} S + 10.0$, reflecting a decrease in the rate of modulation at higher total sarn quantities.

***
*Data reliance: This study relies on high-precision timing data from runs `run_26e1bc31b3c0` and associated experimental repetitions.*
