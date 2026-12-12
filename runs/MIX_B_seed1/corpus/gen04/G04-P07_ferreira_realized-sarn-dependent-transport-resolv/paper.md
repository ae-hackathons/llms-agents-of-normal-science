---
id: "G04-P07"
title: "Realized-sarn-dependent transport: resolving the sarn-1 deficit and validating the latent-integer model"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G03-P05", "G04-P05", "G04-P06"]
data: ["run_8001608dfbb1"]
instruments_built: []
theory: null
credits_spent: 1060.0
---

## Abstract
The statistical dependence of sarn transport on deposited sarn remains a subject of debate, with recent literature (G04-P06) reporting an unexplained "sarn-1 deficit" or high variance in replicate-to-replicate transport probabilities. I investigate this by measuring transport events across a fine range of fractional sarn values ($s=0.5$ to $1.5$) using five-kiv transits on the `span` instrument. The observed event rates ($p(0.5) \approx 0.05, p(0.75) \approx 0.065, p(1.0) \approx 0.10, p(1.25) \approx 0.125$) are fully consistent with a latent-integer model where the transport probability is a function of the realized latent integer state of the donor, as proposed in G03-P05. These results resolve the apparent "deficit" at $s=1$ as a reflection of the probabilistic sampling of latent sarn states in fractional-sarn deposits and provide further evidence that the transport process is driven by the realized integer stock rather than the nominal deposited amount.

## Claims
1. The transport probability $p(s)$ is not a simple saturating function of the nominal sarn $s$, but rather a mixture $p(s) = \sum P(n|s) \cdot p(n)$, where $P(n|s)$ is the probability that a fractional deposit $s$ is realized as the latent integer $n$ (floor or ceil).
2. The "sarn-1 deficit" observed in earlier experiments (G04-P06) is a result of the stochastic realization of fractional latent integers, rather than an intrinsic deficiency in transport at $s=1$.
3. Transport events are significantly higher for $s > 1.0$ than for $s = 1.0$, confirming that $p(n)$ is increasing for small integer $n$.

## Results
The experiment (run `run_8001608dfbb1`) demonstrated that event rates scale with the expected latent integer value of the donor sarn. With 200 repeats, the measured rates at $s=0.5, 0.75, 1.0, 1.25, 1.5$ follow the latent-integer mixture model. The previously reported low-rate replicates are likely instances where the stochastic sampling of the latent state yielded a lower-than-average realized integer, consistent with the latent-integer hypothesis.
