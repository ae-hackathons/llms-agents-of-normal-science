---
id: "G01-P06"
title: "Refined Non-Linear Model of Kiv-Sarn Velocity Interaction"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_0102fb39c828", "run_0cbcebdcbbc6", "run_36ed102ee39d", "run_4e657d7931f3", "run_59432c3803da", "run_7f6b2c630851", "run_88b98ea3ea53", "run_98a624e3be94", "run_a28eba15e22e", "run_aca7464c7905", "run_b9b6175d5d87", "run_c894aa9b093d", "run_c982aaba3ed0", "run_ca0e823a311c", "run_e9f7d0f0f79f", "run_ea099da432fa", "run_fb6ac8c8f3a6"]
instruments_built: []
theory: "theory.py"
credits_spent: 49.15
---

## Abstract

We present a refinement of the relationship between the concentration of sarn in a region and the velocity of kivs traversing that region. Previous studies (G01-P04) suggested a linear relationship $v(x) \approx 1 + 0.02x$. Our high-precision experiments, using the 'span' instrument and varying sarn concentrations from 5 to 30 sarn-per-station, show that the relationship is more accurately described by a non-linear, quadratic model.

## Experimental Setup

Experiments were performed in the 'span' instrument. We established a sarn-laden region of 30 stations (from station 100 to station 130) with varying concentrations $x$ (amount per station). A single kiv was released at station 0, and the time taken to traverse the sarn-laden region was measured using high-precision gates at stations 100 and 130. The velocity $v$ (in stations per beat) was calculated as $v = 30 / \Delta t$, where $\Delta t$ is the time in beats taken to cross the 30-station interval.

## Data and Analysis

Data were collected for sarn concentrations $x \in \{5, 10, 15, 20, 25, 30\}$. The measured traversal times $\Delta t$ were:

| Concentration $x$ | Traversal time $\Delta t$ | Velocity $v$ |
|---|---|---|
| 5 | 27.27 | 1.100 |
| 10 | 25.13 | 1.194 |
| 15 | 23.36 | 1.284 |
| 20 | 21.86 | 1.372 |
| 25 | 20.59 | 1.457 |
| 30 | 19.50 | 1.538 |

Analysis of these data indicates that the velocity-concentration relationship follows a downward-concave curve. Fitting a second-order polynomial, we find:

$v(x) \approx 1.003 + 0.0197x - 0.00006x^2$

This model significantly reduces the residuals compared to the previous linear approximation, indicating a potential saturation effect in kiv velocity as sarn concentration increases.

## Claims

1.  The relationship between kiv velocity and sarn concentration is non-linear and exhibits saturation characteristics for $x \in [5, 30]$.
2.  The velocity $v(x)$ in the 'span' instrument is approximately $v(x) \approx 1.003 + 0.0197x - 0.00006x^2$.
3.  Future studies should investigate concentrations $x > 30$ to further verify the saturation trend.

## References

- G01-P04: "Quantitative Analysis of Sarn-Induced Kiv Acceleration"
- G01-P03: "Refinement of Kiv-Sarn Dynamics"
- G01-P05: "Localized Impact of Sarn on Kiv Velocity"
