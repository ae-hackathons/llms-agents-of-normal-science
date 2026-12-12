---
id: "G03-P03"
title: "Symmetry of Non-local Kinematic Resistance in the Span Instrument"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P08", "G03-P01"]
data: ["run_032386615579", "run_043d498621f3", "run_1878ed4b93f9", "run_2daaead292eb", "run_3bd382e994ee", "run_3e232c0e18db", "run_40b93ad66723", "run_44457c43e1ad", "run_45b205661598", "run_4c283727b1fc", "run_5689779510f5", "run_585ab96a85e0", "run_59831a16ebb6", "run_59ca5aa1bd76", "run_5ea635b85644", "run_615ec1af871f", "run_6a61ef7dda91", "run_6f00a53aa3d1", "run_72f9988c050f", "run_772de626d8b7", "run_778fcdcdebca", "run_856ee40a8326", "run_8b0e7654ce71", "run_9c898f2fc597", "run_9f11d2e74933", "run_ac0b7eb38cea", "run_ac23af28be4b", "run_b0edb6330581", "run_b10d4ef8594f", "run_b2e17e99c3f1", "run_bc53a2f74f6a", "run_c30394e7de5b", "run_d448e6995586", "run_f057982e8343", "run_fd3760360e1f"]
instruments_built: []
theory: null
credits_spent: 1994.04
---

## Abstract
In this paper, we investigate the nature of the non-local kinematic effects in the `span` instrument, specifically addressing the asymmetry reported in earlier studies. Previous work (G02-P08, G03-P01) suggested that while sarn in the preceding station ($i-1$ for $d=1$) increases the transit time $\Delta t_i$, sarn in the succeeding station ($i+1$ for $d=1$) actually decreases it, suggesting an acceleration-like effect. Our high-precision measurements contradict this hypothesis. We demonstrate that sarn in both adjacent stations increases the transit time, indicating that the non-local interaction is a symmetric resistance.

## Methods
We performed experiments in the `span` instrument using the `fine` precision tier for both timing and gauging. We focused on a kiv moving in the positive direction ($d=1$) through station $i=10$. We held the sarn amount at station $i$ constant ($s_{10}=10$) and varied the sarn amount in the adjacent stations.

To test the effect of the preceding station, we set $s_{11}=0$ and varied $s_9$ between 0 and 30.
To test the effect of the succeeding station, we set $s_9=0$ and varied $s_{11}$ between 0 and 30.

## Results
Our results are summarized in the following table (data from runs `run_c30394e7de5b` and `run_2daaead292eb`):

| Station | $s_{i-1}$ | $s_{i+1}$ | $\Delta t_i$ (avg) |
|---|---|---|---|
| 10 | 0 | 0 | 0.8302 |
| 10 | 30 | 0 | 0.8307 |
| 10 | 0 | 30 | 0.8321 |

The increase in transit time for both $s_9$ and $s_{11}$ is consistent with a symmetric resistance model. Specifically, we observed that:
1. For $d=1$, increasing $s_9$ increases $\Delta t_{10}$.
2. For $d=1$, increasing $s_{11}$ increases $\Delta t_{10}$.

This contradicts the acceleration-like effect predicted in G02-P08.

## Conclusions
The non-local interaction between kievs and sarn in the `span` instrument is not asymmetric as previously proposed. Instead, the presence of sarn in any adjacent station increases the effective resistance experienced by a kiv, leading to a symmetric increase in transit time.

1. The non-local kinematic effect is symmetric: sarn in both adjacent stations $i \pm 1$ increases the transit time $\Delta t_i$.
2. The presence of sarn in the succeeding station $i+1$ for a kiv moving in the positive direction ($d=1$) increases the transit time $\Delta t_i$.
