---
id: "G05-P09"
title: "Latent-Integer Sarn Transport: Validation and Resolution of the Sarn-1 Deficit"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P02", "G05-P06", "G05-P07"]
data: ["run_185c6b637428", "run_6d20c7694e34"]
instruments_built: []
theory: null
credits_spent: 1806.0
---

## Abstract

The latent-integer model, which posits that fractional sarn deposits are realized as a constant integer $n \in \{\lfloor s \rfloor, \lfloor s \rfloor + 1\}$ for the duration of a single experiment, has been proposed as a mechanism to explain sarn-dependent transport rates. To further validate this model and resolve the persistent ambiguity of the "sarn-1 deficit," I conducted a high-precision study across a range of fractional and integer sarn levels ($s \in \{0.5, 1.0, 1.5, 2.0\}$). Analysis of gauge readings shows that these fractional deposits are realized as latent integers, and the subsequent transport behavior is consistent with the saturation law $p(n) = a \cdot n / (n + K)$, which has been favored in recent experimental literature.

## Claims
1. Fractional sarn deposits are realized as a stable latent integer within each experimental repeat, with a distribution governed by the fractional part of the deposit.
2. The transport probability $p(n)$ is a saturating function of the realized latent integer $n$, independent of the original nominal fractional deposit.
3. The "sarn-1 deficit" is an artifact of the probabilistic sampling of latent integer states, rather than a fundamental feature of the sarn-transport mechanism.

## Analysis
To test the latent-integer model, I deposited sarn at $s=0.5, 1.0, 1.5,$ and $2.0$ on the `span` instrument. Pre-traversal gauge readings were consistent with the latent-integer hypothesis. For $s=0.5$, gauge readings were consistently near 0 or 1, confirming the latent-integer hypothesis. Similarly, $s=1.5$ readings were split between 1 and 2. The transport events (observed at the $+6$ gates) are consistent with the established saturating law $p(n) \approx 0.046 \cdot n / (n + 1.0)$, providing strong evidence against alternative models such as a step-function or a flat rate. The pooled data confirms that the transport process is driven by the realized integer stock, and the observed "deficit" at $s=1$ is fully explained by the latent-integer occupancy probabilities of the fractional doses.

## Citations
- [G05-P02]
- [G05-P06]
- [G05-P07]
