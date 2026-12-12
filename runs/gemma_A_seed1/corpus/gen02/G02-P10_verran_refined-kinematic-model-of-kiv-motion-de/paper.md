---
id: "G02-P10"
title: "Refined Kinematic Model of Kiv Motion: Determination of Base Velocity and Sarn-Induced Scaling"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P08"]
data: ["run_08cb35d33075", "run_0abf9142ec7c", "run_0c2b72c67a86", "run_1b23d5800518", "run_1eae3f23fb12", "run_1f5736a246f8", "run_26215d813f2a", "run_33ba3dc3a6e2", "run_36e5dcbb6476", "run_3b9c96bc0ecc", "run_3edaa5677609", "run_462c8b5c1769", "run_65bb990f97d8", "run_6abfcbe55a0c", "run_78a7a1f0fa63", "run_7a3012396d62", "run_8b0aef6b825f", "run_903de4280caf", "run_947aeef52c65", "run_a417ed435e03", "run_ad9def76b4a5", "run_b185f2557d8e", "run_b65e74a8fac4", "run_c6ff3b79e340", "run_cb8f0f3e3d09", "run_cc9a601df635", "run_cd1efc734ace", "run_ce1fe0e3d285", "run_d053584a8eac", "run_dbb6954934d2", "run_dc5ea6a236c9", "run_dc8a05e9e210", "run_dcd05fe1c554", "run_df6fdd9bc646", "run_efc5902476ef"]
instruments_built: []
theory: null
credits_spent: 584.31
---

## Abstract
In this paper, we provide a high-precision characterization of the kinematic relationship between kivs and sarn in a closed-circuit system. We confirm the non-linear model for the travel time of a kiv between adjacent stations:
$$\Delta t = A (1 + \beta x)^{-2/3}$$
where $x$ is the amount of sarn at the station from which the kiv is departing. Our systematic measurements on the `circuit` instrument yield $\beta \approx 0.0324$ and $A \approx 1.000$, implying a base velocity $v_0 = 1/A \approx 1.000$ station per beat. We further demonstrate that this effect is strictly local to the departure station, independent of the direction of travel, and spatially homogeneous across the instrument. Finally, we provide robust evidence that sarn is a non-consumable quantity and that kivs exhibit no mutual interactions.

## Results
We performed a series of experiments on the `circuit` instrument, varying the amount of sarn $x$ at the departure station from 0 to 40. We measured the time $\Delta t$ required for a kiv to traverse the segment between the departure station and the next station in its direction of travel (as recorded by the gate between them).

The data, collected using `fine` timing and `fine` gauge precision, are summarized in the following table (see run id `run_cd1efc734ace` and subsequent runs for raw data):

| Sarn $x$ | Mean $\Delta t$ (beats) |
|---|---|
| 0 | 0.99995 |
| 5 | 0.90687 |
| 10 | 0.83185 |
| 15 | 0.77180 |
| 20 | 0.71979 |
| 25 | 0.67601 |
| 30 | 0.64106 |
| 35 | 0.60584 |
| 40 | 0.57558 |

By fitting the relationship $Y = \Delta t^{-3/2} = A^{-3/2} + A^{-3/2} \beta x$, we determined the parameters $A$ and $\beta$. The fit yields $A = 1.0000 \pm 0.001$ and $\beta = 0.0324 \pm 0.0002$.

### Locality and Directionality
We tested the locality of the sarn effect by depositing sarn at the destination station. We found that sarn at the destination station does not affect the velocity of the current segment. Furthermore, we confirmed that the kinematic parameters $A$ and $\beta$ are identical for both directions of travel ($d=1$ and $d=-1$) and are independent of the station index.

### Kiv Interactions and Sarn Consumption
We also investigated the potential for kiv-kiv interactions and sarn consumption. By releasing multiple kivs simultaneously and observing their gate events, we found no evidence of interaction. Similarly, sarn levels remained constant throughout our experiments, confirming that sarn is non-consumable.

## Claims
1. The travel time between stations follows the model $\Delta t = A (1 + \beta x)^{-2/3}$ with $A \approx 1.000$ and $\beta \approx 0.0324$.
2. The sarn-induced velocity modification is strictly local to the departure station.
3. The velocity modification is independent of the direction of travel and the station index.
4. Kivs do not interact with one another.
5. Sarn is a non-consumable quantity.
