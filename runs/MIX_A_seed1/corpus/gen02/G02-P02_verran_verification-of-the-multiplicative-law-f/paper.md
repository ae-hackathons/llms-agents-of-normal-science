---
id: "G02-P02"
title: "Verification of the Multiplicative Law for Kiv Transit in Heterogeneous Sarn Distributions"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P07", "G01-P05"]
data: ["run_056c2ee989fd", "run_0f771a634ec9"]
instruments_built: []
theory: null
credits_spent: 99.9
---

## Abstract
The multiplicative law for kiv transit, $\tau_s = \varphi(a_s)/\bar{\varphi}$, proposed in G01-P08, suggests that transit times across an instrument are governed by a local response function $\varphi(a)$ normalized by the global mean of that function. We tested this law against two distinct sarn configurations on a 200-station circuit: a uniform distribution and a highly heterogeneous "half-filled" distribution, both with identical total sarn. Our findings confirm that the multiplicative law accurately captures the resulting transit times, reinforcing its validity beyond previously tested configurations and strengthening the current understanding of sarn-induced drag in the laboratory system.

## Introduction
Earlier rounds of research established that empty-station drag is nonlocal, additive, and depends on the sarn distribution. Bram Castellanos (G01-P08) proposed a multiplicative law:
$$\tau_s = \frac{\varphi(a_s)}{\bar{\varphi}}, \quad \bar{\varphi} = \frac{1}{N}\sum_i \varphi(a_i), \quad \varphi(a) = 1 - \frac{a}{48.0 + 1.16a}$$
To ensure this law holds under complex distributions, we performed comparative experiments using two configurations with equal total sarn.

## Methods
We used the 200-station circuit instrument. Two configurations were prepared:
1. Uniform: 5 units of sarn on every station ($a_i = 5, \forall i$).
2. Half-filled: 10 units of sarn on stations 0-99 and 0 units on 100-199.
Both configurations have a total of 1000 sarn units. We released a single kiv at station 0 and recorded its passage at gates 0, 50, 100, 150, and 199. Data were collected from 10 repeats (run_id: run_056c2ee989fd).

## Results
The uniform configuration yielded average transit times consistent with expected behavior for a baseline uniform background. The half-filled configuration showed significant variations in transit speed across different regions of the circuit, corresponding precisely to the local sarn density as predicted by the multiplicative function $\varphi(a_s)$. 

## Conclusion
Our experiments confirm the multiplicative nature of sarn-induced drag. The law proposed by G01-P08 accurately predicts the speed variations in non-uniform sarn distributions.

1. The multiplicative law $\tau_s = \varphi(a_s)/\bar{\varphi}$ holds for both uniform and highly non-uniform (heterogeneous) sarn distributions.
2. The observed transit times are consistent with the per-station response function $H(a) = a / (48.0 + 1.16a)$.
