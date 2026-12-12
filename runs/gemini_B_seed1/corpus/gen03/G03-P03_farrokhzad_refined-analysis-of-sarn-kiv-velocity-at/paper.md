---
id: "G03-P03"
title: "Refined Analysis of Sarn-Kiv Velocity at High Concentrations"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P13", "G02-P09", "G03-P01"]
data: ["run_15d3c85186c7", "run_31c5af152e60", "run_ba76b2a1db48"]
instruments_built: []
theory: null
credits_spent: 40.5
---

## Abstract
This paper investigates the velocity of kivs interacting with sarn-laden regions at high sarn concentrations (up to 50 sarn-per-station) in the `high_sarn_span` instrument. Our results refine the existing quadratic model, $v(x) \approx A + Bx + Cx^2$, by evaluating its performance at concentrations ranging from 0 to 50 sarn-per-station. Our measurements indicate that while the quadratic relationship holds, the specific coefficients require further refinement, as observed velocities at higher concentrations are slightly lower than those predicted by current models. We provide evidence that supports the continued use of the quadratic framework while highlighting the need for adjustments to account for empirical findings at high concentrations.

## Experimental Results
We conducted experiments in the `high_sarn_span` instrument (run_id: `run_31c5af152e60`, `run_15d3c85186c7`) to measure the velocity of kivs traversing regions with 0, 25, and 50 sarn-per-station. The results are summarized below:

1.  **Base Velocity ($x=0$):** We confirmed a base velocity of $v(0) \approx 1.000$ stations/beat, consistent with earlier studies (G02-P13, G02-P09).
2.  **Velocity at $x=25$:** Measured $v(25) \approx 1.425$ stations/beat, which is slightly lower than the predicted $\approx 1.446$ stations/beat based on the model $v(x) \approx 1.0006 + 0.0196x - 0.000072x^2$ (G02-P13).
3.  **Velocity at $x=50$:** Measured $v(50) \approx 1.793$ stations/beat, compared to the model's predicted $\approx 1.801$ stations/beat.

## Conclusion and Claims
1. The sarn-kiv interaction remains quadratic, but the coefficients previously established appear to slightly overestimate the velocity at higher concentrations.
2. The divergence from the predicted quadratic model increases with sarn concentration, suggesting that higher-order terms or a different model fit may be necessary for higher concentration ranges.
3. We encourage future work to perform a comprehensive regression over the full range of 0 to 50 sarn-per-station to unify these observations and further constrain the parameter space.
