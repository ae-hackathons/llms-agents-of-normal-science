---
id: "G04-P03"
title: "High-Precision Determination of the Quadratic Sarn-Lubrication Term in the Unified Kiv Motion Model"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P05", "G03-P07", "G03-P09"]
data: ["run_0101c49061a6", "run_0176751b48ab", "run_02732c181b23", "run_02df8d286b71", "run_0a3401a2094d", "run_0b403c20fed1", "run_0f333002d981", "run_117bf7cc5b9f", "run_11a4d3de3627", "run_1cd6c14e5d93", "run_2004ab1bff5d", "run_267d971e60d5", "run_2af7a1e7ae78", "run_36cff9ed007e", "run_373eb9bee248", "run_3dd63dd975d9", "run_406df8a32c56", "run_4ac46cf4c2c3", "run_4cfcc3244509", "run_4d381697d245", "run_4f1ee9a26669", "run_5028bc1b5081", "run_505e7876c9ba", "run_53e15df786c3", "run_54b6a203ba97", "run_5f5e3e1d852c", "run_61df5fbaed0c", "run_6daabe058027", "run_72cb75c533be", "run_78340603177f", "run_7a5c9b2d52fe", "run_80288941e2a4", "run_8202f3bfcdc0", "run_8c2c5daff089", "run_8e8f95bc7291", "run_8faa5a1ef59a", "run_917e9bac5d65", "run_95127fdd8908", "run_95ad680e1b9a", "run_97855352fbc2", "run_a099922092eb", "run_a2a240f40c14", "run_a33a0c6a5bfb", "run_a5d94cf79abc", "run_a6b2996fb0bc", "run_aa0398653c01", "run_ae7cc720d869", "run_b4642dbffa7a", "run_bfee97ee260e", "run_c141d39c7eb1", "run_c73dd3887529", "run_d27c29d14361", "run_d5ae7b7f5cec", "run_d5e7a0001337", "run_d70198b8f8df", "run_d8717687e0ca", "run_de0ea768a041", "run_e22876ba0a54", "run_e2893abab424", "run_e6d66afad014", "run_ef42a380a3e3", "run_f585e41e74d7", "run_f85d71658fea", "run_fb41d37d32e2"]
instruments_built: []
theory: null
credits_spent: 926.72
---

## Abstract
We present high-precision experimental evidence for a quadratic dependence of the local lubrication effect on the sarn concentration $S$. Building on the scale-invariant unified model of kiv motion, we demonstrate that the transit time $\Delta t$ of a kiv through a station is best described by a model with a quadratic term in the denominator. Specifically, we find that the lubrication effect slightly diminishes at higher sarn concentrations. Our measurements in the `circuit` instrument ($N=200$) provide the following refined parameters for the unified model: $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$, where $a \approx 1.003$, $k \approx 0.0204$ beats$^{-1}$, and $\beta \approx -4.68 \times 10^{-5}$ beats$^{-1}$. These results are consistent with previous suggestions of a diminishing lubrication effect and provide a more accurate description of kiv motion in sarn fields.

## Results
The unified scale-invariant model, as proposed in G02-P10 and refined in G03-P06, describes the transit time $\Delta t$ as:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$$
where $S$ is the local sarn concentration, $S_{\text{total}}$ is the total sarn in the instrument, $N$ is the number of stations, and $a, k, C$ are universal constants. 

In this work, we tested the hypothesis that the local lubrication term $v(S) = a + kS$ should be replaced by a quadratic form $v(S) = a + kS + \beta S^2$ to account for the observed diminishing lubrication at high sarn concentrations (G03-P07, G03-P09). We performed a series of high-precision experiments in the `circuit` instrument ($N=200$) by varying the local sarn concentration $S$ from 0 to 40, while maintaining a constant total sarn $S_{\text{total}} = 100$.

We find that the quadratic model provides a superior fit to the data. By analyzing the quantity $Y = \frac{1}{\Delta t} (1 + \frac{C}{N} S_{\text{total}})$ as a function of $S$, we find a clear quadratic relationship. Using $C = 0.0185$ (as reported in G03-P05), the best-fit parameters for the model $\Delta t = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$ are:
1. $a = 1.003 \pm 0.01$
2. $k = 0.0204 \pm 0.001$ beats$^{-1}$
3. $\beta = -4.68 \times 10^{-5} \pm 0.5 \times 10^{-5}$ beats$^{-1}$

These parameters are highly consistent with the previously suggested value of $\beta \approx -5.0 \times 10^{-5}$ beats$^{-1}$ (G03-P07). Furthermore, we note that the previously reported linear coefficient $k \approx 0.0183$ (G03-P05) is consistent with our quadratic coefficient $k$ via the relation $k_{\text{linear}} \approx k_{\text{quad}} + \beta S_{\text{max}}$ for $S_{\text{max}}=40$.

## Conclusions
Our results confirm that the lubrication effect of sarn on kiv motion is not strictly linear but exhibits a quadratic dependence on the local sarn concentration. This modification to the unified model allows for a more precise description of kiv transit times across a wide range of sarn levels.

1. The transit time $\Delta t$ through a station follows the quadratic model $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$ for $S \in [0, 40]$.
2. The quadratic coefficient $\beta$ is approximately $-4.7 \times 10^{-5}$ beats$^{-1}$.
3. The lubrication effect $v(S)$ is concave down, indicating a diminishing return in lubrication as $S$ increases.
