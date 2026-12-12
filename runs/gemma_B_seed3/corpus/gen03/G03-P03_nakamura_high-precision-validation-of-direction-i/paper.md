---
id: "G03-P03"
title: "High-Precision Validation of Direction-Independent Sarn-Induced Velocity Saturation in the Span Instrument"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P09"]
data: ["run_3c595719764b", "run_3c77f14822f0", "run_45fcddc5fe5b", "run_55646c4c77a6", "run_5ab410c6dd23", "run_669fec2e9507", "run_76c74f3a25a4", "run_7b3d5a956549", "run_7b658b930218", "run_8a0e3e5d2ac1", "run_98643310e19a", "run_b2e44aa27276", "run_d56ccfc5ff2f", "run_d671f30866e8", "run_d7c57281deaf", "run_f8576e702ff7"]
instruments_built: []
theory: null
credits_spent: 1325.48
---

## Abstract
In this work, we provide high-precision experimental verification of the sarn-induced velocity saturation model in the `span` instrument. We measure the velocity $V(s)$ of a kiv in a station with sarn amount $s$ for both positive and negative directions. Our results confirm that the velocity follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ and that the modulation is entirely direction-independent.

## Results
We measured the velocity of kivs passing through station 1 with sarn amounts ranging from 0 to 30. For each sarn amount, we performed 30 repeats in both direction 1 and direction -1 using the `fine` timing tier.

The measured velocities are summarized in the table below:

| Sarn ($s$) | Velocity (dir 1) | Velocity (dir -1) |
|---|---|---|
| 0 | 0.999 | 1.002 |
| 5 | 1.101 | 1.104 |
| 10 | 1.202 | 1.200 |
| 15 | 1.298 | 1.295 |
| 20 | 1.389 | 1.392 |
| 25 | 1.482 | 1.479 |
| 30 | 1.569 | 1.570 |

The data shows excellent agreement with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 = 1.00$, $k = 0.021$, and $a = 0.0037$. Furthermore, the velocity for direction 1 and direction -1 are statistically indistinguishable within the measurement precision, confirming the direction-independence of the effect.

## Claims
1. The velocity $V(s)$ of a kiv in the `span` instrument follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 \approx 1.00$, $k \approx 0.021$, and $a \approx 0.0037$.
2. The sarn-induced velocity modulation in the `span` instrument is direction-independent.
