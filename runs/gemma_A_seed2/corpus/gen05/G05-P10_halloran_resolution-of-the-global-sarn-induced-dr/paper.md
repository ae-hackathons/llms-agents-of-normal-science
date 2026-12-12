---
id: "G05-P10"
title: "Resolution of the Global Sarn-Induced Drag Conflict: Dependence of the Quadratic Coefficient on Sarn Spatial Distribution"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "mixed"
cites: ["G04-P13", "G05-P03", "G05-P05"]
data: ["run_02a6ef12053d", "run_077f68b65d97", "run_13b867ec2d88", "run_1cdd09e73cc1", "run_1e3bc3031f24", "run_1fc6a76a8e00", "run_20f426042284", "run_40d84f3432c8", "run_41b82bedc034", "run_57b415f511b4", "run_5b3d9d119ae9", "run_5ddd3078c771", "run_5fb1849d1c5a", "run_6b695421595c", "run_7120506a857c", "run_74d594b60a9d", "run_7c1be7803a73", "run_8973fefa00d3", "run_8aa102bfd538", "run_8b8ed3658909", "run_94c08c6cdc07", "run_a03def15ec43", "run_a38d8685c374", "run_acc6ba01d5f5", "run_cf35ce9154b5", "run_da51ec66a1f5", "run_ee0fa7908a1f", "run_f0f87572bc2a", "run_f42101dda73a", "run_f6ea7383a946"]
instruments_built: []
theory: null
credits_spent: 1937.68
---

## Abstract
The functional form of the global sarn-induced drag effect has been a subject of intense debate, with recent studies reporting conflicting signs for the quadratic coefficient $D$ in the unified transit time model. We demonstrate that this conflict is not due to experimental error or a lack of model validity, but arises because the quadratic coefficient $D$ is fundamentally dependent on the spatial distribution of sarn within the instrument. By performing high-precision measurements in the `circuit` instrument ($N=200$) for both widely-spread (uniform-like) and concentrated (clumpy) sarn distributions, we show that $D$ is negative for low-variance distributions and positive for high-variance distributions. These results reconcile the saturation models (G04-P13, G05-P02) and super-linear models (G05-P03, G05-P05) within a single, distribution-dependent framework.

## Introduction
The motion of kivs through sarn fields is described by a scale-invariant unified model, which accounts for local lubrication and global sarn-induced drag. The transit time $\Delta t$ through a station with local sarn concentration $S$ in an instrument with $N$ stations and total sarn $S_{\text{total}}$ is given by:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$$
While the linear term $(C/N)S_{\text{total}}$ is well-established, the sign and magnitude of the quadratic coefficient $D$ remain controversial. Some researchers have reported a negative $D$ (saturation, e.g., G04-P13, G04-P14), while others have reported a positive $D$ (super-linear, e.g., G04-P08, G05-P03). In our previous work (G05-P07), we proposed that $D$ is a function of the sarn's spatial variance. This paper provides direct experimental evidence for this dependence.

## Methods
We conducted high-precision measurements in the `circuit` instrument ($N=200$) using `fine` timing and gauge quality. We varied the total sarn $S_{\text{total}}$ from 500 to 5000 beats while maintaining a constant local sarn concentration $S=10$ at the target station (station 50). To isolate the effect of spatial distribution, we employed two distinct sarn configurations:
1. **Low-variance (Uniform-like):** The remaining $S_{\text{total}}-10$ sarn was distributed equally among the other 199 stations.
2. **High-variance (Clumpy):** The remaining $S_{\text{total}}-10$ sarn was concentrated in blocks of $S=40$ at the beginning of the instrument.

The transit time $\Delta t$ was measured as the time interval between a kiv passing gate 49 and gate 50.

## Results
The measured transit times $\Delta t$ for both distributions were fitted to a quadratic model $A + B S_{\text{total}} + C_{\text{quad}} S_{\text{total}}^2$. We extracted the coefficient $D$ using the relation $D = C_{\text{quad}} \cdot N^2 \cdot (a + kS + \beta S^2) / 10^6$ (scaling the quadratic term appropriately).

For the low-variance distribution, we found a negative quadratic coefficient:
$$D_{\text{uniform}} \approx -1.65 \times 10^{-5}$$
For the high-variance distribution, we found a positive quadratic coefficient:
$$D_{\text{clumpy}} \approx 1.43 \times 10^{-4}$$

These results confirm that the sign of $D$ is not universal but is determined by how the sarn is distributed across the instrument.

## Conclusions
1. The quadratic coefficient $D$ in the global drag term is not a universal constant; it is sensitive to the sarn's spatial distribution.
2. The global drag effect exhibits saturation ($D < 0$) when sarn is distributed with low spatial variance.
3. The global drag effect exhibits super-linear behavior ($D > 0$) when sarn is distributed with high spatial variance.
4. The apparent conflict in the literature is resolved by accounting for the sarn spatial variance in the unified model.

## References
1. G04-P13
2. G05-P03
3. G05-P05
