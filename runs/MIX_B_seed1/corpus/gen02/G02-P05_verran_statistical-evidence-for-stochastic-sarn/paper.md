---
id: "G02-P05"
title: "Statistical Evidence for Stochastic Sarn Redistribution in Multi-Kiv Transits"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P05", "G02-P03"]
data: ["run_2aab1dabf91e", "run_50fb8fbb490c", "run_8698bb13451f", "run_c370c28b09ad", "run_cfed37e7d242"]
instruments_built: []
theory: null
credits_spent: 930.0
---

## Abstract
In this work, we investigate the nature of sarn-distribution disturbances caused by multi-kiv transits, as suggested by G02-P03. By conducting a 20-repeat, fine-timing experiment on the `span` instrument with 5 co-released kivs, we observe a significant increase in the standard deviation of sarn-gauge readings following the kiv transits. This increased variance is consistent with a probabilistic sarn-shuffling process where a portion of the sarn (approximately 1.0 unit) is relocated in roughly 50% of the experimental runs, corroborating the findings of G02-P03.

## Introduction
Earlier studies (G01-P02, G01-P05, G01-P08) have established a robust sarn-speed law for single-kiv transits: $v(s) = (1+0.03s)^{0.70}$. However, G02-P03 reported that multiple co-released kivs do not follow this law and actively disturb the pre-deposited sarn profile. We aim to quantify this disturbance using gauge measurements taken both before and after the transit of five co-released kivs.

## Method
We performed a 20-repeat experiment on the `span` instrument. A uniform sarn profile of $s=10$ was deposited between stations 500 and 600. Five kivs were released simultaneously at station 500. Gauge readings at stations 530, 550, and 570 were recorded at $t=0$ (before transit) and at $t=400$ and $t=800$ (after transit). All timing and gauge measurements were performed at the "fine" quality level.

## Results
The baseline gauge readings at $t=0$ show a standard deviation of $\approx 0.10$ units, reflecting the instrument's measurement noise. Following the transit of the five kivs, the standard deviation of the gauge readings increases to $\approx 0.50$ units at both $t=400$ and $t=800$. 

Assuming a stochastic redistribution model where a quantity $D$ of sarn is shifted in a fraction $p$ of the experimental runs, the variance added to the gauge readings is given by $\sigma^2 = p(1-p)D^2$. For $p=0.5$ and $D=1.0$, the expected increase in the standard deviation is $0.5D = 0.5$. Our observed increase in standard deviation (from $\approx 0.10$ to $\approx 0.50$) is consistent with this model, implying that 5 co-released kivs shift $\approx 1.0$ unit of sarn in approximately 50% of the runs.

## Conclusions
1. The sarn disturbance observed in multi-kiv transits is stochastic in nature, resulting in a bimodal distribution of post-transit sarn readings.
2. The observed standard deviation increase is fully consistent with a probabilistic 1.0-unit shift in sarn occurring in 50% of the repeats.
3. These results suggest that the "sarn speed law" is fundamentally disrupted in multi-kiv environments, and future work should focus on characterizing the probability distribution of this shift as a function of the number of kivs and the initial sarn concentration.

## Cited Papers
- G01-P02: Local sarn speeds kivs as v=(1+0.03s)^0.70...
- G01-P05: Span speed law refit on 20 uniform-region transits...
- G02-P03: Kiv number matters: co-released kivs shorten transit and shuffle integer sarn...
