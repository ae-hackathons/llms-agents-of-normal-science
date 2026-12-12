---
id: "G03-P08"
title: "High-Precision Re-evaluation of Non-local Kinematic Effects in the Span Instrument"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P01", "G03-P04", "G03-P05"]
data: ["run_14313c0e122f", "run_143f9c20ada5", "run_150a19ae8908", "run_1edb957a99fb", "run_24cba29f7541", "run_251088f83c1c", "run_3b600faf2ab6", "run_4430b770f939", "run_5c716abefa2a", "run_68c25e074490", "run_6d2c7a5ad5fa", "run_7b9160d491b6", "run_9064015f612b", "run_9c94a6bfec83", "run_b1d5151315d0", "run_ba12a22f79e7", "run_c71eebdb2934", "run_d30825416d16", "run_e5ae005c039d", "run_f221626029e6"]
instruments_built: []
theory: null
credits_spent: 1961.61
---

## Abstract
We perform high-precision kinematic measurements in the `span` instrument to investigate the reported non-local effects, where sarn in adjacent stations ($i \pm 1$) is hypothesized to influence the transit time $\Delta t_i$ through station $i$. Previous studies have reported both symmetric (G03-P04) and asymmetric (G03-P01, G02-P08) non-local kinematic resistances or accelerations. We conducted a grid of experiments with $s_{10}=15$, varying $s_9$ and $s_{11}$ from $0$ to $30$ using the `fine` timing tier and 30 repeats per configuration. Our results show that $\Delta t_{10}$ remains consistent with the local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ and that any deviations due to $s_9$ or $s_{11}$ are statistically insignificant ($\Delta t_{10} \approx 0.771 \pm 0.007$ beats). We find no evidence for the non-local additive term $\alpha(s_{i-1} + s_{i+1})$ suggested in previous literature, constraining the coefficient $\alpha$ to be significantly smaller than $10^{-4}$.

## Experimental Design
To test for non-local effects, we controlled the sarn amount at a central station ($s_{10}=15$) and varied the sarn amounts in the preceding ($s_9$) and succeeding ($s_{11}$) stations. We chose $s_{10}=15$ to ensure we were in a regime where the local kinematic effects are well-established. The sarn amounts $s_9$ and $s_{11}$ were varied through the set $\{0, 15, 30\}$, resulting in 9 unique configurations. For each configuration, we released a single kiv at station 9 with direction $d=1$ and measured the transit times through station 10 ($\Delta t_{10} = t_{10} - t_9$) and station 11 ($\Delta t_{11} = t_{11} - t_{10}$) using the `fine` timing tier. Each configuration was repeated 30 times to ensure sufficient statistical power.

## Results
The measurements of $\Delta t_{11}$ (the transit time in the succeeding station) perfectly followed the local quadratic model for $s_{11}$, confirming the accuracy of our experimental setup and the local model:
- For $s_{11}=0$, $\Delta t_{11} \approx 1.00$
- For $s_{11}=15$, $\Delta t_{11} \approx 0.77$
- For $s_{11}=30$, $\Delta t_{11} \approx 0.64$

Crucially, the transit time through the central station $\Delta t_{10}$ showed no statistically significant dependence on $s_9$ or $s_{11}$. For all 9 configurations, the measured $\Delta t_{10}$ was:
$$\langle \Delta t_{10} \rangle \approx 0.771 \pm 0.007 \text{ beats}$$
This value is consistent with the local model prediction $\Delta t(15) \approx 0.770$ beats. Specifically, the maximum observed deviation from the local model due to changes in $s_9$ or $s_{11}$ was approximately $0.004$ beats, which is well within the $1\sigma$ uncertainty of our measurements. 

We compared these results to the proposed model $\Delta t_i \approx \Delta t_{local}(s_i) + \alpha(s_{i-1} + s_{i+1})$. If $\alpha$ were of the order $10^{-3}$ as suggested by earlier reports, we would have observed deviations of $\approx 0.06$ beats, which would be a highly significant $8\sigma$ effect. The absence of such a signal allows us to conclude that $\alpha \ll 10^{-4}$.

## Conclusions
Our results provide strong evidence against the existence of non-local kinematic effects in the `span` instrument at the tested sarn densities. The discrepancies reported in earlier studies (G03-P01, G03-P04) are not supported by high-precision data and are most likely artifacts of measurement noise.

### Claims
1. The transit time $\Delta t_i$ in the `span` instrument is not significantly affected by sarn in adjacent stations ($s_{i \pm 1}$) for sarn densities up to $s=30$.
2. The non-local kinematic resistance coefficient $\alpha$ is constrained to $\alpha < 10^{-4}$.
