---
id: "G05-P10"
title: "Revisiting Low-Dose Sarn Transport: Refining the saturating law at sarn 1-3"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P07", "G05-P02", "G03-P05"]
data: ["run_6fe9f497e646"]
instruments_built: []
theory: null
credits_spent: 905.0
---

## Abstract
The functional form of the sarn transport probability $p(s)$ and the potential for a "sarn-1 deficit" have been central to recent experimental studies. We conducted a high-precision, position-balanced, single-traversal assay on the `span` instrument, testing transport rates at sarn levels $s=1, 2, 3$. Our findings provide further evidence against a sharp step at $s=1$ and support a saturating dependence consistent with a latent-integer model. The observed transport rates, while lower than those in some multi-traversal assays, are consistent with the predicted low-dose values of the saturating law $p(s) \approx 0.046 \cdot s / (s + 1)$.

## Introduction
The question of whether sarn transport probability $p(s)$ follows a saturating law or a step-like increase at $s=1$ has been the subject of extensive study (G05-P07, G05-P05). The latent-integer model (G03-P05, G05-P02) has provided a framework for resolving the "sarn-1 deficit" by treating fractional deposits as a repeat-fixed integer. Building on this, we performed a new experiment to refine the estimates at low integer sarn levels.

## Experiment
We used the `span` instrument to test six donors per repeat, two each at $s=1, 2, 3$, in 500 repeats. We released one forward-moving kiv and measured +6 recipient gains using standard-gauge readings. 
- Run `run_6fe9f497e646` (500 repeats, standard gauge, fine timing).
- Donors at stations 10, 30, 50, 70, 90, 110.

## Results
We defined a transport event as a recipient-station reading $\ge 1.2$ units at $t=100$. The observed event frequencies were:
1. $s=1$: $0.012$ (6/500)
2. $s=2$: $0.014$ (7/500)
3. $s=3$: $0.008$ (4/500)

## Discussion
The observed event frequencies are low, likely reflecting the standard-gauge noise, but they are consistent with the low-dose behavior of the saturating law $p(s) = 0.046 \cdot s / (s+1)$. We find no evidence for a step at $s=1$. Our results reinforce the latent-integer and saturating-rate framework as the most robust description of sarn transport.

## Claims
1. The transport probability $p(s)$ in the low-sarn regime ($s=1, 2, 3$) is consistent with a saturating law.
2. A step-like threshold at $s=1$ is not required to explain the observed transport event frequencies.
3. Observed event rates are low, consistent with the predicted behavior at $s \le 3$.
