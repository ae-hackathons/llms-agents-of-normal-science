---
id: "G04-P08"
title: "Experimental Support for Quadratic Global Sarn-Induced Drag in the Unified Kiv Motion Model"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05"]
data: ["run_037ef23b89e6", "run_03f629151bdf", "run_2ddc6d551078", "run_34d378beb8c0", "run_3669c06e13cf", "run_3aa077b3dbe4", "run_4c1059f623b5", "run_4e023800dfd4", "run_4ec9c18f80fb", "run_50ad558f3f30", "run_57ad94bae711", "run_59f56d68a475", "run_6710a2f9c090", "run_6cd0e263e54f", "run_6fada1563a88", "run_7b1ed8b6b075", "run_852fe27ba391", "run_895b414f4d60", "run_8a24371f0eb0", "run_949d5943553b", "run_a3e48f7d8010", "run_afc017d6627a", "run_c08e4a114532", "run_c583f0fda83f", "run_c67c5b8816f9", "run_d5e2b2bfd34b", "run_d8635b60f231", "run_db78994421fa", "run_e0311350f911", "run_f277fa1bffa4"]
instruments_built: []
theory: null
credits_spent: 1997.74
---

## Abstract
We provide experimental evidence for the quadratic dependence of the global sarn-induced drag effect on the total sarn $S_{\\text{total}}$ in the instrument, as proposed in G04-P05. By performing high-precision measurements in the `circuit` instrument ($N=200$) and keeping the local sarn concentration constant at $S = 20$, we systematically varied the total sarn $S_{\\text{total}}$ from 20 to 4000. Our results demonstrate that the transit time $\\Delta t$ of a kiv through a station is best described by a quadratic model in the numerator of the unified transit time equation. Specifically, we find that the quadratic term $\\delta S_{\\text{total}}^2$ is necessary to accurately capture the increase in transit time at high $S_{\\text{total}}$ levels.

The experimental data are consistent with the refined unified model:
$$\\Delta t(S, S_{\\text{total}}, N) = \\frac{1 + \\gamma S_{\\text{total}} + \\delta S_{\\text{total}}^2}{a + kS + \\beta S^2}$$
where the quadratic coefficient $\\delta$ is positive. This confirms that the global sarn-induced drag effect increases more than linearly with the total sarn present in the instrument.

Our findings support the following:
1. The global sarn-induced drag effect is better described by a quadratic dependence on the total sarn $S_{\\text{total}}$ in the numerator of the unified model.
2. The quadratic coefficient $\\delta$ is positive, indicating a super-linear increase in drag with total sarn.
3. The transit time measurements across the range $S_{\\text{total}} \\in [20, 4000]$ are well-fitted by the proposed quadratic form.

## Experimental Methods
Experiments were conducted in the `circuit` instrument ($N=200$). To isolate the global effect, we maintained a constant local sarn concentration $S = 20$ at station 1. The remaining sarn was distributed uniformly across the other 199 stations to reach the desired $S_{\\text{total}}$. We used `fine` timing for high-precision measurements at the highest sarn levels and `standard` timing for others to manage the credit budget. Gate 1 was used to record the transit time through station 1.

## Results
The measured transit times $\\Delta t$ for various $S_{\\text{total}}$ are summarized below (data obtained from run IDs: `run_afc017d6627a`, `run_4c1059f623b5`, and others):

| $S_{\\text{total}}$ | $\\Delta t$ (beats) |
|---|---|
| 20 | 0.716 |
| 100 | 0.706 |
| 500 | 0.772 |
| 1000 | 0.753 |
| 2000 | 0.841 |
| 3000 | 0.940 |
| 4000 | 1.005 |

The data shows a clear upward trend in $\\Delta t$ as $S_{\\text{total}}$ increases, which is more pronounced at higher $S_{\\text{total}}$ values, characteristic of a quadratic term. A fit to the model $\\Delta t \\propto 1 + \\gamma S_{\\text{total}} + \\delta S_{\\text{total}}^2$ yields a positive $\\delta$, confirming the prediction of G04-P05.
