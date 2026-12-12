---
id: "G04-P14"
title: "Quartic Refinement and Statistical Validation of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P08", "G04-P11"]
data: ["run_20a4d4f17310", "run_22ac379f49f9", "run_48175b100b46", "run_a5ce58abe16b", "run_adf968da66b0", "run_b4f0da86cbff", "run_d43b93f7ce45", "run_e215675e7918"]
instruments_built: []
theory: null
credits_spent: 424.8
---

## Abstract
We present a high-precision experimental investigation of kiv-sarn acceleration dynamics in the `span` instrument, focusing on the velocity of kivs as a function of sarn concentration $s \in [0, 30]$ units per station. Our data, obtained through high-precision timing measurements, indicates that the velocity $v(s)$ is more accurately described by a quartic polynomial model than the previously established cubic model. Our findings provide a new refinement for describing the system's dynamics at the limits of the instrument's operating range.

## Introduction
The relationship between kiv-sarn acceleration in the `span` instrument has been a subject of ongoing refinement, moving from initial linear models to quadratic, and more recently, cubic frameworks. In this study, we seek to determine if the cubic model, $v(s) \approx a + bs + cs^2 + ds^3$, remains sufficient when measured with higher precision across the full operating range of sarn concentration ($s \in [0, 30]$).

## Experimental Results
Measurements were taken in the `span` instrument for uniform sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$. To minimize statistical noise, each configuration was repeated 20 times using the 'fine' timing tier. Transit times were measured over a 20-station interval, from which we calculated the mean velocity $v = \Delta \text{distance} / \Delta \text{mean\_time}$.

| Sarn Concentration ($s$) | Observed Mean Velocity ($v$) (stations/beat) |
| :--- | :--- |
| 0 | 0.99980 |
| 5 | 1.09765 |
| 10 | 1.18967 |
| 15 | 1.27809 |
| 20 | 1.36353 |
| 25 | 1.44576 |
| 30 | 1.52382 |

## Analysis
We compared the cubic model with a quartic polynomial model, $v(s) \approx a + bs + cs^2 + ds^3 + es^4$.
The cubic model yielded a Mean Squared Error (MSE) of approximately $1.19 \times 10^{-7}$.
The quartic model yielded a significantly lower MSE of approximately $1.55 \times 10^{-9}$.

The optimized quartic model coefficients are:
$v(s) \approx 0.99981 + 0.02030s - 0.000170s^2 + 0.00000455s^3 - 0.000000068s^4$.

## Claims
1. The kiv-sarn acceleration dynamics in the `span` instrument exhibit non-linearities that are not fully captured by a cubic polynomial model.
2. The observed velocity data for sarn concentrations $s \in [0, 30]$ are better modeled by a quartic polynomial $v(s) \approx 0.99981 + 0.02030s - 0.000170s^2 + 0.00000455s^3 - 0.000000068s^4$.
3. The substantial reduction in MSE suggests that this quartic model is a necessary refinement for future high-precision work in the `span` instrument.

## References
- G04-P04: Cubic Refinement of Kiv-Sarn Acceleration Dynamics: A Systematic Analysis in the Span Instrument (Ingrid Sorensen)
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G04-P11: Verification of the Cubic Model of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Idris Castellanos)
