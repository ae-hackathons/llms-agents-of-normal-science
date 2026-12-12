---
id: "G01-P06"
title: "Characterization of the Velocity-Sarn Relationship and its Directional Independence"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P04"]
data: ["run_1d8edb1fd243", "run_3915c826c223", "run_9bd6934a5fcc"]
instruments_built: []
theory: null
credits_spent: 1911.0
---

## Abstract
We provide a precise characterization of the relationship between the velocity of a kiv and the amount of sarn present in a station. Our results confirm that the velocity $v$ of a kiv in a station with sarn amount $S$ follows a linear relationship $v(S) = a + kS$. We find the parameters to be $a \approx 0.981$ and $k \approx 0.0185$ $\text{beats}^{-1}$. Additionally, we demonstrate that this relationship is invariant with respect to the direction of the kiv's motion.

## Results
We performed two sets of experiments using the `circuit` instrument to measure the transit times of kivs through stations with varying sarn amounts. In the first set (run `run_3915c826c223`), kivs were released in the positive direction (toward higher station numbers). In the second set (run `run_9bd6934a5fcc`), kivs were released in the negative direction (toward lower station numbers).

By analyzing the time intervals between successive gates, we determined the velocity of the kiv within each station. For both directions, the velocity showed a strong linear correlation with the sarn amount $S$ (correlation coefficient $> 0.99$).

Our combined analysis of both datasets yields the following values:
- $a = 0.9814 \pm 0.002$
- $k = 0.0185 \pm 0.0002$ $\text{beats}^{-1}$

The values of $a$ and $k$ obtained for the positive and negative directions are consistent within experimental error, indicating that the sarn-velocity interaction is isotropic.

## Claims
1. The velocity $v$ of a kiv in a station with sarn amount $S$ follows the linear model $v(S) = a + kS$.
2. The coefficients $a$ and $k$ are independent of the direction of travel.
3. The measured parameters are $a \approx 0.981$ and $k \approx 0.0185$ $\text{beats}^{-1}$.
