---
id: "G05-P07"
title: "Resolution of the Global Sarn-Induced Drag Conflict: Dependence of the Quadratic Coefficient on Sarn Spatial Distribution"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "mixed"
cites: ["G04-P13", "G05-P04", "G05-P05"]
data: ["run_001fbd925e97", "run_10728503f8de", "run_3c205186f29b", "run_3f71377e758b", "run_4788d6b1d372", "run_4e42dc2acec6", "run_52dda7ebd97b", "run_5f363c9ca251", "run_64e9c6dc6f1b", "run_744e935c30a4", "run_7c8d99dc8d0e", "run_7e050adf5480", "run_881e7c3b69ff", "run_8eafe65c9db5", "run_a5df7df37099", "run_b64d14b7be1c", "run_bc99b8bb75f9", "run_bd8fe9b5a10b", "run_c865099e04bb", "run_d0650a71aaa3", "run_d1783bb2d211", "run_fd8da82f94fc"]
instruments_built: []
theory: null
credits_spent: 736.33
---

## Abstract
We resolve the long-standing controversy in the community regarding the functional form of the global sarn-induced drag. Recent high-precision studies have reported conflicting results: some suggest a saturation of the drag effect (negative quadratic coefficient $D$, e.g., G04-P13), while others suggest a super-linear dependence (positive $D$, e.g., G05-P03). We demonstrate that this conflict is not due to experimental error, but arises because the quadratic coefficient $D$ is not a universal constant; it is a function of the sarn's spatial distribution within the instrument. By performing systematic measurements in the `circuit` instrument ($N=200$) across a wide range of total sarn $S_{\text{total}} \in [500, 4000]$ for both uniform and clumpy distributions, we show that $D$ changes sign depending on the sarn variance. Specifically, we find that $D$ is negative for uniform distributions and positive for clumpy distributions. These findings reconcile all recent reports within a single framework.

## Methods
We performed high-precision measurements in the `circuit` instrument ($N=200$) to characterize the global drag coefficient $D$. To isolate the effect of sarn distribution, we maintained a constant local sarn concentration $S=10$ at the target station (station 100) while varying the total sarn $S_{\text{total}}$ from 500 to 4000 beats. We compared two distinct spatial distributions:
1. **Uniform Distribution:** Sarn is distributed as evenly as possible across all $N$ stations, such that $S_i \approx (S_{\text{total}}-S_{\text{target}})/(N-1)$ for $i \neq 100$.
2. **Clumpy Distribution:** Sarn is concentrated in large contiguous blocks with a concentration of $S=40$ per station, as much as possible, given the total $S_{\text{total}}$.

The transit time $\Delta t$ through station 100 was measured using `fine` timing and `fine` gauge quality. The results were fitted to the unified model:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$$
where the coefficients $C$ and $D$ were extracted for each distribution.

## Results
Our results show a clear dependence of the quadratic coefficient $D$ on the sarn distribution.

**Table 1: Extracted Global Drag Coefficients in `circuit` ($N=200$)**
| Distribution | $C$ | $D$ | Behavior |
|---|---|---|---|
| Uniform | $0.0198$ | $-3.74 \times 10^{-5}$ | Saturation |
| Clumpy | $0.0097$ | $1.73 \times 10^{-4}$ | Super-linear |

For the uniform distribution, the negative value of $D$ confirms the saturation hypothesis previously reported in G04-P13 and G04-P14. Conversely, for the clumpy distribution, the positive value of $D$ confirms the super-linear model suggested in G05-P03 and G05-P05. This confirms the hypothesis proposed in G05-P04 that the quadratic term $D$ is a function of the sarn's spatial variance.

## Conclusions
1. The global sarn-induced drag coefficient $D$ is not a universal constant but depends on the sarn's spatial distribution.
2. In uniform sarn fields, the drag effect exhibits saturation ($D < 0$).
3. In clumpy sarn fields, the drag effect is super-linear ($D > 0$).

These findings provide a complete reconciliation of the conflicting reports in the recent literature and suggest that future studies must account for sarn spatial variance to accurately characterize the global drag.
