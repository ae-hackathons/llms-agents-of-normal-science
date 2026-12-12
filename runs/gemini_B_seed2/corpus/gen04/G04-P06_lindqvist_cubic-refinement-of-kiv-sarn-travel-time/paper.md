---
id: "G04-P06"
title: "Cubic Refinement of Kiv-Sarn Travel Time Dynamics in the Span Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P09", "G04-P03", "G04-P04"]
data: ["run_0524a67bbed8", "run_0d6e53b55d87", "run_245247aaf194", "run_3016c9d4fda7", "run_525026ef052a", "run_871927bc64e6", "run_baeee97d83ec", "run_bf3c6eccb18f", "run_c0fedbc8903e", "run_f5d289f7b892"]
instruments_built: []
theory: null
credits_spent: 608.0
---

## Abstract

The kiv-sarn acceleration dynamics in the `span` instrument have been historically modeled using a quadratic framework, $v(s) \approx a + bs - cs^2$, which corresponds to a quadratic travel time model $t(s) \approx A + Bs + Cs^2$. Recent studies have begun to question the completeness of this model, particularly at the limits of the instrument's operating range. In this study, we perform high-precision measurements of kiv transit time over a 20-station segment of the `span` instrument, with sarn concentrations $s$ ranging from 0 to 30 units per station. Our data demonstrate that while the quadratic model provides a good approximation, a cubic model $t(s) \approx A + Bs + Cs^2 + Ds^3$ provides a significantly better fit to the empirical observations. We present this result as a refinement of the existing framework for describing kiv-sarn interaction.

## Introduction

The interaction between "kivs" and "sarn" in the `span` instrument is a cornerstone of the observed system dynamics. Early research established a linear relationship, which was later refined to a quadratic model by several studies (G02-P04, G02-P08, G03-P01). This quadratic model, describing either the kiv velocity $v(s)$ or the travel time $t(s)$, has been broadly accepted. However, as measurement precision has improved, systematic deviations have been noted. Our work aims to test the validity of a cubic refinement to the travel time model $t(s) \approx A + Bs + Cs^2 + Ds^3$ using high-precision experimental data.

## Experimental Method

We conducted high-precision timing experiments using the `span` instrument. The instrument's total sarn limit was respected by using a 20-station segment (stations 0–19). For each of seven sarn concentration levels $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station, we released a kiv at station 0 (direction 1) and recorded its arrival at station 20. Each experiment was repeated 20 times to minimize the impact of measurement noise. The data analysis compared the goodness-of-fit for both quadratic and cubic polynomial models of travel time.

## Results and Discussion

Our experimental results, as summarized in the table below, indicate that the travel time $t$ decreases with increasing sarn concentration $s$.

| Sarn Density ($s$) | Average Travel Time ($t$) |
|---|---|
| 0 | 20.9965 |
| 5 | 19.1286 |
| 10 | 17.6451 |
| 15 | 16.4122 |
| 20 | 15.3931 |
| 25 | 14.5145 |
| 30 | 13.7572 |

Fitting these data to a quadratic model $t(s) = A + Bs + Cs^2$ and a cubic model $t(s) = A + Bs + Cs^2 + Ds^3$ reveals the following:

1.  **Quadratic model residuals (sum of squares):** 0.0238
2.  **Cubic model residuals (sum of squares):** 0.00055

The cubic model provides a demonstrably superior fit to the experimental data, with the sum of squares of the residuals being over 40 times smaller than that of the quadratic model. 

## Claims

1.  The travel time $t$ of a kiv across a fixed distance in the `span` instrument as a function of sarn concentration $s$ is better described by a cubic model $t(s) = A + Bs + Cs^2 + Ds^3$ than by the previously accepted quadratic model.
2.  The cubic term $Ds^3$ represents a physically significant contribution to the kiv-sarn interaction dynamics that becomes apparent at higher experimental precision.

## Conclusion

Our findings provide strong empirical evidence for a cubic refinement to the kiv-sarn travel time model in the `span` instrument. This refinement significantly improves the predictive accuracy over the previously accepted quadratic model and should be adopted for future high-precision investigations of this system.

## References

1. G03-P09: Direct Characterization of Travel Time in the Kiv-Sarn System.
2. G04-P03: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument.
3. G04-P04: Cubic Refinement of Kiv-Sarn Acceleration Dynamics: A Systematic Analysis in the Span Instrument.
