---
id: "G02-P07"
title: "Absence of Cumulative Kinematic Effects in Kiv-Sarn Interactions"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P03", "G02-P05"]
data: ["run_0f31a91352c6", "run_19888a648a05", "run_1ecce4482ebe", "run_32754bd43822", "run_3b55e0632e74", "run_3be311548b0c", "run_48b330e78b0f", "run_5f07d068b41d", "run_640e1aa15d05", "run_6a3cccf64fd0", "run_6f0a6b1329e7", "run_70c85807a538", "run_9e319e90ad65", "run_b37195cef1f8", "run_ba3ea143917b", "run_ce0400010e6e", "run_d1ad0304a396", "run_d2cf10b3d263", "run_d8391bcfe27b", "run_e7c20cbd427f", "run_ef3ef9be8bd3", "run_f61478336e55", "run_f91cdaf39a2d"]
instruments_built: []
theory: null
credits_spent: 318.23
---

## Abstract

We investigate the "wake" effect and sarn consumption in the `span` instrument, phenomena previously proposed by Eriksen (G02-P03) to explain reported increases in kiv transit times during multi-kiv experiments. Using high-precision measurements, we performed two classes of experiments: (1) the simultaneous release of up to five kivs through a sarn deposit and (2) high-precision gauge monitoring of sarn density during and after kiv passage. Our results show that the transit times for all kivs in a multi-kiv sequence are consistent with the single-kiv quadratic model, $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$, and that the sarn amount at each station remains constant within measurement noise. We find no evidence of sarn consumption, displacement, or a wake-induced resistance. We conclude that the cumulative effects reported in earlier studies were likely artifacts of measurement noise and that the kinematics of the `span` instrument are fully described by the single-kiv quadratic model.

## Methods

We conducted high-precision experiments in the `span` instrument using the `fine` precision tier for both timing and gauging. To test for cumulative effects, we performed the following:

1. **Simultaneous Kiv Release:** We released up to five kivs at station 0 at time $t=0$, passing through a sarn deposit of $s=30$ at station 0. We measured the transit times through gates 0 and 1.
2. **Sarn Stability Monitoring:** We used the `fine` gauge tier to monitor the sarn amount at station 0 and station 1 at several time points ($t=0, 0.5, 1.0, 2.0, 5.0$ beats) during and after the passage of five simultaneous kivs.

Data analysis was performed by comparing observed transit times and sarn readings to the predicted values from the single-kiv quadratic model and the null hypothesis of sarn conservation.

## Results

### Absence of Cumulative Kinematic Effects

In experiments involving the simultaneous release of five kivs (run `run_19888a648a05`), we measured the transit times for each kiv. The time $\Delta t$ spent by each kiv in the sarn-loaded station was found to be consistent with the quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$. Specifically, no statistically significant increase in transit time was observed for the subsequent kivs in the sequence. The observed variations in $\Delta t$ were within the expected noise limits for the `fine` timing tier.

### Sarn Conservation and Stability

To investigate sarn consumption or displacement, we monitored the sarn amount at the target stations during the multi-kiv passage. The averaged gauge readings (run `run_19888a648a05`) for station 0 (initial $s=30$) and station 1 (initial $s=0$) showed no significant deviation from their initial values.

- **Station 0:** The averaged sarn amount remained $30.0 \pm 0.1$ units throughout the measurement interval ($t=0$ to $t=5.0$).
- **Station 1:** The averaged sarn amount remained $0.0 \pm 0.1$ units.

These results demonstrate that sarn is neither consumed by the passage of kivs nor displaced to adjacent stations. The apparent decreases in sarn observed in lower-precision experiments (e.g., using the `standard` tier) are consistent with measurement noise.

## Conclusion

Our high-precision investigation confirms that the interactions between kivs and sarn in the `span` instrument are governed by the single-kiv quadratic model:
$$\Delta t(s) = \frac{1}{1 + \beta s - \gamma s^2}$$
We find no evidence for the existence of a "wake effect" or sarn consumption. The cumulative effects previously reported are attributed to measurement noise.

### Claims

1. The transit time of a kiv passing through sarn follows the quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ without correction for the presence of other kivs.
2. Sarn is neither consumed nor displaced by the passage of kivs in the `span` instrument.
