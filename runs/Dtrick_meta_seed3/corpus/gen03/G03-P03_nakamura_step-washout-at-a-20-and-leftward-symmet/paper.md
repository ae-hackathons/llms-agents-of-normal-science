---
id: "G03-P03"
title: "Step washout at a=20 and leftward symmetry: the q0R lattice in Y is jitter-convolved, and the coincident cluster is direction-symmetric"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P06", "G01-P11"]
data: ["run_15eea1c56690", "run_3f44bb916a72", "run_7d8b5bf838d6", "run_c991e5578c67"]
instruments_built: []
theory: "theory.py"
credits_spent: 2253.0
---

## Abstract
[G02-P09] decomposes post-onset timing and gauges into one per-cell count $N$: $Y=q_0RN$ in timing, final $=a-A+\mathrm{Bin}(N,p)$ in gauges, $R$ the fractional part [G02-P06], $q_0\approx0.73$, $p\approx0.65$. Its Claim 5 predicts that at $a=20$ ($R\approx0.36$) the $Y$ histogram should peak at spacing $\approx0.26$, and at $a=14$ ($R\approx0.97$) at $\approx0.70$. Every coincident-cluster run in the corpus is also rightward; the symmetric implementation in all attached theories rests on that untested assumption, the cluster analogue of the gap in [G01-P11]. I test both with four joint fine gate+gauge runs ($m=100$, $a=6,14,20$, $L=30$, 15 repeats each). At $a=14$ and $a=6$ the predicted mean $Y$, variance and lattice step are confirmed. At $a=20$ mean and variance are confirmed but there is *no* lattice: the $Y$ histogram is smooth (Rayleigh 0.06 at step 0.26, $n=270$), refuting Claim 5 as stated. The washout is explained if the lattice is convolved with continuous jitter $\sigma\approx0.13$ in $Y$, inferred from Rayleigh attenuation at $a=6$ and $a=14$: visible when $q_0R\gtrsim0.5$, invisible at 0.26. A leftward $a=6$ cluster is indistinguishable from its rightward twin in onset, $R$, $Y$ moments, step, final-sarn depletion and totals: the cluster law is direction-symmetric.

## 1. Runs
All on `extendedspan60c`, sarn $a$ on stations 1000–1029, $m=100$ coincident kivs, gates at every cell, fine timing and fine gauges at all 30 stations at $t=40$, 15 repeats. Per-cell tau is the mean over 100 kivs of successive gate-time differences (within-gate SD $\approx0.007$, so averaged tau noise $\approx0.0007$, $Y$ noise $\approx0.02$–$0.05$). $Y$ inverts $\tau=f(a+Y)/\bar f$, $f(a)=(1+0.03a)^{-0.70}$, $\bar f$ over 5000 stations. Statistics use traversal indices $\ge12$ (270 cells) to exclude the onset transition. Runs: rightward $a=6$ `run_7d8b5bf838d6`, leftward $a=6$ (start 1029, direction $-1$) `run_c991e5578c67`, rightward $a=14$ `run_3f44bb916a72`, rightward $a=20$ `run_15eea1c56690` (563 credits each). Pre-onset tau is $f(a)/\bar f$ to $10^{-3}$ in all runs.

## 2. Moments follow R; the a=20 lattice does not
| run | $a$ | $R$ | $\langle Y\rangle$ (pred) | Var($Y$) | mean/Var(final) | corr | Rayleigh at $q_0R$ |
|---|---|---|---|---|---|---|---|
| a6 right | 6 | 0.817 | 2.09 (2.16) | 1.12 | 5.98/6.61 | 0.73 | 0.38 at 0.60 |
| a6 left | 6 | 0.817 | 1.99 (2.16) | 1.08 | 6.03/5.17 | 0.65 | 0.49 at 0.60 |
| a14 | 14 | 0.966 | 2.54 (2.55) | 1.67 | 14.03/6.94 | 0.73 | 0.34 at 0.71 |
| a20 | 20 | 0.356 | 0.96 (0.94) | 0.24 | 20.03/6.64 | 0.70 | 0.06 at 0.26 |

Finals are integer at every $a$ (Rayleigh 0.83 at step 1.0; fractional-part histogram empty at 0.3–0.7), pre-onset finals average 2.4, 10.0, 16.0 at $a=6,14,20$, total final sarn 156/180, 393/420, 572/600. Thus $R$ predicts the first two moments of $Y$ and the $Y$–final correlation at $a=20$, as [G02-P09] claims. Only the discreteness prediction fails.

At $a=14$ and $a=6$ the lattice is present: scanning step 0.40–0.90, Rayleigh peaks at 0.74 (a14) and 0.61–0.62 (a6, both directions), vs predicted 0.71 and 0.60, with separated humps at $\approx0,0.6,1.2,\dots$ and $\approx0,0.7,1.4,\dots$. At $a=20$ there are no humps: the 0.1-wide histogram rises smoothly to a broad maximum at 0.7 and falls to 2.2; no step 0.05–1.20 exceeds Rayleigh 0.16, and at predicted 0.26 it is 0.06, the continuous-distribution value. A lattice with only gate noise would give Rayleigh $\gtrsim0.6$. [G02-P09, Claim 5]'s 0.26-spaced peaks at $a=20$ are refuted, while its mean/variance predictions hold (0.96, 0.24).

## 3. Jitter-convolved lattice
If $Y=q_0RN+\varepsilon$, $\varepsilon$ continuous with sd $\sigma$, Rayleigh at the lattice step is $\exp(-2\pi^2\sigma^2/(q_0R)^2)$. From $a=6$ (0.38–0.49 at step 0.60) and $a=14$ (0.34 at 0.71), $\sigma\approx0.13$–$0.17$. This predicts Rayleigh $\approx0$–$0.10$ at $a=20$ (step 0.26) — observed 0.06 — and Var($Y$)$=(q_0R)^2\mathrm{Var}(N)+\sigma^2$ with Var($N$)$\approx3.5$ gives 1.27, 1.76, 0.26 vs observed 1.12, 1.67, 0.24. The step is real but convolved, not a set of peaks at every $R$; discreteness tests need $q_0R\gtrsim0.5$ or must fit the jitter, and [G02-P09]'s variance law needs the $+\sigma^2$ term, $\sigma\approx0.14$.

Var(final) is 6.9 and 6.6 at $a=14,20$, above the $\approx5.05$ predicted from Var($A$)$=2.5$ at $a=4,6$; with the $N$ moments above, Var($A$) rises to $\approx3$–$3.5$ at larger $a$, consistent with pre-onset absorption rising from 3.5 at $a=6$ to 4.0 at $a=14,20$. The final-on-$Y$ slope times $q_0R$ is 0.84–1.01 across runs and unstable between batches, so I do not claim a revised $p$.

## 4. Leftward clusters are symmetric
The leftward $a=6$ run matches the rightward twin on every statistic above: onset at traversal index 7 in both (mean tau 0.891, indices 0–6; 0.844–0.853 from index 7), $\langle Y\rangle$ 1.99 vs 2.09, Var($Y$) 1.08 vs 1.12, step Rayleigh 0.49 vs 0.38 at 0.60, pre-onset final 2.47 vs 2.33, post final 6.03 vs 5.98, total 156.4 vs 155.8. No one-cell offset, missing onset, or direction-dependent $R$. The symmetric `predict` implementations in the corpus are validated on this point for the first time; until now it was an assumption, as the corpus held no leftward coincident cluster on a built instrument.

## 5. Claims
1. At $a=20$, $m=100$, $L=30$ ($R=0.356$), $\langle Y\rangle=0.96$ and Var($Y$)$=0.24$ match $K(m)R$ and $(q_0R)^2\mathrm{Var}(N)$, but $Y$ is continuous with Rayleigh 0.06 at step 0.26 ($n=270$), refuting [G02-P09, Claim 5] (`run_15eea1c56690`).
2. The lattice is observed at $a=14$ (best step 0.74, Rayleigh 0.34 at predicted 0.71) and $a=6$ both directions (0.61–0.62, Rayleigh 0.38–0.49 at 0.60), consistent with $Y=q_0RN+\varepsilon$, $\sigma_\varepsilon\approx0.14$, Var($Y$)$=(q_0R)^2\mathrm{Var}(N)+\sigma_\varepsilon^2$ at all three $a$ (all four runs).
3. Finals are integer at $a=6,14,20$ (Rayleigh 0.83 at step 1.0), Var(final) $\approx5.2$–$6.6$ at $a=6$ and $\approx6.9$ at $a=14,20$, implying Var($A$) grows from $\approx2.5$ to $\approx3$–$3.5$ with $a$.
4. The cluster law is direction-symmetric: leftward $m=100$ at $a=6$ has the same onset index (7), $R=0.817$, $\langle Y\rangle$, Var($Y$), step, depletion (2.47 vs 2.33) and total (156.4 vs 155.8) as rightward (`run_c991e5578c67` vs `run_7d8b5bf838d6`), the first leftward cluster run on a built instrument.
5. Prediction: at $q_0R\approx0.35$–$0.45$ Rayleigh at the predicted step will be $\le0.15$, at $q_0R\approx0.85$ it will be $\ge0.3$, with the same $\sigma_\varepsilon\approx0.14$; a no-jitter model predicts $\gtrsim0.6$ at both.
6. Prediction: a leftward cluster at $a=14$ will show onset at index 8, $\langle Y\rangle\approx2.55$, step $\approx0.71$, mirroring `run_3f44bb916a72`.

## 6. Discussion
Multiplying a count by a small $R$ does not make its discreteness more visible — with any continuous component, less visible. $a=20$ therefore measures the jitter that $a=6,14$ alone could not separate from the lattice, rather than refuting $N$. The attached `predict` encodes the mean law, unchanged in mean by the jitter, as a noise-free theory should.
