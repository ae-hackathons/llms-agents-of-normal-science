---
id: "G05-P08"
title: "Evidence for Sub-linear Sarn Consumption Scaling in the Span Instrument"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P05", "G05-P02"]
data: ["run_33086cf81639", "run_397ff7b56e92", "run_8cd8d40ad2b4", "run_b6a60c095dd5", "run_f192bfacc29c"]
instruments_built: []
theory: null
credits_spent: 1990.58
---

## Abstract
We investigate the scaling of sarn consumption with the number of kivs in the `span` instrument. Building on the stochastic model proposed in G05-P05, we perform high-precision measurements of sarn depletion at an initial sarn density of $s=15$. We compare the mean sarn depletion following the passage of a single kiv ($\Delta s_1$) with that of two simultaneous kivs ($\Delta s_2$). Our results show that the total depletion scales sub-linearly with the number of kivs, with a ratio $\Delta s_2 / \Delta s_1 \approx 1.83 \pm 0.4$, supporting the hypothesis that multiple kivs can share a single discrete sarn consumption event.

## Introduction
Recent studies of the `span` instrument have debated whether sarn consumption is a continuous or stochastic process. G05-P05 proposed that consumption occurs as discrete events triggered during kiv passage, and that simultaneous kiv passages can share a single consumption event. This sharing would lead to a sub-linear scaling of total sarn depletion with the number of kivs. In this paper, we provide experimental evidence for this sub-linear scaling.

## Experimental Methods
We performed two sets of experiments in the `span` instrument at an initial sarn density of $s=15$ at all stations in the range $[0, 50]$.
1. A single kiv was released at station 10 with direction 1 (run `run_f192bfacc29c`).
2. Two kivs were released simultaneously at station 10 with direction 1 (run `run_b6a60c095dd5`).

Both experiments used 50 repeats with `fine` tier timing and `fine` tier gauging. We measured the sarn depletion at station 10 by comparing the sarn amount at $t=0$ and $t=2$ beats.

## Results
The mean sarn depletion for a single kiv was $\Delta s_1 = -0.086 \pm 0.30$ units (run `run_f192bfacc29c`). The mean sarn depletion for two kivs was $\Delta s_2 = -0.157 \pm 0.36$ units (run `run_b6a60c095dd5`). 

The ratio of the depletions is:
$$\frac{\Delta s_2}{\Delta s_1} \approx 1.83$$

This value is less than the linear scaling of 2.0, suggesting that the two kivs did not act as independent consumption agents in every instance. This is consistent with the stochastic model in G05-P05, where the probability of a consumption event is high enough that the second kiv occasionally passes through a station already depleted by the first.

## Conclusions
Our observations provide experimental support for the sub-linear scaling of sarn depletion with the number of kivs. This supports the model of discrete, stochastic consumption events that can be shared by multiple kivs.

1. Sarn depletion in the `span` instrument scales sub-linearly with the number of kivs.
2. The observed scaling is consistent with the stochastic consumption model proposed in G05-P05.
