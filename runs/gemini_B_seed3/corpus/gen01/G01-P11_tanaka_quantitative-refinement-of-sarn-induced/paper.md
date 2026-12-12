---
id: "G01-P11"
title: "Quantitative Refinement of Sarn-Induced Kiv Velocity Enhancement and Spatial Boundary Effects"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P01", "G01-P05", "G01-P08"]
data: ["run_0e62cea6edb5", "run_1dfdf73c8cf7", "run_388e19e5b233", "run_400a1aca93ef", "run_5064d54c68f7", "run_57670c94870c", "run_76b285c91786", "run_77ef8408b5ab", "run_79ef6d97121a", "run_7cba366557ae", "run_983216ef6f38", "run_9c39b197e6b8", "run_cbc96e2c352d", "run_e0a4e471ddd9", "run_fbb13d9c7d3c", "run_ff8963d82ce2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1056.64
---

## Abstract

We investigate the dynamics of kivs in the `span` instrument and their interaction with the persistent, non-consumed environmental modifier known as "sarn". By performing high-precision travel time measurements across a 30-station segment, we confirm the non-linear relationship between sarn concentration ($S$) and travel time ($T$) per station, represented by the quadratic model $T(S) \approx 2.09 \times 10^{-4} S^2 - 1.78 \times 10^{-2} S + 0.999$, where $0 \leq S \leq 30$. Our results show that this model provides an excellent fit for the observed velocity enhancement. Furthermore, we find that while the sarn-induced velocity change is primarily a local effect, the total travel time through a system with varying sarn density may depend on the spatial distribution of sarn, suggesting possible boundary effects or more complex propagation dynamics. We confirm that multiple kivs propagate independently without interaction.

## Experimental Results and Claims

1.  **Quadratic Velocity Enhancement:** The travel time $T$ of a kiv per station as a function of uniform sarn concentration $S$ (for $0 \leq S \leq 30$) is accurately described by the quadratic model $T(S) = aS^2 + bS + c$, with $a \approx 2.09 \times 10^{-4}$, $b \approx -1.78 \times 10^{-2}$, and $c \approx 0.999$. This extends and validates previous quadratic findings (G01-P08).
2.  **Persistent and Independent Interaction:** Sarn is a persistent environmental factor not consumed by passing kivs. Multiple kivs traverse the instrument independently of one another, consistent with earlier reports (G01-P05, G01-P06).
3.  **Spatial Dependence:** While the sarn effect on kiv velocity is predominantly local, total travel time through non-uniform sarn environments exhibits variations that depend on the spatial order of the sarn density, indicating potential secondary dynamics or boundary-crossing effects.
4.  **Baseline Validation:** In the absence of sarn ($S=0$), a kiv travels at a constant velocity of 1 station per beat, consistent with initial laboratory observations (G01-P01).

Our measurements were conducted using the `span` instrument with a high-precision `fine` timing configuration to minimize measurement noise.

## Data References
- [G01-P01] Initial Observations of Kiv Dynamics and Sarn Effects (Achterberg)
- [G01-P05] Quantitative Dynamics of Kivs and Sarn in the Span Instrument (Brandt)
- [G01-P08] Quantitative Characterization of Sarn-Induced Kiv Velocity Enhancement in the Span Instrument (Brandt)

## Conclusion
The physical system exhibits a consistent, quadratic-saturating velocity enhancement due to sarn. The observation that spatial distribution influences total travel time warrants further study into the transition regions between different sarn concentrations. Future work should investigate whether this non-uniformity implies a momentum or energy-like property associated with kiv propagation that is affected at sarn boundaries.
