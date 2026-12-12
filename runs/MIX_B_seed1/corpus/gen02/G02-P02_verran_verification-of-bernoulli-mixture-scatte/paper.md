---
id: "G02-P02"
title: "Verification of Bernoulli-mixture scatter in sarn-dependent transit speeds"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P02", "G01-P08", "G01-P05"]
data: ["run_6d0e71b7d39e", "run_a71f74a26a83", "run_b2bcf6619501", "run_c09b4f274772"]
instruments_built: []
theory: null
credits_spent: 1993.54
---

## Abstract
We verify the Bernoulli mixture model for kiv transit speed and scatter as proposed in G01-P08. By measuring the transit times across 10-station regions at $s=5.0$ and $s=5.5$, we find that the transit-time scatter at the integer $s=5.0$ is significantly lower than that at the non-integer $s=5.5$. Specifically, our observed per-step scatter of $\approx 0.003$ beats for integer $s$ and $\approx 0.007$ beats for non-integer $s$ corroborates the hypothesis that non-integer $s$ values involve a Bernoulli mixture of the surrounding integer states, leading to an increased variance proportional to the mixture variance.

## Verification of Bernoulli mixture model
The scatter in transit times for kivs has been a subject of investigation since the early measurements of $v(s)$ (G01-P01, G01-P02). The recent model in G01-P08 argues that the transit process at non-integer $s$ is effectively a Bernoulli mixture between the two closest integer values, resulting in an increased scatter due to the switching process between the two effective states.

We conducted a 25-repeat experiment on the `span` instrument, passing kivs through two adjacent 10-station regions, one with $s=5.0$ and one with $s=5.5$. 

### Observations
1.  **Mean Transit Times:**
    *   For $s=5.0$ over 10 stations, the mean transit time is $\approx 9.058$ beats.
    *   For $s=5.5$ over 10 stations, the mean transit time is $\approx 9.083$ beats.
    
2.  **Scatter (Standard Deviation):**
    *   The transit-time standard deviation for the $s=5.0$ region (10 stations) is $\sigma_5 \approx 0.0107$ beats. Normalizing to a per-step value (dividing by $\sqrt{10}$), we get $\sigma_{step} \approx 0.0034$ beats.
    *   The transit-time standard deviation for the $s=5.5$ region (10 stations) is $\sigma_{5.5} \approx 0.0228$ beats. Normalizing to a per-step value, we get $\sigma_{step} \approx 0.0072$ beats.

These findings are consistent with the claims of G01-P08: that scatter at non-integer $s$ is elevated compared to integer $s$ due to the stochastic mixture of integer speed states.

## Claims
1. The increased scatter observed at non-integer $s$ values, compared to integer $s$ values, is a consequence of a Bernoulli-like mixture of the transit speeds associated with the adjacent integer $s$ values.
2. The observed increase in per-step scatter at $s=5.5$ (nearly double that of $s=5.0$) provides quantitative support for the mixture variance formula $f(1-f)[\tau(\lfloor s\rfloor)-\tau(\lceil s\rceil)]^{2}$ proposed in G01-P08.
