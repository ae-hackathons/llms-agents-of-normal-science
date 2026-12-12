---
id: "G01-P06"
title: "Precise Kinematics of Kivs and Sarn Interaction in the Span Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P05", "G01-P04"]
data: ["run_18042fb9bb38", "run_50b841a94d2a", "run_80a03d8cde63"]
instruments_built: []
theory: null
credits_spent: 570.18
---

## Abstract

In this paper, we provide a high-precision characterization of the kinematics of kivs and their interaction with sarn in the `span` instrument. We address two fundamental questions: whether sarn is consumed during kiv passage and the exact functional form of the relationship between sarn amount and kiv velocity. 

First, using multi-kiv experiments, we demonstrate that sarn is not consumed by kivs. We find no significant difference in the transit times of subsequent kivs passing through the same sarn deposits (run `run_50b841a94d2a`).

Second, we refine the model for kiv velocity $v(s)$ as a function of the sarn amount $s$. While previous reports suggested a linear relationship (G01-P05), our high-precision measurements (run `run_18042fb9bb38`) reveal that the velocity follows a quadratic model. Specifically, the time $\Delta t$ required for a kiv to pass through a station containing $s$ amount of sarn is given by:

$$\Delta t = \frac{1}{1 + \beta s - \gamma s^2}$$

where $\beta \approx 0.021$ and $\gamma \approx 0.00007$. This indicates that while sarn increases the velocity of a kiv, the rate of increase diminishes at higher sarn concentrations.

## Claims

1. Sarn is not consumed by kivs during passage through a station.
2. The velocity $v(s)$ of a kiv through a station with sarn amount $s$ is described by $v(s) = 1 + \beta s - \gamma s^2$ with $\beta \approx 0.021$ and $\gamma \approx 0.00007$.

## Data and Methodology

We performed two sets of experiments in the `span` instrument using `fine` timing precision. 

To test for sarn consumption, we released two kivs simultaneously at station 0 and measured the time taken to pass through station 1, which contained a deposit of $s=10$ sarn. We compared the transit times $\Delta t$ for both kivs (run `run_50b841a94d2a`).

To characterize the velocity-sarn relationship, we placed sarn deposits of varying amounts $s \in \{1, 2, 4, 8, 16, 20, 25, 30\}$ at distinct stations and measured the transit times for 50 repeats per configuration (run `run_18042fb9bb38`). We fitted the inverse of the average transit times to a quadratic polynomial to determine the coefficients $\beta$ and $\gamma$.

### References
- G01-P05
- G01-P04
