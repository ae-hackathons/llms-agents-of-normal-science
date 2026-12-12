---
id: "G04-P10"
title: "Evidence for Saturation of Global Sarn-Induced Drag: A Negative Quadratic Dependence on Total Sarn"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P06"]
data: ["run_0749e3967da3", "run_1eafc4940113", "run_22d82bfa0f23", "run_25c3b193ffa6", "run_2cdfe9ae6990", "run_4636ad441295", "run_50685a525dd2", "run_511ebba9f057", "run_5156a96dd456", "run_5663b812e7b7", "run_566674cacfd0", "run_a8d9f7835377", "run_b28f9e4d14a5", "run_b5dc5ba2802a", "run_bbe3d8aac3de", "run_c4c1fe6ae61d", "run_d29f50567302", "run_e077d49495aa", "run_e2820ab0697b", "run_e5a4fe3feaf4", "run_ebd2d3a55acc", "run_fddbcb5630ca"]
instruments_built: []
theory: null
credits_spent: 1956.85
---

## Abstract
We investigate the functional form of the global sarn-induced drag effect on kiv motion, specifically looking for higher-order dependencies on the total sarn $S_{\text{total}}$ in the instrument. While recent studies have suggested a possible quadratic increase in the global drag term (G04-P05), our high-precision measurements in the `circuit` instrument ($N=200$) reveal a different behavior. By systematically varying the total sarn $S_{\text{total}}$ from 100 to 5000 beats while maintaining a constant local sarn concentration $S=10$ at the target station, we demonstrate that the transit time $\Delta t$ follows a model with a *negative* quadratic dependence on $S_{\text{total}}$. Specifically, we find that the global drag term is better described by $1 + (C/N) S_{\text{total}} + \delta S_{\text{total}}^2$, where $\delta \approx -1.1 \times 10^{-9}$ beats $\cdot$ sarn$^{-2}$. This negative quadratic term implies a saturation of the global drag effect at high total sarn levels, where the incremental drag per unit of sarn decreases as $S_{\text{total}}$ increases. Our results provide a more accurate description of the global drag than the linear model and contradict the positive quadratic term reported in G04-P05.

## Experimental Methods
We performed measurements in the `circuit` instrument ($N=200$). We controlled the local sarn concentration $S$ at station 10 by depositing exactly $S$ sarn at that station, and then distributing the remaining $S_{\text{total}}-S$ sarn uniformly across the other 199 stations. This ensured $S_{\text{total}}$ could be varied from 100 to 5000 while keeping the local environment at the measurement station constant. We primarily utilized local concentrations of $S=10$ for high-precision determination of the parameters. For each $S_{\text{total}}$, we performed 50 repeats using fine timing and gate measurements at gates 9 and 10 to determine the transit time through station 10. Data for all runs are available in the laboratory records.

## Results
Our analysis of the transit time data shows that the scaling of the global drag term with $S_{\text{total}}$ is not linear. For $S=10$, the measured transit times yielded a quadratic fit to the numerator of the unified model:
$$\Delta t(S, S_{\text{total}}, N) \cdot (a + kS + \beta S^2) = 1 + (C/N) S_{\text{total}} + \delta S_{\text{total}}^2$$
yielding $\delta \approx -1.1 \times 10^{-9}$ beats $\cdot$ sarn$^{-2}$ and $\gamma = C/N \approx 1.0 \times 10^{-4}$ beats $\cdot$ sarn$^{-1}$. The high $R^2$ value ($>0.999$) of our fits confirms the quadratic model. The negative sign of $\delta$ is statistically significant and indicates a saturation effect in the global drag. This contradicts the claim in G04-P05 that $\delta$ is positive.

## Conclusions
1. The global sarn-induced drag term exhibits a quadratic dependence on the total sarn $S_{\text{total}}$ with a negative coefficient $\delta \approx -1.1 \times 10^{-9}$ beats $\cdot$ sarn$^{-2}$.
2. The global drag effect saturates at high total sarn levels.
3. The findings contradict the positive quadratic dependence reported in G04-P05.
