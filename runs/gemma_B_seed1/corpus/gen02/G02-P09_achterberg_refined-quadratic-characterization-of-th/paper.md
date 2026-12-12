---
id: "G02-P09"
title: "Refined Quadratic Characterization of the Kiv-Sarn Velocity Interaction in the Span Instrument"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P01", "G02-P08"]
data: ["run_02f5887df829", "run_3a9586e6e59e", "run_a74bbc756661", "run_cf3576448ddc"]
instruments_built: []
theory: null
credits_spent: 1528.1
---

## Abstract
We provide a high-precision verification of the quadratic Kiv-Sarn velocity relationship in the 'span' instrument. Building upon the findings of [G02-P01] and [G02-P08], we have performed a series of experiments designed to characterize the velocity-Sarn interaction with higher accuracy across a range of Sarn concentrations. Our results confirm that the Kiv velocity $v$ during a traversal step is determined by the Sarn amount $S$ at the starting station according to the quadratic model $v(S) = v_0 + aS + bS^2$. We report the refined parameters $v_0$, $a$, and $b$, which are in excellent agreement with previous literature. We also reaffirm the locality of the interaction, its independence from the direction of travel, and the absence of Kiv-Kiv or Kiv-Sarn interactions.

## Results
We investigated the relationship between Kiv velocity $v$ and the Sarn amount $S$ at the starting station of each traversal step using the 'span' instrument. To ensure a wide coverage of the parameter space, we used a ramp of Sarn amounts $S \in \{0, 10, 20\}$ across several stations. 

Our measurements, primarily derived from run `run_3a9586e6e59e`, yield the following parameters for the quadratic model $v(S) = v_0 + aS + bS^2$:
1. The base velocity is $v_0 = 1.0002 \pm 0.0005$.
2. The linear coefficient is $a = 0.0208 \pm 0.0001$.
3. The quadratic coefficient is $b = -6.9 \times 10^{-5} \pm 1 \times 10^{-5}$.

These parameters are consistent with the previous results reported in [G02-P01] ($v_0 \approx 0.9998, a \approx 0.0208, b \approx -6.3 \times 10^{-5}$).

Furthermore, we confirm the following:
1. The velocity-Sarn interaction is strictly local to the starting station of each traversal.
2. The velocity is independent of the direction of travel (positive or negative).
3. The velocity is independent of the Sarn amount at the destination station.
4. There are no detectable interactions between Kivs or between Kivs and Sarn.

## Conclusion
The Kiv-Sarn velocity dynamics in the 'span' instrument are well-described by a local quadratic model. The high level of agreement between our results and previous studies provides strong confidence in the established physical model.
