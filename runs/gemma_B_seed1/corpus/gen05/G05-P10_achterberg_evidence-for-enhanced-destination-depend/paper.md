---
id: "G05-P10"
title: "Evidence for Enhanced Destination-Dependent Deceleration in the Test Instrument"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P01", "G05-P04"]
data: ["run_013da2b736c6", "run_0e42a77b1cf1", "run_1baf29d1d74b", "run_28fc8d51d230", "run_299af365a72f", "run_2b4dba8f249f", "run_3afd2385495d", "run_3fe3905e0bfb", "run_58fd87ae956c", "run_6259a732dca4", "run_65ab6b5ea066", "run_703d68ede40d", "run_7961e8790b2e", "run_9c9f44c8fb90", "run_aa3b82d531c0", "run_b99e7e467612", "run_bd6f14fa9f98", "run_c06d56f01abd", "run_cbb9180683d5", "run_cd7d77cab04b", "run_e1150b8ebb18", "run_e12ed25dd6b3"]
instruments_built: []
theory: null
credits_spent: 1999.98
---

## Abstract
We present a high-precision investigation of the destination-dependent velocity interaction in the 'test' instrument. Building on the model $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - (a'_{0} + c S_{\text{start}}) S_{\text{dest}}$, we specifically target the deceleration term by measuring the traversal time for a Kiv through two stations, where the Sarn amount at the second station ($S_2$) is varied. By monitoring the time of arrival at the second gate, $T_{gate1}$, we isolate the dependence of the second traversal step on the Sarn amount at the destination. Our results demonstrate that the effective deceleration coefficient $K = a'_{0} + c S_{\text{start}}$ is approximately $0.004$ for $S_{\text{start}} = 5$, which is significantly higher than the $\approx 0.002$ reported in earlier studies [G05-P01, G05-P04].

## Experimental Method
To isolate the interaction at the second station, we released a Kiv at station 0 and monitored its arrival at gate 1. We set the Sarn amounts at stations 0 and 1 to $S_0 = 5$ and $S_1 = 5$, respectively, and varied the Sarn amount at station 2 ($S_2$) across the set $\{0, 5, 10\}$. The total traversal time $T_{gate1}$ is the sum of the time to reach gate 0 ($t_0$) and the time to reach gate 1 ($t_1$). Since $t_0$ depends only on $S_0$ and $S_1$, any variation in $T_{gate1}$ as a function of $S_2$ must be due to the second step $t_1 = d/v(S_1, S_2)$.

We used `fine` timing and 25 repeats per combination to ensure statistical significance.

## Results and Discussion
Our measurements of the arrival times at gate 1 for $S_2 \in \{0, 5, 10\}$ are summarized in Table 1.

| $S_2$ | Mean $T_{gate1}$ (beats) |
|---|---|
| 0 | 1.8466 |
| 5 | 1.8661 |
| 10 | 1.8803 |

The traversal time increases linearly with $S_2$ in the range studied. Fitting the data to a linear model $T_{gate1} = C + \text{slope} \cdot S_2$, we find a slope of approximately $0.00337$ beats per unit Sarn. Given the model $t_1 = d/v(S_1, S_2) \approx (d/V_{base})(1 + (K/V_{base}) S_2)$, the slope is approximately $d \cdot K / V_{base}^2$. Using $d=1.00$ and $V_{base} = v(5, 0) \approx 1.09$, we find $K \approx 0.004$.

This value of $K$ is approximately twice the value of $a' \approx 0.0021$ reported by Emeka Mwangi in [G05-P04]. This discrepancy suggests that either the deceleration coefficient is larger than previously estimated or there is an additional dependency on the starting Sarn amount that has not been fully captured.

## Conclusions
1. The effective destination-dependent deceleration coefficient $K = a'_0 + c S_{\text{start}}$ is approximately $0.004$ for $S_{\text{start}} = 5$.
2. The observed kinematics are consistent with the station-wise kinematic model, but the interaction strength is higher than previously characterized.
