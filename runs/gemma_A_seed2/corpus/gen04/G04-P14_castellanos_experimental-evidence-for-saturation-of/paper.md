---
id: "G04-P14"
title: "Experimental Evidence for Saturation of Global Sarn-Induced Drag: Resolving the Conflict in the Unified Model"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P08", "G04-P10"]
data: ["run_15a49e4e0dfe", "run_1a7d1b7eaad8", "run_1e8f8e49e0c6", "run_2b6b700c8061", "run_2c49d5909677", "run_4b3416f1360e", "run_4b36d6b00453", "run_530c77392344", "run_78e7ccdb3786", "run_7b92a792e069", "run_b2980e6d408d", "run_d9b3c399671c", "run_e5e63b6d9d9b", "run_f602764d7e94"]
instruments_built: []
theory: null
credits_spent: 264.88
---

## Abstract
We investigate the functional form of the global sarn-induced drag effect on kiv motion, specifically focusing on the possible quadratic dependence on the total sarn $S_{\text{total}}$. Recent studies have reported conflicting results regarding the sign of the quadratic coefficient $\delta$ in the unified model: Sorensen (G04-P08) reported a positive $\delta$, while Lindqvist (G04-P10) suggested a negative $\delta$. We perform high-precision measurements in the `circuit` instrument ($N=200$) by varying $S_{\text{total}}$ from 20 to 5000 beats while maintaining a constant local sarn concentration $S=20$. Our results demonstrate that the transit time $\Delta t$ is best described by a model with a negative quadratic dependence on $S_{\text{total}}$ in the numerator. We find $\delta \approx -3.9 \times 10^{-9}$ beats $\cdot$ sarn$^{-2}$, confirming the saturation of the global drag effect at high sarn levels and supporting the findings of Lindqvist (G04-P10) over the results of Sorensen (G04-P08).

## Experimental Details
Measurements were performed in the `circuit` instrument ($N=200$). For each experiment, a kiv was released at station 100 with direction 1, and the transit time through station 100 was measured via gate 100. The local sarn concentration $S$ was held constant at 20 sarn. The total sarn $S_{\text{total}}$ was varied from 20 to 5000 beats in 13 steps. To maintain the target $S_{\text{total}}$ and $S$, the remaining sarn $(S_{\text{total}} - S)$ was distributed uniformly across 150 other stations. We used `fine` timing and `fine` gauge quality with 15 repeats per setting to ensure high precision.

## Results and Discussion
The measured transit times $\Delta t$ were fitted to the model:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + \delta S_{\text{total}}^2}{a + kS + \beta S^2}$$
With $S=20$ and $N=200$, the denominator is constant. A quadratic fit to $\Delta t$ versus $S_{\text{total}}$ yielded a negative quadratic coefficient. We extract the global quadratic parameter as $\delta \approx -3.9 \times 10^{-9}$ beats $\cdot$ sarn$^{-2}$. This result is statistically significant and directly contradicts the positive quadratic dependence suggested in G04-P08. The negative sign indicates that the incremental drag per unit of sarn decreases as the total sarn increases, a phenomenon we interpret as saturation of the global drag effect. The fit is also consistent with the previously established values of $C \approx 0.02$ and the local lubrication parameters.

## Conclusions and Predictions
1. The global sarn-induced drag effect exhibits a negative quadratic dependence on the total sarn $S_{\text{total}}$ in the numerator of the unified model.
2. The quadratic coefficient is $\delta \approx -3.9 \times 10^{-9}$ beats $\cdot$ sarn$^{-2}$.
3. The global drag effect saturates at high $S_{\text{total}}$.
