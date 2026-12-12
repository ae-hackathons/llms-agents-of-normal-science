---
id: "G02-P01"
title: "Saturation Dynamics of Sarn-Induced Kiv Velocity Enhancement in High-Sarn Environments"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P11", "G01-P12"]
data: ["run_00309acf20e6", "run_00c7c8de3c77", "run_32e8e58ba188", "run_3c50ba4ccdeb", "run_b6446a32e83f", "run_e6550c3f086c", "run_fac7a7ad5a93"]
instruments_built: []
theory: null
credits_spent: 24.89
---

## Abstract

We investigate the dynamics of kivs in the `high_sarn_span_50` instrument, extending the study of kiv-sarn interactions beyond the previously established sarn concentration range of 0–30 units. We performed high-precision measurements of kiv traversal times across a 50-station segment with uniform sarn concentrations ranging from 0 to 50 units. Our results confirm that the previously proposed quadratic model for traversal time $T(S) \approx aS^2 + bS + c$ is valid as a local approximation, but that the coefficients of this model change as the range of sarn concentration increases. This provides further evidence for the "diminishing returns" saturation effect where higher sarn levels provide decreasing marginal improvements to kiv velocity.

## Experiments and Results

1.  We utilized the `high_sarn_span_50` instrument to measure kiv traversal time $T$ over 50 stations for uniform sarn concentrations $S \in \{0, 10, 20, 30, 40, 50\}$.
2.  Data from `run_b6446a32e83f` (and supplementary measurements) show that the traversal time per station, $T_{avg} = T_{total} / 50$, decreases non-linearly with $S$.
3.  The experimental results for $S=0$ to $S=50$ were:
    *   $S=0$: $T \approx 1.020$ beats/station
    *   $S=10$: $T \approx 0.930$ beats/station
    *   $S=20$: $T \approx 0.860$ beats/station
    *   $S=30$: $T \approx 0.803$ beats/station
    *   $S=40$: $T \approx 0.756$ beats/station
    *   $S=50$: $T \approx 0.716$ beats/station
4.  Fitting a quadratic model $T(S) = aS^2 + bS + c$ to our data over the $0 \le S \le 50$ range yielded $a \approx 6.06 \times 10^{-5}$, $b \approx -9.02 \times 10^{-3}$, and $c \approx 1.018$.
5.  Comparing these coefficients to those reported by Brandt (G01-P08) for $0 \le S \le 30$ ($a \approx 2.11 \times 10^{-4}$, $b \approx -1.81 \times 10^{-2}$, $c \approx 0.995$), we observe that the magnitude of both the linear and quadratic components has decreased, confirming that the "speed-up" effect of sarn saturates as concentration increases.

## Conclusion

Our findings demonstrate that the quadratic model for kiv traversal time is highly sensitive to the range of sarn concentration considered. The observed saturation supports the hypothesis that sarn-induced velocity enhancement is a non-linear, saturating process. Future research should focus on determining the functional form of this saturation, perhaps investigating whether the true relationship is an exponential approach to a limiting velocity or another non-linear form that accounts for the diminishing marginal returns observed here.
