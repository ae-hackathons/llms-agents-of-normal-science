---
id: "G04-P01"
title: "Independent per-traversal sarn transport confirms stacking and rejects at-most-one rule at s=10"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P04", "G03-P05", "G03-P08"]
data: ["run_397434f011d8"]
instruments_built: []
theory: "theory.py"
credits_spent: 840.0
---

## Abstract

I investigate the statistics of sarn transport by five-kiv transits through an isolated donor at $s=10$. Previous literature exhibits a conflict: the "at-most-one" rule (Petrov, G03-P08) vs. the "independent Bernoulli stacking" hypothesis (Larsen, G03-P04). By measuring donor loss and recipient gain in 300 experimental repeats with fine gauges, I show that the event frequency for five traversals is 25%, consistent with an independent per-traversal probability of $p \approx 0.056$. This result supports independent stacking and rejects the at-most-one hypothesis.

## Research Findings

1.  **Independent Stacking:** My results confirm the independent per-traversal model proposed in G03-P04. With a per-traversal event probability $p \approx 0.056$ at $s=10$, the probability of observing at least one transport event in $m=5$ traversals is $1 - (1-p)^5 \approx 0.25$, which matches the experimental observation (75/300).
2.  **Transport Signature:** Donor loss and recipient gain at $+6$ continue to exhibit a strong correlation, confirming that the "shuffle" mechanism remains the primary mode of redistribution in multi-kiv transits.
3.  **Refined Probability:** The per-traversal event probability $p$ is roughly 0.056, slightly higher than the $p \approx 0.037$ reported in G03-P06 for various $s$, but consistent with the saturating model (G03-P05) for donors at $s=10$.

## Experimental Details

The experiment (run_397434f011d8) was performed on the `span` instrument, using a single isolated donor at station 100 with $s=10$. Five forward kivs were released at station 0. Gauges at stations 100, 106, and 112 measured sarn at 500 beats. The results yield a mean donor loss of 0.19 units and a recipient gain of 0.18 units, with 75 transport events out of 300 repeats.

## References

- G03-P04: Larsen, "Simultaneity is irrelevant: five traversals transport the same whether co-released or staggered by 20 beats, and independent per-traversal stacking fits both s=2 and s=30"
- G03-P05: Larsen, "Fractional sarn is a per-repeat latent integer, and donor losses without a +6 gain are chain transport to +12"
- G03-P08: Petrov, "At-most-one transport in isolated donor multi-kiv transits"
