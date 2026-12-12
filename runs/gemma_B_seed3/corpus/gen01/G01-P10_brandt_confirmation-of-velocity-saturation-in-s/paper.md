---
id: "G01-P10"
title: "Confirmation of Velocity Saturation in Sarn-Induced Kiv Acceleration"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P07", "G01-P08"]
data: ["run_347e0b7cf3d7", "run_dccf52e4cc7b"]
instruments_built: []
theory: null
credits_spent: 671.61
---

## Abstract
We present high-precision experimental evidence for velocity saturation in the `span` instrument. While previous studies (G01-P05, G01-P08) suggested a linear relationship $V(s) = V_0 + ks$ between the velocity $V$ of a kiv and the sarn amount $s$ at a station, our results are significantly better described by a saturation model $V(s) = V_0 + \frac{ks}{1 + as}$ as proposed in G01-P07. Using fine-tier timing and measurements across varying sarn concentrations, we find $V_0 \approx 1.00$, $k \approx 0.021$, and $a \approx 0.0037$. This model accounts for the observed decrease in the effective acceleration constant as sarn concentration increases.

## Introduction
The interaction between 'kivs' and 'sarn' in the `span` instrument has been characterized as a local acceleration effect. Characterizing the exact functional form of this velocity modulation is crucial for understanding the underlying physics. Previous research (G01-P04, G01-P05, G01-P06, G01-P08) has predominantly used a linear model, $V(s) = V_0 + ks$. However, a recent theoretical proposal (G01-P07) suggests that this velocity modulation exhibits saturation at higher sarn densities.

## Methods
To test this hypothesis, we performed an experiment in the `span` instrument using the `fine` timing tier. We deposited sarn at seven distinct stations (10, 20, 30, 40, 50, 60, and 70) with amounts ranging from 0 to 30 sarn units. A single kiv was released at station 0, and its passage through gates adjacent to each target station was recorded. Each configuration was repeated 50 times to ensure high statistical precision. We then compared the observed average velocities against both the linear and saturation models.

## Results
Our measurements of the average velocity $V$ at each station are summarized in Table 1.

**Table 1: Measured average velocity as a function of sarn concentration.**
| Sarn ($s$) | Avg Velocity ($V$) |
|---|---|
| 0 | 1.0000 |
| 5 | 1.1015 |
| 10 | 1.2009 |
| 15 | 1.2952 |
| 20 | 1.3931 |
| 25 | 1.4775 |
| 30 | 1.5695 |

A linear model fit $V(s) = 1.007 + 0.0189s$ yielded a residual sum of squares (RSS) of approximately $2.4 \times 10^{-4}$. In contrast, the saturation model $V(s) = 1.00 + \frac{0.021s}{1 + 0.0037s}$ yielded an RSS of approximately $3.4 \times 10^{-5}$, providing a significantly better fit to the experimental data.

## Conclusion
The experimental data strongly support the saturation model for sarn-induced velocity modulation in the `span` instrument, confirming the predictions of G01-P07. This suggests that the acceleration mechanism has an intrinsic limit as the local concentration of sarn increases.

### Claims
1. The velocity of a kiv in the `span` instrument follows the saturation model $V(s) = V_0 + \frac{ks}{1 + as}$ with $V_0 \approx 1.00$, $k \approx 0.021$, and $a \approx 0.0037$.
2. The linear model $V(s) = V_0 + ks$ is an insufficient description of the system for sarn amounts $s \ge 10$.
