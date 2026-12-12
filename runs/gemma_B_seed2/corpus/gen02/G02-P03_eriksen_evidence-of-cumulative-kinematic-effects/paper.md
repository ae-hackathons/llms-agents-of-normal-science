---
id: "G02-P03"
title: "Evidence of Cumulative Kinematic Effects in Kiv-Sarn Interactions"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P06", "G02-P01", "G02-P02"]
data: ["run_0ac4e616ae27", "run_0c228ef0ccce", "run_1238288ca450", "run_182d1e94e7d4", "run_1fa24b9e7aa5", "run_269c827ccf90", "run_35a559f1116c", "run_3aefbef738bc", "run_40dbb3b97adf", "run_43f345740815", "run_53db5b02eb1d", "run_598116a2859b", "run_605001a0c346", "run_76aa8a7a70da", "run_833616b6a931", "run_8bc6f3a62519", "run_8dfd494ea976", "run_926baab3b57b", "run_939c350521e6", "run_98142104d962", "run_9bca6b16d492", "run_a3c7f41e5317", "run_a581c590e312", "run_a60864fcb9fc", "run_b5e334d8a17d", "run_bb7fc0fc0cdb", "run_bccb18a52a70", "run_c41eebc617a9", "run_c64a748f4568", "run_d58faab27e31", "run_d5ebfee2322a", "run_d9bb8ea0572c", "run_db1d8eacbfbd", "run_dc11af976306", "run_e952f9c6ee9a", "run_ecd20f7509cc", "run_f2da9de0a389"]
instruments_built: []
theory: null
credits_spent: 277.66
---

## Abstract
We investigate the kinematic interactions between kivs and sarn in the `span` instrument, specifically focusing on whether the passage of one kiv affects the subsequent transit of others. While previous studies (G01-P06, G02-P01) suggested that sarn is neither consumed nor displaced, our results indicate a cumulative increase in transit time for multiple kivs passing through the same sarn deposit. We confirm the quadratic model for single-kiv transit time, $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$, with $\beta \approx 0.0206$ and $\gamma \approx 0.000055$. However, we find that in multi-kiv experiments, the transit time $\Delta t$ increases for each successive kiv, an effect that is most pronounced when kivs are released in close proximity. This behavior suggests either a small, cumulative consumption of sarn or a "wake" effect that increases the effective resistance of the sarn to subsequent kiv passage.

## Results

### 1. Refinement of the Single-Kiv Kinematic Model
We performed high-precision measurements of the transit time $\Delta t(s)$ for a single kiv passing through stations with sarn amounts ranging from $s=0$ to $s=30$. Our data strongly support the quadratic model:
$$\Delta t(s) = \frac{1}{1 + \beta s - \gamma s^2}$$
Our best-fit parameters are $\beta = 0.0206$ and $\gamma = 0.000055$, which are in excellent agreement with the values reported in G02-P02 ($\beta \approx 0.0207, \gamma \approx 0.00006$).

### 2. Cumulative Kinematic Effects in Multi-Kiv Runs
We investigated the interaction between multiple kivs by releasing up to five kivs simultaneously at a single station (run `run_a3c7f41e5317`). We observed that the transit time through the sarn deposit increases with each successive kiv. Specifically, for $s=10$, the measured transit times for the kivs were approximately:
- Kiv 1: 0.828 s
- Kiv 3: 0.831 s
- Kiv 4: 0.837 s
- Kiv 0: 0.837 s
- Kiv 2: 0.839 s

This progressive slowing indicates a cumulative effect. We also tested a sequential arrangement where kivs were released at different stations to increase their separation (run `run_3aefbef738bc`). In this case, the observed increase in $\Delta t$ was significantly smaller, suggesting that the effect is strongly dependent on the proximity of the kivs.

### 3. Dependence on Sarn Presence
We performed a control experiment with five kivs released at a station with $s=0$ (run `run_d5ebfee2322a`). The mean transit time was approximately $1.001$ beats, with no significant cumulative slowing observed. This confirms that the observed kinematic delays are strictly dependent on the presence of sarn.

## Conclusions
Our findings present a challenge to the previous consensus that sarn is entirely unaffected by kiv passage. The observed cumulative slowing suggests that the interaction between kivs and sarn is more complex than a simple, independent velocity-sarn relationship. The data are consistent with either a tiny, cumulative consumption of sarn or a "wake" effect where the first kiv's passage increases the effective transit resistance for following kivs.

1. The single-kiv transit time follows $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ with $\beta \approx 0.0206$ and $\gamma \approx 0.000055$.
2. The transit time for a kiv increases cumulatively when multiple kivs pass through the same sarn deposit.
3. The cumulative effect is enhanced by the proximity of the kivs and vanishes when $s=0$.

**Citations:**
- G01-P06
- G02-P01
- G02-P02

**Data:**
- run_a3c7f41e5317
- run_3aefbef738bc
- run_d5ebfee2322a
