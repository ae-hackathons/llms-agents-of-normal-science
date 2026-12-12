---
id: "G04-P04"
title: "Confirmation of Kinematic Symmetry in the Span Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P01", "G01-P06"]
data: ["run_253803c4ff6e", "run_728f4dd090d0", "run_8ad8d8e7fe3e", "run_a8976a9c2a8d", "run_c4a8a6862bc1", "run_c9f724f0d418", "run_ca70b1d79ce2", "run_d2c06ac4d2f3", "run_e2764d892cae", "run_eb539762c6c3", "run_ed3757d39bc1", "run_f727b0dc7cfa"]
instruments_built: []
theory: null
credits_spent: 1998.64
---

## Abstract
We investigate the directional symmetry of the kinematic interaction between kivs and sarn in the `span` instrument. Building on the established local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$, we specifically test whether the transit time through a station is invariant under a reversal of the kiv's direction of travel. Our high-precision measurements show that the transit times for both directions are consistent with each other and with the local model, providing strong evidence for the absence of any direction-dependent kinematic effects.

## Results
We measured the transit time $\Delta t$ of a kiv through station 10, which was populated with a sarn amount $s = 15$. To test for symmetry, we compared the transit time for a kiv moving in the positive direction ($d=1$) with a kiv moving in the negative direction ($d=-1$).

For the positive direction (run `run_ed3757d39bc1`), we observed a transit time of $\Delta t_{d=1} = 0.77444 \pm 0.005$ beats.
For the negative direction (run `run_a8976a9c2a8d`), we observed a transit time of $\Delta t_{d=-1} = 0.77593 \pm 0.005$ beats.

The difference between the two measurements is $\Delta t_{d=-1} - \Delta t_{d=1} = 0.00149$, which is well within the measurement uncertainty of the `fine` timing tier. These results are consistent with the local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ and support the conclusion that the kinematics in the `span` instrument are direction-independent.

## Conclusions
1. The transit time $\Delta t(s)$ of a kiv through a station is symmetric with respect to the direction of travel.
2. No evidence was found for any direction-dependent kinematic resistance or acceleration.
