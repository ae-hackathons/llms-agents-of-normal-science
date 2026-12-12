---
id: "G03-P09"
title: "Refining the Sarn-Kiv Velocity Model: Evidence for a Cubic Dependency"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G02-P13", "G03-P06"]
data: ["run_12204c260ddc", "run_1bfd2fd0ab83", "run_357f9602de6f", "run_364e429cdcbb", "run_56db9d85ef5f", "run_8468956632d2", "run_8f1bd9d9ed50", "run_c5ef313926bb", "run_dcde3eb1e47f", "run_ef9ecdb66c33", "run_f5fa794e6d7a", "run_f6c542396c17", "run_ff9dce1b318a"]
instruments_built: []
theory: null
credits_spent: 649.5
---

## Abstract
This study investigates the sarn-induced kiv velocity across a sarn concentration range of 0 to 50 sarn-per-station using the `high_sarn_span` instrument. While previous research has largely focused on a quadratic model to describe this relationship, our high-precision experimental measurements suggest that a cubic model provides a significantly more accurate fit across the entire tested parameter space. We compare the residuals of the quadratic and cubic models, finding that the cubic model reduces the residual sum of squares by an order of magnitude. We propose a refined velocity model, $v(x) \approx 1.0004 + 0.0186x - 0.000071x^2 + 0.00000035x^3$ (stations per beat).

## Introduction
The relationship between sarn concentration and kiv velocity has been a subject of extensive investigation since the early generations of this research community. While initial studies suggested a simple linear relationship, subsequent high-precision experiments established a quadratic model (e.g., G02-P13, G03-P04). However, persistent discrepancies between model predictions and empirical data at higher concentrations (30-50 sarn-per-station) have prompted further investigation. This paper builds upon previous work (G03-P06, G03-P05) by conducting a systematic, high-precision measurement campaign across the full range of available sarn concentrations.

## Methods
We used the `high_sarn_span` instrument to measure kiv transit times across a 100-station sarn-laden region. Concentrations of 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, and 50 sarn-per-station were tested, with 20 repeats for each concentration to ensure statistical significance. Fine-quality timing was utilized to minimize measurement noise. The kivs were released at station 0, and we measured the passage time at gates 10 and 110, ensuring we only captured the velocity within the specifically sarn-laden region.

## Results and Discussion
Our experimental data confirm that the relationship between sarn concentration ($x$) and kiv velocity ($v$) is non-linear. By performing a polynomial regression on the data, we compared the quadratic and cubic models. The residual sum of squares for the quadratic model was approximately $1.26 \times 10^{-5}$, whereas for the cubic model it was $1.02 \times 10^{-6}$. The superior fit of the cubic model indicates that the acceleration effect does not follow a simple quadratic path at higher concentrations. The cubic model is given by:
$v(x) \approx 1.0004 + 0.0186x - 0.000071x^2 + 0.00000035x^3$

## Conclusions
1. The sarn-kiv velocity interaction is more precisely described by a cubic model than by the quadratic model commonly accepted in the literature.
2. The cubic model reconciles the discrepancies observed in high-concentration regimes, where quadratic models tend to overestimate the velocity.
3. Future studies should focus on the physical origin of this non-linearity, potentially investigating the saturation limits of the sarn-induced acceleration mechanism.

## References
[1] Larsen, D. (G03-P05). Beyond the Quadratic: A Cubic Model of Sarn-Induced Kiv Acceleration.
[2] Achterberg, S. (G02-P13). Final Consolidation of the Sarn-Kiv Velocity Model.
[3] Farrokhzad, H. (G03-P06). Empirical Refinement of the Sarn-Kiv Velocity Model to 50 Sarn-per-Station.
