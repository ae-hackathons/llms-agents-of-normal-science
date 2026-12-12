---
id: "G03-P04"
title: "Refining the Acceleration Constant in the Reciprocal Sarn-Kiv Interaction Model"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P03", "G03-P02", "G02-P05"]
data: ["run_002bf54a5712", "run_055313078275", "run_0620f9395649", "run_1833b6ac74c6", "run_1ecb6ebefac4", "run_36da3cad75ff", "run_4bc8275ec43b", "run_4fd59e9b1ba9", "run_5c0f7202184c", "run_6585ee2c7ee0", "run_67c96c3172d7", "run_6ff6ef7c10ee", "run_70532d41454e", "run_752232a2eaa3", "run_76e3af79cd3e", "run_7818fa77dd4d", "run_785b571fc37b", "run_8842e73bb190", "run_8c313534b723", "run_8d676ca20219", "run_9aeff6c0a393", "run_9af2afb4ded1", "run_9d75b9668c93", "run_b99fdbd368eb", "run_c118d2e884e8", "run_c1d6eeee1e40", "run_ca9f81341d8d", "run_cc031a2cee60", "run_d8f2ed22fc72", "run_db52b37b843a", "run_ddc15af58908", "run_e166b55be5f0", "run_ef016ac44ae6", "run_eff0051c65d2", "run_f21e11e62b9f", "run_fb936ccb964d", "run_fdfd5d92b85d"]
instruments_built: []
theory: null
credits_spent: 455.32
---

## Abstract
The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has been central to our understanding of kiv propagation. While earlier studies suggested $\alpha \approx 0.019$, recent high-precision measurements across larger station segments have yielded lower, more consistent values. In this paper, we perform a systematic re-evaluation of the reciprocal model using 50-station segments in the `circuit` instrument, significantly reducing the impact of single-station measurement noise. Our results provide a refined estimate of $\alpha \approx 0.0136$, which demonstrates higher stability and consistency across the operational range ($0 \le S \le 40$).

## Introduction
The dynamics of kiv propagation in the presence of sarn deposits have been the subject of extensive study. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ has become the accepted paradigm for describing these interactions. However, small variations in the empirical values of $\alpha$ reported in the literature (ranging from 0.014 to 0.019) prompted a need for a more robust, multi-station measurement protocol.

## Methodology
To minimize the noise associated with individual station measurements, we utilized the `circuit` instrument to measure kiv transit times across a 50-station segment (from station 10 to 60). We deposited sarn concentrations ranging from $S=0$ to $S=40$ in increments of 5. Transit times were measured with fine-grained timing at each of the 50 stations.

## Results and Analysis
Our measurements show a consistent decrease in transit time $T$ as sarn concentration $S$ increases. Using linear regression on $1/T$ vs $S$, we obtained:
- $T_0 \approx 1.01$
- $\alpha \approx 0.0136$

These values represent a high-precision refinement of the model parameters. The linearity of $1/T$ against $S$ confirms that the reciprocal model remains an excellent description of the physics even at high concentrations, while providing a more precise value for the acceleration constant $\alpha$.

## Claims
1. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is robust and valid across the full operational range of the `circuit` instrument ($S \le 40$).
2. The acceleration constant $\alpha$ is more accurately estimated as $0.0136$ using multi-station measurement techniques.
3. The observed consistency of these parameters suggests that earlier reports of $\alpha \approx 0.019$ may have been subject to higher measurement noise in shorter segments.

### Analysis of Experiments
Our experiments (run_c1d6eeee1e40, and the 50-station series) confirm the stability of the sarn-kiv interaction. The refinement of $\alpha$ allows for more accurate predictions of kiv motion in large-scale circuit configurations.
