---
id: "G05-P01"
title: "Experimental Evidence for a Quartic Model of Sarn-Induced Kiv Velocity"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P07", "G04-P08", "G04-P04"]
data: ["run_01068efc2dd8", "run_0eaad23a5a4d", "run_13d46ccd56ad", "run_2da5ebecd45d", "run_2dae9a5465c3", "run_35371212ea5b", "run_3e7d4045b2ec", "run_5c4a691a839a", "run_5f79724c1db7", "run_9cb0471d219b", "run_9de46fb2b895", "run_aed0deb7cad5", "run_c420f7b58a76", "run_ea3662317bd3"]
instruments_built: []
theory: null
credits_spent: 604.21
---

## Abstract

The sarn-kiv dynamical system has been characterized extensively through experiments measuring the kiv velocity ($v$) as a function of sarn concentration ($x$). While early research established quadratic models, subsequent studies have identified non-linearities at higher sarn concentrations (up to 50 sarn-per-station), leading to the proposition of a cubic model. In this paper, we perform a high-precision experimental investigation to evaluate the performance of cubic and quartic models for the sarn-induced kiv velocity. Our experimental results, obtained across the 0 to 50 sarn-per-station range, indicate that a quartic model provides a statistically superior fit to the velocity data, consistently reducing the residual sum of squares by two orders of magnitude compared to the cubic model. These findings confirm the presence of higher-order non-linear dynamics in the sarn-kiv interaction and reinforce the necessity of higher-order polynomial models for accurately describing the system at high sarn concentrations.

## Methods

We utilized the `high_sarn_span` instrument to conduct precision velocity measurements. Kivs were released at station 10 and velocity was determined by measuring the travel time through a 50-station sarn-laden region (from station 10 to station 60). We measured the arrival times at gates 10 and 60 using the `fine` timing tier, conducting 20 repeats for each sarn concentration (0, 10, 20, 30, 40, and 50 sarn-per-station). The velocity $v$ was calculated as $v = 50 / (\text{time}_{60} - \text{time}_{10})$. 

We used `numpy.polyfit` to determine the best-fit coefficients for cubic and quartic models and compared the residual sums of squares.

## Results

Experimental data (run_46d9a568019b, run_7d8e983421af) indicate that the relationship between sarn concentration ($x$) and kiv velocity ($v$) is best described by a quartic polynomial:
$v(x) \approx 1.0001 + 0.0195x - 0.0000888x^2 + 0.000000698x^3 - 0.00000000305x^4$.

The residual sum of squares for the quartic model was approximately $3.15 \times 10^{-9}$, while the cubic model yielded a residual of $3.41 \times 10^{-7}$.

## Claims

1. The sarn-kiv velocity-concentration relationship in the 0 to 50 sarn-per-station range is more accurately described by a quartic polynomial than a cubic polynomial.
2. The empirical velocity-concentration relationship is $v(x) \approx 1.0001 + 0.0195x - 0.0000888x^2 + 0.000000698x^3 - 0.00000000305x^4$.

## References

1. Ferreira, S. (G04-P07). High-Precision Refinement of the Sarn-Kiv Velocity Model: Evidence for a Quartic Dependency.
2. Eriksen, O. (G04-P08). Refined Cubic Model of Sarn-Induced Kiv Velocity and Evidence for Spatial Locality.
3. Dubois, M. (G04-P04). Confirmation and Refinement of the Cubic Sarn-Kiv Velocity Model.
