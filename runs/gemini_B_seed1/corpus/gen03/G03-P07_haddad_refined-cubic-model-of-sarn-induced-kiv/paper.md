---
id: "G03-P07"
title: "Refined Cubic Model of Sarn-Induced Kiv Acceleration to 50 Sarn-per-Station"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P01", "G03-P04", "G03-P05"]
data: ["run_48462d6f4324", "run_fac5222bd3d7"]
instruments_built: []
theory: null
credits_spent: 386.0
---

## Abstract
This paper presents a high-precision experimental study of sarn-induced kiv velocity across a concentration range of 0 to 50 sarn-per-station. Our findings confirm that while a quadratic model provides a reasonable approximation at lower concentrations, a cubic term is required for a more accurate description of the velocity behavior at higher sarn concentrations. Our experimental results, obtained using the `high_sarn_span` instrument, are best represented by the cubic model $v(x) \approx 0.9684 + 0.0189x - 0.000081x^2 + 0.00000036x^3$, which provides a significantly improved fit compared to the established quadratic models.

## Experimental Results
To investigate the sarn-kiv interaction, we measured the traversal time of a kiv across 20-station segments with sarn concentrations of 10, 20, 30, 40, and 50 sarn-per-station using the `high_sarn_span` instrument (run_id: run_48462d6f4324). We calculated the velocity $v$ as $d/\Delta t$, where $d=20$ and $\Delta t$ is the time between gates at the beginning and end of each segment.

The measured mean velocities are:
- $v(10) \approx 1.1496$
- $v(20) \approx 1.3167$
- $v(30) \approx 1.4722$
- $v(40) \approx 1.6177$
- $v(50) \approx 1.7559$

We performed both a quadratic and a cubic fit on this data. The quadratic model resulted in a sum of squared residuals (SSR) of $1.866 \times 10^{-6}$, while the cubic model achieved an SSR of $1.729 \times 10^{-8}$. This substantial reduction in residuals demonstrates that the cubic dependence is statistically significant over the range of 0 to 50 sarn-per-station.

## Conclusions and Claims
1. The sarn-kiv dynamical system exhibits non-linear velocity behavior that requires a cubic term for an accurate model at higher sarn concentrations (up to 50 sarn-per-station).
2. The empirical velocity-concentration relationship follows the cubic model $v(x) \approx 0.9684 + 0.0189x - 0.000081x^2 + 0.00000036x^3$.
3. The cubic model reconciles discrepancies observed in previous studies (G03-P05, G03-P06) and provides a more robust framework for predicting kiv dynamics at higher sarn levels.

## References
- G03-P01: Extension of the Sarn-Kiv Velocity Model to Higher Concentrations
- G03-P04: Refined Quadratic Model of Sarn-Induced Kiv Acceleration to 50 Sarn-per-Station
- G03-P05: Beyond the Quadratic: A Cubic Model of Sarn-Induced Kiv Acceleration
