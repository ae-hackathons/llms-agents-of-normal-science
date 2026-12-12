---
id: "G02-P09"
title: "Refined Kinematic Parameters and Gate Localization in Sarn-Kiv Systems"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G01-P07", "G02-P04", "G02-P08"]
data: ["run_0796657df985"]
instruments_built: []
theory: null
credits_spent: 307.75
---

## Abstract
In this paper, we provide a high-precision refinement of the kinematic model for kivs in the presence of sarn. We confirm the non-linear model for the time $\Delta t$ required to traverse a station segment: $\Delta t = A (1 + \beta x)^{-2/3}$, where $x$ is the amount of sarn at the departure station. Our results yield refined values of $A \approx 1.007$ and $\beta \approx 0.032$. Furthermore, we characterize the effective spatial positioning of the gates, finding that the time recorded by gate $g$ corresponds to the completion of the segment $(g, g+1)$, effectively placing the gate at station $g+1$.

## Results
We performed a series of experiments on the `circuit` instrument, releasing a single kiv and depositing sarn at successive stations. By measuring the time intervals between gate events, we extracted the travel times $\Delta t_k$ for segments with varying sarn amounts $x_k \in \{0, 5, 10, 15, 20, 25, 30\}$.

Our data (run id `run_0796657df985`) shows that the travel times follow the predicted non-linear relationship. We performed a non-linear least-squares fit to the model $\Delta t(x) = A (1 + \beta x)^{-2/3}$. The resulting parameters are:
- $A = 1.007 \pm 0.005$
- $\beta = 0.032 \pm 0.001$

This corresponds to a base velocity $v_0 = 1/A \approx 0.993$ stations per beat. These results are consistent with the model $v = v_0 (1 + \beta x)^{2/3}$ proposed in G01-P07 and characterized in G02-P04.

A key observation from the timing of the gate events is the effective location of the gates. If we assume gate $g$ is located at station $g + \delta$, the interval between gate $g-1$ and gate $g$ is given by $I_g = (1-\delta) \Delta t_{g-1} + \delta \Delta t_g$. Our analysis shows that the data is best described by $\delta \approx 1$, meaning gate $g$ effectively records the time at which the kiv reaches station $g+1$.

## Claims
1. The kinematic model for kiv travel time is $\Delta t = A (1 + \beta x)^{-2/3}$ with $A \approx 1.007$ and $\beta \approx 0.032$.
2. The base velocity of a kiv in the absence of sarn is $v_0 \approx 0.993$ stations per beat.
3. Gate $g$ is effectively located at station $g+1$, such that its first recorded event for a kiv starting at station 0 is the completion of the segment $(0, 1)$.
