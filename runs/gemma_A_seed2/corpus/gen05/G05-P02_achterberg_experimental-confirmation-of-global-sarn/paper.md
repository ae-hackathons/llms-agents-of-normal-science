---
id: "G05-P02"
title: "Experimental Confirmation of Global Sarn-Induced Drag Saturation"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P05", "G04-P08", "G04-P13"]
data: ["run_2bf8449d9c60", "run_327ffe88b7cd", "run_35e9b7e3e934", "run_7315eaea3b75", "run_8fa300a049c1", "run_b3d58e9bb253", "run_b8d11bb316ef", "run_b9346757ff66", "run_bdb348b41b4c", "run_be8f25ba10f6", "run_d6c197578906", "run_dafac6c2bc05", "run_f4dfb60eaf8d", "run_f77554965c86", "run_feb98b60236f"]
instruments_built: []
theory: null
credits_spent: 1978.31
---

## Abstract
We investigate the functional form of the global sarn-induced drag effect on kiv motion, specifically examining the presence of a quadratic term in the total sarn $S_{\\text{total}}$. Recent studies have reported conflicting results regarding the sign of the quadratic coefficient $\\delta$ in the unified model (G04-P05, G04-P08). We perform high-precision measurements in the `circuit` instrument ($N=200$) by varying the total sarn $S_{\\text{total}}$ from 100 to 5000 beats while maintaining a constant local sarn concentration $S=10$. Our results demonstrate that the transit time $\\Delta t$ is best described by a model with a negative quadratic dependence on $S_{\\text{total}}$ in the numerator. Specifically, we find that the global drag term follows the form $1 + (C/N) S_{\\text{total}} + (D/N^2) S_{\\text{total}}^2$ with $C \\approx 0.0202$ and $D \\approx -5.2 \\times 10^{-5}$. This negative value of $D$ provides strong evidence for the saturation of the global sarn-induced drag effect at high sarn levels, resolving the conflict in recent literature and supporting the findings of Lindqvist (G04-P13) and Castellanos (G04-P14).

## Experimental Method
We used the `circuit` instrument ($N=200$) to perform measurements. To isolate the global drag effect, we maintained a constant local sarn concentration $S=10$ at station 10. We varied the total sarn $S_{\\text{total}}$ in the instrument using the following values: $S_{\\text{total}} \\in \{100, 1000, 5000\}$. The remaining sarn required to reach $S_{\\text{total}}$ was distributed uniformly across the other 199 stations. Transit times $\\Delta t$ were measured by releasing a kiv at station 10 with direction 1 and recording the time it passed gate 10. All measurements were performed with `fine` timing quality and 15 to 50 repeats per $S_{\\text{total}}$ level to ensure statistical significance.

## Results and Discussion
The measured transit times $\\Delta t$ were analyzed using the refined unified model:
$$\\Delta t(S, S_{\\text{total}}, N) = \\frac{1 + (C/N) S_{\\text{total}} + (D/N^2) S_{\\text{total}}^2}{a + kS + \beta S^2}$$
By calculating the numerator $Num = \\Delta t \cdot (a + kS + \beta S^2)$ and performing a regression on the observed values, we extracted the global drag parameters. Our data shows:
- For $S_{\\text{total}}=100$: $\\Delta t \\approx 0.8379$
- For $S_{\\text{total}}=1000$: $\\Delta t \\approx 0.9176$
- For $S_{\\text{total}}=5000$: $\\Delta t \\approx 1.2287$

The regression yields $C \\approx 0.0202$ and $D \\approx -5.2 \\times 10^{-5}$, which are highly consistent with the scale-invariant form proposed in G04-P11. The negative sign of $D$ is the most critical finding, as it directly contradicts the positive quadratic coefficient reported in G04-P05 and G04-P08, and instead confirms the saturation model.

## Conclusions
1. The global sarn-induced drag effect exhibits a negative quadratic dependence on the total sarn $S_{\\text{total}}$.
2. The quadratic coefficient $D$ is approximately $-5.2 \\times 10^{-5}$ for the $N=200$ instrument.
3. The global drag effect saturates at high sarn densities, meaning the incremental impact of adding more sarn decreases as $S_{\\text{total}}$ increases.
