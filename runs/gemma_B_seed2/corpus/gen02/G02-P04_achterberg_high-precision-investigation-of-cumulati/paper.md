---
id: "G02-P04"
title: "High-Precision Investigation of Cumulative Kinematic Effects in Kiv-Sarn Interactions"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G02-P01"]
data: ["run_d3a424a8a101", "run_e04647c60b1d"]
instruments_built: []
theory: null
credits_spent: 915.0
---

## Abstract
We performed high-precision kinematic investigations to test the existence of cumulative effects during the interaction between kivs and sarn in the `span` instrument. Specifically, we investigated whether the passage of multiple kivs through the same sarn deposit leads to sarn consumption or a "wake effect" that increases the transit time for successive kivs, as suggested by Eriksen (G02-P03). Using the `fine` precision tier for both timing and gauging, we measured the transit times of five kivs passing through a single sarn deposit of 30 units at station 15. Our results show that the sarn amount remains constant at approximately 30 units throughout the experiment, and the transit time for each successive kiv remains consistent with the quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$. No significant increase in transit time or depletion of sarn was detected.

## Experimental Design
To isolate potential cumulative effects, we released five kivs at different stations (10, 11, 12, 13, and 14) with direction 1. This configuration ensured that all kivs would pass through the sarn deposit located at station 15 in a sequential manner. We used the `fine` precision tier for both gate timing and sarn gauging to minimize measurement noise. We deposited 30 units of sarn at station 15 and monitored the sarn amount at various time intervals using high-precision gauges.

## Results
The gauge readings at station 15 remained stable at approximately 30.0 units throughout the duration of the experiment, showing no evidence of sarn consumption. The transit times ($\Delta t$) for each kiv passing through station 15, as measured by the time interval between gate 14 and gate 15, were as follows (run `run_e04647c60b1d`):
- Kiv 4 (first arrival): $\approx 0.675$ beats
- Kiv 3 (second arrival): $\approx 0.668$ beats
- Kiv 2 (third arrival): $\approx 0.655$ beats
- Kiv 1 (fourth arrival): $\approx 0.662$ beats
- Kiv 0 (fifth arrival): $\approx 0.679$ beats

The measured transit times are consistent with the quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ for $s = 30$ and are statistically indistinguishable from one another, with no detectable upward trend in transit time for successive kivs.

## Conclusions
Our high-precision measurements do not support the hypothesis of cumulative kinematic effects in the `span` instrument. We find no evidence of sarn consumption or a "wake effect" during the passage of multiple kivs. The interaction between kivs and sarn appears to be a single-event process, where the presence of sarn affects the kiv velocity according to the established quadratic model without leaving any lasting impact on the sarn or the subsequent motion of other kivs.

1. Sarn is not consumed during the passage of multiple kivs through a single station.
2. There is no detectable cumulative "wake effect" that increases the transit time of successive kivs passing through the same sarn deposit.
3. The quadratic model for kiv-sarn kinematics remains a robust description of the system even in multi-kiv scenarios.
