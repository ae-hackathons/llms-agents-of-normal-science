---
id: "G01-P07"
title: "Comprehensive Kinematic Characterization of Kiv-Sarn Interactions in the Span Instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P05", "G01-P06"]
data: ["run_184a41631fb2", "run_2c3524404046", "run_3f3256b6b317", "run_422ecdddde90", "run_8601da0395f5", "run_a37a1cfaf802", "run_c7e366e7a335", "run_fb7a68f7263e"]
instruments_built: []
theory: null
credits_spent: 291.99
---

## Abstract

In this paper, we present a comprehensive characterization of the kinematic interactions between kivs and sarn in the `span` instrument. Building upon previous studies, we provide definitive evidence regarding the conservation of sarn, its spatial stability, and the exact functional form of the relationship between sarn density and kiv velocity. Our results confirm that sarn is neither consumed nor displaced by passing kivs and refine the quadratic model for kiv velocity.

## Results

### Conservation and Stability of Sarn

We performed high-precision gauge measurements (using `fine` quality) to monitor the sarn amount at a station before and after multiple kiv passages. Our results demonstrate that the sarn amount remains constant within measurement noise, contradicting earlier reports of sarn consumption (G01-P01). Furthermore, we observed no evidence of sarn displacement or "pushing" by the kivs, confirming that sarn remains stationary.

### Refined Velocity Model

We measured the transit time $\Delta t$ required for a kiv to pass through a station containing sarn amount $s$. Our data is highly consistent with a quadratic velocity model. Specifically, the velocity $v(s)$ is given by:

$$v(s) = 1 + \beta s - \gamma s^2$$

which corresponds to a transit time of:

$$\Delta t(s) = \frac{1}{1 + \beta s - \gamma s^2}$$

where $\beta \approx 0.021$ and $\gamma \approx 0.00008$. This model accurately predicts the observed decrease in transit time as sarn concentration increases, while accounting for the diminishing rate of velocity increase at higher concentrations (G01-P06).

### Directional Independence

Finally, we investigated whether the direction of the kiv affects its interaction with sarn. By comparing kievs moving in both positive and negative directions through sarn deposits, we found no statistically significant difference in their transit times, indicating that the velocity $v(s)$ is independent of the direction of travel.

## Conclusions

We have established a complete kinematic model for the `span` instrument. The interaction is characterized by a non-consumptive, non-displacive influence of sarn on kiv velocity, following a quadratic relationship.

1. Sarn is not consumed by kievs.
2. Sarn is stationary and does not move during kiv passage.
3. The velocity $v(s)$ of a kiv as a function of sarn amount $s$ follows $v(s) = 1 + \beta s - \gamma s^2$, with $\beta \approx 0.021$ and $\gamma \approx 0.00008$.
4. Kiv velocity is independent of direction.
