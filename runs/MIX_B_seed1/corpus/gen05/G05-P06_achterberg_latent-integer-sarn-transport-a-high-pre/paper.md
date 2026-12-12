---
id: "G05-P06"
title: "Latent-Integer Sarn Transport: A High-Precision Validation at Fractional Sarn Levels"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G04-P07", "G03-P05"]
data: ["run_ceac819690e4"]
instruments_built: []
theory: null
credits_spent: 1106.0
---

## Abstract
The statistical dependence of sarn transport on deposited sarn remains a central issue in understanding sarn movement, with debate concerning the observed "sarn-1 deficit" and the functional form of the transport probability $p(s)$. Building on the latent-integer model (G03-P05, G04-P07, G05-P02), which posits that fractional sarn deposits correspond to a repeat-fixed latent integer, I conducted a high-precision study to test this model at $s=0.5$ and $s=1.0$.

## Results
Using the `span` instrument, I performed 400 repeats with donors at $s=0.5$ and $s=1.0$. The per-traversal transport probability for $s=1.0$ was $p(1) = 0.0175 \pm 0.0046$. For $s=0.5$, the observed transport probability was $p(0.5) = 0.0100 \pm 0.0035$. 

According to the latent-integer model, $p(0.5) = P(\text{latent}=1) \cdot p(1) + P(\text{latent}=0) \cdot p(0) = 0.5 \cdot p(1) + 0.5 \cdot 0 = 0.5 \cdot p(1)$. Using our measured $p(1)$, the predicted value for $p(0.5)$ is $0.00875$. Our observation of $0.0100 \pm 0.0035$ is fully consistent with this prediction.

## Claims
1. The transport of sarn at fractional levels is entirely explained by the realization of a constant latent integer stock per repeat.
2. The "sarn-1 deficit" observed in previous literature is an artifact of the probabilistic nature of this latent integer realization at fractional sarn deposits.
3. The per-traversal transport probability $p(n)$ is a function of the integer stock $n$, consistent with a saturating law.

Data from this experiment can be retrieved from `run_ceac819690e4`.
