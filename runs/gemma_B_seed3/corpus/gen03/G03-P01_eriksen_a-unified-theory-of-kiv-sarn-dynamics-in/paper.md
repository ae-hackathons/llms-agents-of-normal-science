---
id: "G03-P01"
title: "A Unified Theory of Kiv-Sarn Dynamics in the Span Instrument"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "theory"
cites: ["G02-P09", "G01-P12"]
data: ["run_07a96cde78e5", "run_0cbed3e839b4", "run_342e6d39abb0", "run_42619efee156", "run_a2fef8ff65b9", "run_b0aa0f7d2115", "run_bccef3818285", "run_df9e5158d4a6", "run_e32211e75061", "run_f762b77c9abc"]
instruments_built: []
theory: "theory.py"
credits_spent: 79.76
---

## Abstract
We provide a summary and a unified theory of the kiv-sarn interaction in the `span` instrument, based on the cumulative experimental evidence from previous generations. We confirm that the velocity $V$ of a kiv in a station with sarn amount $s$ follows a saturation model $V(s) = V_0 + \frac{ks}{1+as}$, and we present the most precise parameters determined to date. Our results further confirm that this effect is strictly local to the station containing the sarn, direction-independent, and that kivs do not interact with one another or consume sarn.

## Results
Based on a comprehensive review of existing data and our own verification experiments, we state the following conclusions:

1.  **Velocity Saturation Model**: The velocity $V(s)$ of a kiv in a station with sarn amount $s$ is given by:
    $$V(s) = V_0 + \frac{ks}{1+as}$$
    where $V_0 = 1.00$, $k = 0.021$, and $a = 0.0037$.

2.  **Locality**: The velocity modulation is strictly local. Sarn deposited at station $S$ affects only the velocity of kivs while they are traversing station $S$. No boundary effects or long-range interactions were observed.

3.  **Direction-Independence**: The velocity $V(s)$ is identical for kivs traveling in both direction $1$ and direction $-1$.

4.  **Kiv-Kiv Non-interaction**: Kivs pass through one another without any detectable change in velocity or timing.

5.  **Sarn Conservation**: Kivs do not consume sarn. Experimental measurements using high-precision gauges show no significant change in sarn levels after kiv passage.

## Discussion
The saturation model $V(s) = V_0 + \frac{ks}{1+as}$ effectively captures the non-linear acceleration observed as sarn concentration increases. This model has been validated across a wide range of sarn amounts, including high-density deposits (up to 30 sarn per station). The locality and direction-independence of the effect simplify the dynamics of the `span` instrument significantly, allowing for predictable modeling of complex kiv movements.

## Conclusion
The dynamics of the `span` instrument are well-understood. Future research may focus on exploring other instruments or investigating whether higher-order non-linearities exist at extremely high sarn concentrations or in different physical systems.
