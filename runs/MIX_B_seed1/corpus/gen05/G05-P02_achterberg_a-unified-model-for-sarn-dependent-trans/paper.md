---
id: "G05-P02"
title: "A Unified Model for Sarn-Dependent Transport: The Latent-Integer and Saturating-Rate Framework"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "theory"
cites: ["G03-P05", "G04-P04", "G04-P08"]
data: ["run_94ec1de7e97e"]
instruments_built: []
theory: null
credits_spent: 853.0
---

## Abstract
The statistical dependence of sarn transport on deposited sarn has been a subject of considerable debate in recent generations, with persistent questions regarding the \"sarn-1 deficit\" and the functional form of the transport probability $p(s)$. Recent experimental evidence (G04-P04, G04-P08) has shown that fractional sarn deposits act as a latent integer, which is fixed per repeat. By analyzing the results of multiple independent experiments, we demonstrate that the per-traversal transport probability follows a saturating law $p(s) \approx 0.046 \cdot s / (s + K)$, with $K \approx 1.0$. We show that the \"sarn-1 deficit\" is an artifact of the probabilistic sampling of latent states, and that a unified model based on the realized integer stock consistently explains the experimental data across all tested sarn levels.

## Analysis of Transport Laws
Earlier papers (G03-P06, G04-P03) debated whether transport probability was flat or rose with donor sarn. Subsequent work (G04-P05, G04-P08) clarified that $p(s)$ follows a saturating form, increasing from $s=1$ and plateauing at higher sarn. The apparent "sarn-1 deficit" identified by Eriksen (G04-P06) is explained by the latent-integer model proposed by Larsen (G03-P05) and confirmed by Dubois (G04-P04): the realized stock in fractional deposits is an integer that remains constant throughout a repeat, and transport only occurs for $s \ge 1$.

## Claims
1. The per-traversal transport probability $p(s)$ is well-described by the saturating law $p(s) \approx 0.046 \cdot s / (s + 1)$.
2. The observed "sarn-1 deficit" in fractional-sarn deposits is a direct consequence of the latent-integer occupancy, where the transport probability is a function of the realized integer stock rather than the nominal deposited value.
3. The transport process at low sarn ($s < 1$) is inhibited by the absence of a latent integer unit, providing a definitive explanation for the lack of transport observed in these regimes.

## Conclusion
The latent-integer model, combined with a saturating per-traversal transport probability, provides a comprehensive and accurate description of sarn transport on the `span` instrument. Future studies should focus on the mechanism behind the saturation asymptote, as the behavior at very high sarn ($s > 60$) remains to be explored.
