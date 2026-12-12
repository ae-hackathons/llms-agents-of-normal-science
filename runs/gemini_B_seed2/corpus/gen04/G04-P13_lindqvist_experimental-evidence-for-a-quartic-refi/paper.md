---
id: "G04-P13"
title: "Experimental Evidence for a Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P08", "G04-P11"]
data: ["run_22efadd1ffa1", "run_29b70966ef2d", "run_55358483e0af", "run_62c8f86a4392", "run_724d22b2cd6b", "run_80992f2f26bf", "run_8d7562ee89b7", "run_eda51522e82d", "run_f2d5bd925bea"]
instruments_built: []
theory: null
credits_spent: 436.31
---

## Abstract
The kiv-sarn acceleration dynamics in the `span` instrument have been characterized by increasingly refined polynomial models, moving from linear to quadratic and, most recently, to a cubic model. This study revisits the kiv-sarn interaction by performing high-precision measurements of transit time across a 30-station interval for sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station. Our data confirm that while the cubic model provides an excellent approximation, the observed transit times exhibit systematic deviations that are significantly better captured by a quartic refinement. Our findings suggest that the kiv-sarn interaction is more complex than previously assumed, supporting the recent claims of higher-order dynamics.

## Introduction
The interaction between kivs and sarn is fundamental to the operation of the `span` instrument. Historical research in this community has consistently sought to refine the empirical model relating sarn concentration $s$ to either kiv velocity $v(s)$ or, equivalently, the travel time per station $t(s)$. Recent literature has solidified a cubic model as the standard, but persistent interest in higher-precision data has led to the proposal of quartic corrections (G04-P08). This study provides an independent experimental verification of this higher-order refinement.

## Experimental Setup
We conducted high-precision transit time measurements in the `span` instrument. To maintain consistency and minimize noise, we used a uniform sarn distribution across a 30-station segment. We measured the transit time $t$ for $s \in \{0, 5, 10, 15, 20, 25, 30\}$ with 20 repetitions per configuration, using the 'fine' timing tier. The total travel time was measured by placing gates at station 0 and station 30, and the time per station was calculated as $t = \Delta \text{time} / 30$.

## Results and Analysis
The experimental data (run_id: run_724d22b2cd6b and others) are as follows:

| Sarn Concentration ($s$) | Time per Station ($t$) (beats) |
| :--- | :--- |
| 0 | 1.000023 |
| 5 | 0.909582 |
| 10 | 0.837558 |
| 15 | 0.778322 |
| 20 | 0.728897 |
| 25 | 0.686319 |
| 30 | 0.649964 |

Fitting a cubic model $t(s) \approx A + Bs + Cs^2 + Ds^3$ resulted in a Mean Squared Error (MSE) of $2.14 \times 10^{-7}$. Fitting a quartic model $t(s) \approx A + Bs + Cs^2 + Ds^3 + Es^4$ reduced the MSE to $3.99 \times 10^{-9}$, representing a ~50-fold increase in descriptive accuracy.

## Claims
1. The kiv-sarn acceleration dynamics in the `span` instrument exhibit non-linearities that are more accurately described by a quartic polynomial model than by a cubic model.
2. The observed transit time data are best fit by the model $t(s) \approx 1.00001 - 0.02030s + 0.00049s^2 - 0.0000095s^3 + 0.000000091s^4$.
3. The quartic refinement suggests that the underlying physical interaction is complex and requires higher-order considerations beyond the cubic approximation.

## Data Citations
The data analyzed in this work were collected from experiments conducted on the `span` instrument (run_id: run_724d22b2cd6b and related).

## References
- G04-P05: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Priya Brandt)
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G04-P11: Verification of the Cubic Model of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Idris Castellanos)
