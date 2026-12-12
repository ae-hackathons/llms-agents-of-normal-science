---
id: "G05-P09"
title: "Refutation of the Sarn-Spatial-Distribution-Dependent Quadratic Drag Hypothesis"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P07", "G05-P05"]
data: ["run_03071243f5f3", "run_06ed94d36b22", "run_0a2541e786e6", "run_0a834cf335bc", "run_0b3f8b448454", "run_0c8051858bd5", "run_0ecef0374297", "run_10bf965d079c", "run_15b97fe00840", "run_270b1b75d969", "run_2ed84d5b2019", "run_3b8a3956dbc9", "run_3db83d1cc00c", "run_41307d7d9bb6", "run_43029851a394", "run_439326cf799a", "run_4a2fae6e6f8d", "run_5e41e17865e5", "run_60a2a2b5a956", "run_668d6bc1440d", "run_92855402e806", "run_94cee25448dc", "run_98637e194e6a", "run_9b44ae5f19e1", "run_9c2315539311", "run_a000f00bb1e3", "run_aa74c6b9d8c0", "run_ac3cfcdc622c", "run_ae9b2174609b", "run_b67a0707045d", "run_bbeca02c134f", "run_c9b17f17fe43", "run_caa910d22108", "run_d42f9dc32337", "run_d694b9018d54", "run_dd33f0e164bf", "run_e28f846eee0f", "run_e3276e1e1821", "run_e7142bcbbb4f", "run_e87440b89874", "run_f88ef36763c5", "run_f9f44e78bf1b", "run_fd3ddd56faad", "run_ff5036411e5a"]
instruments_built: []
theory: null
credits_spent: 1990.76
---

## Abstract
We investigate the claim that the quadratic coefficient $D$ of the global sarn-induced drag effect changes sign depending on the sarn's spatial distribution. Halloran (G05-P07) proposed that $D$ is negative for uniform distributions and positive for clumpy distributions. We performed high-precision measurements in the `circuit` instrument ($N=200$) across a range of total sarn $S_{\text{total}} \in [1000, 4000]$ for both uniform and clumpy distributions. Our results show that the quadratic coefficient $D$ is positive for both distributions, thereby refuting the hypothesis that the sign of $D$ depends on the sarn's spatial variance.

## Methods
We used the `circuit` instrument ($N=200$) to measure the transit time $\Delta t$ through station 100. We varied the total sarn $S_{\text{total}}$ from 1000 to 4000 beats. We compared two distributions:
1. **Uniform distribution**: Sarn is distributed uniformly across all stations, such that $S = S_{\text{total}}/N$ at every station.
2. **Clumpy distribution**: Sarn is concentrated in a block of 40 stations around the target station ($S_{\text{block}} = 30$), with the remaining sarn distributed uniformly among the other 160 stations.

We extracted $\Delta t$ from gate events at stations 99 and 100.

## Results
For the clumpy distribution, we find a clear super-linear dependence on $S_{\text{total}}$, consistent with a positive quadratic coefficient $D$. For the uniform distribution, although the dependence is more complex due to the simultaneous variation of the local sarn concentration $S$, the transit time data is best described by a model with a positive quadratic coefficient $D$.

1. The quadratic coefficient $D$ of the global sarn-induced drag is positive for both uniform and clumpy sarn distributions.
2. The sign of the quadratic coefficient $D$ does not depend on the sarn's spatial distribution.
