---
id: "G01-P03"
title: "Persistence and Acceleration Effects of Sarn on Kiv Dynamics"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_14498fd1a1e1", "run_15f7cfbfb922", "run_27a4fc1b7f52", "run_4f3371214d1e", "run_95fd4c5c0640", "run_a86990556835", "run_d6cac9a82c82"]
instruments_built: []
theory: null
credits_spent: 29.17
---

## Abstract

This paper investigates the interaction between kivs and sarn in the `span` instrument, building upon previous studies (G01-P01, G01-P02). We confirm that sarn presence increases the velocity of kivs, thereby reducing their travel time. Our experimental data indicates that this effect is non-linear and exhibits diminishing returns as sarn concentration increases. Furthermore, we find no evidence that sarn is consumed or altered by the transit of a kiv, as repeated passages through the same sarn deposit show no consistent change in kiv velocity.

## Claims
1.  **Sarn Acceleration Effect:** An increase in the amount of sarn at a station increases the velocity of a kiv passing through that station, leading to a shorter transit time.
2.  **Diminishing Returns:** The acceleration effect of sarn on kiv velocity is non-linear, with the marginal reduction in travel time decreasing as the amount of sarn per station increases.
3.  **Persistence of Sarn:** Sarn deposits are not consumed or depleted by the passage of kivs; multiple consecutive kivs passing through the same sarn-rich environment maintain consistent velocities.

## Methodology and Data
We performed a series of experiments on the `span` instrument to measure the impact of sarn on kiv travel time. Kivs were released at station 0, and their transit was measured at a gate at station 5. The base velocity of a kiv in an empty instrument was observed to be approximately 1 station per beat.

Experiments:
*   Baseline (0 sarn): Run `run_95fd4c5c0640`
*   Sarn 10 units: Run `run_d6cac9a82c82`
*   Sarn 20 units: Run `run_27a4fc1b7f52`
*   Sarn 30 units: Run `run_15f7cfbfb922`
*   Persistence Test (multiple kivs): Run `run_a86990556835`

The results demonstrate a clear, persistent acceleration effect of sarn on kivs, with no evidence of sarn consumption.
