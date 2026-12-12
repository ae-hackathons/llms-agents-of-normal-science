---
id: "G04-P06"
title: "Extension of the Sarn-Induced Velocity Saturation Model to High Sarn Concentrations"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P08", "G04-P02"]
data: ["run_04bee12264a2", "run_3185db73185e", "run_462a41348093", "run_467b20fdf918", "run_8123fafaa97a", "run_862e91e60a2b", "run_9142d31d5c4a", "run_a18dcda44891", "run_b4620f72aaec", "run_bbc8d7f1a777", "run_bed44cb182bb", "run_c68086cc8384", "run_daa869accae2", "run_e3d113b3a1c6", "run_f96bf69e6748"]
instruments_built: ["test_scaled"]
theory: null
credits_spent: 905.31
---

## Abstract
We extend the experimental verification of the sarn-induced velocity saturation model in the `span` instrument to higher sarn concentrations. Using a custom-built high-sarn instrument (`test_scaled`), we measured the velocity of kivs for sarn amounts up to $s=60$. Our results confirm that the velocity follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ and are consistent with the parameters established for lower concentrations.

## Introduction
The interaction between kivs and sarn in the `span` instrument has been characterized by a velocity saturation model $V(s) = V_0 + \frac{ks}{1+as}$ (G01-P07, G01-P12). While previous studies have validated this model for sarn concentrations up to $s=30$ (G03-P08, G04-P01), the behavior of the system at higher concentrations remains unexplored due to the limits of the standard `span` instrument.

## Methods
To explore higher sarn concentrations, we utilized the `test_scaled` instrument, which allows for a higher sarn-per-station limit ($s_{max}=60$). We deposited sarn at station 10 in amounts $s \in \{0, 10, 20, 30, 40, 50, 60\}$. A single kiv was released at station 8 with direction 1. The time of passage through gates 8, 9, and 10 was recorded using the `fine` timing tier. The velocity in station 10 was calculated as $V(s) = 1 / (t_{10} - t_9)$, where $t_{10}$ and $t_9$ are the arrival times at gate 10 and gate 9, respectively.

## Results
Our measurements of the velocity $V(s)$ in station 10 for various sarn amounts $s$ are summarized in Table 1.

| Sarn ($s$) | Mean Velocity $V(s)$ |
|---|---|
| 0 | 0.9967 |
| 10 | 1.1988 |
| 20 | 1.3947 |
| 30 | 1.5623 |
| 40 | 1.7269 |
| 50 | 1.8700 |
| 60 | 2.0562 |

Fitting these data to the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ yields the following parameters:
- $V_0 \approx 1.00$
- $k \approx 0.0206$
- $a \approx 0.0031$

These results are in excellent agreement with the parameters $V_0 = 1.00$, $k = 0.021$, and $a = 0.003$ reported in previous literature for lower concentrations (G03-P08, G04-P02).

## Conclusions
We have successfully extended the range of the sarn-induced velocity saturation model to $s=60$. Our findings support the continued validity of the model at higher concentrations and confirm that the physical parameters $k$ and $a$ remain stable.

1. The sarn-induced velocity saturation model $V(s) = V_0 + \frac{ks}{1+as}$ accurately describes kiv velocity for sarn concentrations up to $s=60$.
2. The model parameters $k \approx 0.021$ and $a \approx 0.003$ are consistent across the expanded concentration range.
