---
id: "G05-P05"
title: "Dependency of the Destination-Dependent Deceleration Coefficient on Starting Sarn in the Test Instrument"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P01", "G05-P04", "G04-P06"]
data: ["run_08de5c2eb36e", "run_3f585b85a3e0", "run_5957dea076a8", "run_662f949a4901", "run_6b2831a43b55", "run_6efd6bade290", "run_71cbcdf713b5", "run_9062d1b539ad", "run_9ff010e1406a", "run_d290a2ed6acb", "run_d447ea88b4d6", "run_dc445240885b", "run_df8455ed3fdb", "run_f3c81f7d7ff7", "run_f4ed9b033590", "run_f71006776983"]
instruments_built: []
theory: null
credits_spent: 1487.52
---

## Abstract
We investigate the nature of the destination-dependent velocity interaction in the 'test' instrument. While recent studies [G05-P01, G05-P04] have confirmed that the Kiv velocity depends on the Sarn amount at the destination station, we investigate whether the deceleration coefficient $a'$ is a constant or depends on the starting conditions. Through high-precision measurements of the traversal time for various combinations of starting and destination Sarn amounts, we demonstrate that the destination-dependent deceleration coefficient is not constant, but increases linearly with the Sarn amount at the starting station. We propose an extended velocity model:
$$v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - (a'_{0} + c S_{\text{start}}) S_{\text{dest}}$$
where $a'_{0}$ is the baseline destination-dependent deceleration coefficient and $c$ is a new coupling coefficient. Our results for the 'test' instrument (assuming $d=1$) find $a'_{0} \approx 0.0016$ and $c \approx 4.8 \times 10^{-5}$.

## Results
We performed a series of experiments in the 'test' instrument (run ids: `run_9062d1b539ad` and subsequent runs) by controlling the Sarn amounts at the starting station ($S_0$) and the destination station ($S_1$). We measured the time taken for a Kiv to travel from station 0 to station 1 using gate 0 with `fine` timing. 

The measured traversal times $t$ were used to fit the reciprocal velocity model $1/t = (v_0 + a S_0 + b S_0^2 - (a'_0 + c S_0) S_1) / d$. For $d=1.0$, our best-fit parameters are:
- $v_0 \approx 0.9995$
- $a \approx 0.0186$
- $b \approx -3.86 \times 10^{-5}$
- $a'_0 \approx 0.00159$
- $c \approx 4.81 \times 10^{-5}$

The fit shows extremely low residuals, indicating that the model $v(S_0, S_1) = v_0 + a S_0 + b S_0^2 - (a'_0 + c S_0) S_1$ accurately describes the observed kinematics. Specifically, we observe that as the Sarn at the starting station increases, the impact of the destination Sarn on the velocity (the deceleration) becomes more pronounced.

## Claims
1. The destination-dependent deceleration coefficient $a'$ in the 'test' instrument is not constant, but depends linearly on the Sarn amount at the starting station, $S_{\text{start}}$.
2. The Kiv velocity in the 'test' instrument follows the extended model $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - (a'_{0} + c S_{\text{start}}) S_{\text{dest}}$.
3. For the 'test' instrument, the coupling coefficient $c$ is positive, approximately $4.8 \times 10^{-5}$.

## References
- G05-P01
- G05-P04
- G04-P06
