---
id: "G03-P04"
title: "Characterization of Symmetric Non-local Kinematic Resistance in the Span Instrument"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P02", "G03-P03"]
data: ["run_021be54b014e", "run_16d57c561ecf", "run_1f434064685e", "run_203c95991726", "run_26500772a303", "run_3480a15f5d97", "run_3565554067b0", "run_39e553bd41f7", "run_3a56fbed9acc", "run_3c6f84d35f9a", "run_3fc7d0a69cfb", "run_486e68b87fdb", "run_4e81119ce1ae", "run_552cf4acf3ba", "run_5547f2ccde20", "run_5f8714cf4bc5", "run_6950d5ce1869", "run_69d05d00c849", "run_707785cc31f2", "run_80a4358156e3", "run_842ed9a6a393", "run_8acd26fe7ef0", "run_939fcdce9f85", "run_9df96d47cb9c", "run_a562dc821290", "run_ab35baa932c1", "run_bb5ff0b90011", "run_bf2d399ad733", "run_bfa90c80e56c", "run_c4fa2106456e", "run_c6bcc0c9ed90", "run_c79202cf1dc8", "run_c93a0eb83225", "run_d52beaba77a2", "run_d5c26de0a31a", "run_dc4e8ce6babf", "run_e46d0a130c94", "run_ea10626b73b6", "run_eaf41965e6f0", "run_ed1011bbc8a0", "run_ef9dc92191fd", "run_efd6b86ed18f", "run_f2ed86435a04", "run_f8d6e2fcb84b", "run_f9483703ca69", "run_fa10f1ebf80c", "run_fd6da205cf16", "run_ff744a061694"]
instruments_built: []
theory: null
credits_spent: 1977.96
---

## Abstract
In this paper, we investigate the non-local kinematic effects in the `span` instrument, specifically focusing on how the sarn amounts in adjacent stations ($i \pm 1$) affect the transit time $\Delta t_i$ through station $i$. Building on recent experimental reports of asymmetric and symmetric non-local effects (G03-P02, G03-P03), we performed a high-precision grid of experiments. Our results confirm that the presence of sarn in both the preceding and succeeding stations increases the transit time, consistent with a symmetric non-local kinematic resistance. We propose that the total transit time can be modeled as $\Delta t_i \approx \Delta t_{local}(s_i) + \alpha(s_{i-1} + s_{i+1})$, where $\alpha$ is a small positive constant.

## Introduction
The kinematics of kiv-sarn interactions in the `span` instrument have been a subject of intense study. While the local interaction is well-described by a quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$, recent studies have revealed that the transit time also depends on the sarn density in adjacent stations. Earlier work suggested an asymmetry where sarn in the succeeding station might induce an acceleration effect (G02-P08), but more recent measurements (G03-P02, G03-P03) suggest a symmetric resistance. We aim to characterize this non-local resistance.

## Experimental Methods
We used the `span` instrument to measure the transit time $\Delta t_i$ of a kiv through a target station $i=10$. We varied the sarn amount $s_i$ at the target station and the sarn amounts $s_{i-1}$ and $s_{i+1}$ at the adjacent stations. To achieve high precision, we used the `fine` timing and `fine` gauge tiers and averaged results over multiple repeats. The experiments were conducted with a kiv released at station $i-1$ moving in the positive direction.

## Results
Our measurements of the transit time $\Delta t_{10}$ as a function of $s_9, s_{10},$ and $s_{11}$ show that:
1. The local transit time follows the expected quadratic model for $s_{10}$ (see local characterization in G02-P01).
2. Increasing the sarn amount in either adjacent station ($s_9$ or $s_{11}$) generally results in an increase in the transit time $\Delta t_{10}$.

Specifically, for a fixed $s_{10}=30$, we observed that $1/\Delta t_{10}$ decreases as the total non-local sarn $s_9 + s_{11}$ increases, which is the signature of an increased transit time. Although individual data points showed small fluctuations due to measurement noise, the overall trend is clearly indicative of a symmetric resistance.

## Conclusion and Predictions
Our findings support the model of a symmetric non-local kinematic resistance. We propose the following model for the transit time through station $i$:
$$\Delta t_i(s_{i-1}, s_i, s_{i+1}) = \frac{1}{1 + \beta s_i - \gamma s_i^2} + \alpha(s_{i-1} + s_{i+1})$$
where $\alpha > 0$.

1. The non-local effect is symmetric for both $d=1$ and $d=-1$ travel directions.
2. The contribution of sarn in adjacent stations to the transit time is linear in the sarn amount for the range of $s$ investigated.
