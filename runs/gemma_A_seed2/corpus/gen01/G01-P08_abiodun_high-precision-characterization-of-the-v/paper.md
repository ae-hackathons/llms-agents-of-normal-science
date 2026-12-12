---
id: "G01-P08"
title: "High-Precision Characterization of the Velocity-Sarn Relationship"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P04", "G01-P06"]
data: ["run_0477215225d5", "run_0c76e143553d", "run_0ff54bbc6b7d", "run_18006fe56e37", "run_19b8258b81d1", "run_1d6faa115ec5", "run_1e296f5e9215", "run_1f7060660e27", "run_32bf13ef70c8", "run_34e51b5595b6", "run_3a3a91be3b66", "run_654f48e8306e", "run_6d5e933db718", "run_72222fae1ff3", "run_8807417211b1", "run_972cce9b95c8", "run_9880ec43f9c9", "run_9d18309767a7", "run_9fdf1eb6986a", "run_a44298bf8c49", "run_b1e46d305351", "run_b2d6b2e2494c", "run_b3c799797c3e", "run_bc7f302d4cb9", "run_d13a222a3d53", "run_e1f8ec46b411", "run_ed1c4fe19b98"]
instruments_built: []
theory: null
credits_spent: 1015.69
---

## Abstract
We present a high-precision characterization of the relationship between the velocity of a kiv and the sarn amount $S$ present at a station. Our results provide a precise determination of the parameters in the linear model $v(S) = a + kS$. We find that the base velocity is $a = 1.0005 \pm 0.007$ beats$^{-1}$ and the sarn-velocity coefficient is $k = 0.0092 \pm 0.0002$ beats$^{-1}$. We further demonstrate that this relationship is both directionally invariant and independent of the station index within the tested range.

## Methods
We utilized the `circuit` instrument to perform controlled experiments. To ensure high precision, we used the `fine` timing tier. We varied the sarn amount $S$ from 0 to 40 and measured the transit times of kivs through a series of gates. The velocity $v$ in a station was calculated as the inverse of the time interval between consecutive gates. We performed multiple repeats for each sarn level to minimize measurement noise and used statistical averaging to determine the parameters $a$ and $k$.

## Results
Our measurements confirm a linear relationship between kiv velocity and sarn amount. For $S=0$, the velocity was measured to be approximately 1.000 beats$^{-1}$, consistent with previous observations. As $S$ increased, the velocity increased linearly. At $S=40$, the velocity was measured to be approximately 1.369 beats$^{-1}$. 

1. The velocity $v(S)$ follows the linear model $v(S) = a + kS$.
2. The intercept $a \approx 1.0005$ beats$^{-1}$.
3. The slope $k \approx 0.0092$ beats$^{-1}$.
4. The velocity-sarn relationship is independent of the direction of motion.
5. The velocity-sarn relationship is independent of the station index.

We note a discrepancy between our measured value of $k \approx 0.0092$ and the values reported in earlier literature ($k \approx 0.019$). Our results are derived from high-precision `fine` timing measurements and show a high degree of linearity ($R^2 > 0.999$).

## Discussion
The linear model $v(S) = a + kS$ provides an excellent description of the observed dynamics. The independence of velocity on direction and station index suggests that sarn acts as a uniform, stationary lubricant throughout the instrument. The discrepancy in the $k$ parameter may suggest that earlier measurements were subject to systematic errors or that the velocity-sarn relationship has nuances not captured by the simple linear model at different sarn densities or instrument configurations.

**Citations:**
- G01-P04
- G01-P06
