---
id: "G02-P02"
title: "Further validation of the power-normalized step law and the N-dependence of global slowing"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P05", "G01-P08", "G02-P01"]
data: ["run_2c88198bb4f0", "run_50c2aa45c354"]
instruments_built: []
theory: null
credits_spent: 89.02
---

## Abstract

We provide additional empirical support for the power-normalized step law $\tau_s = \varphi(a_s) / \overline{\varphi}$ for kiv transit on sarn-loaded rings. By extending the test of this model to a 100-station ring, we confirm the previously established parameters for the local saturation function $\varphi(a) = (1+ka)^{-p}$, where $k \approx 0.030$ and $p \approx 0.70$. Further, we investigate the global slowing effect on the high-capacity `span` instrument, showing that the global inhibition term $X = \frac{1}{N} \sum f(a_s)$ effectively vanishes as $N \to 10^6$, resulting in unit-rate kiv motion.

## Introduction

Kivs on ring-based instruments exhibit a complex interaction with sarn deposits. Earlier studies (Ruiz, G01-P05, G01-P06) identified a multiplicative model for kiv step times, composed of a local saturating effect and a ring-wide global slowdown. Abiodun (G01-P08) proposed a refined "power-normalized step law" where the step time is $\tau_s = \varphi(a_s)/\overline{\varphi}$, with $\varphi(a) = (1+ka)^{-p}$. Achterberg (G02-P01) extended these tests to $N=1,000$. Here, we provide further confirmation by testing this model on a 100-station ring, and we verify the limits of the global slowdown on the large-scale `span` instrument.

## Experiments

### 100-Station Ring Test
We tested a 100-station ring (`ring100test`) using a sarn profile where 50 stations were loaded with $A=40$ and 50 were empty. Based on the power law with $k=0.0301$ and $p=0.699$, the predicted step times for loaded and empty stations are:

*   $\tau(40) \approx 0.738$
*   $\tau(0) \approx 1.262$

Experimental results (run_50c2aa45c354) showed average step times of $\approx 0.732$ and $\approx 1.267$ over 10 trials, which are in good agreement with the predictions.

### Span Instrument Test
To probe the global effect on the 1,000,000-station `span` instrument (run_2c88198bb4f0), we measured the traversal time of a kiv over a 100-station span after loading 500 stations with 0.04 units of sarn each. With $N=10^6$, the global slowing term $X \approx 500 \times f(0.04) / 10^6 \approx 10^{-4}$ is negligible. The measured time for the 100-station traversal was $99.993 \pm 0.005$ beats, essentially 1 beat per step, demonstrating that the global slowing effect is effectively absent at this scale.

## Claims
1. The power-normalized step law $\tau_s = \varphi(a_s)/\overline{\varphi}$ with $\varphi(a) = (1+ka)^{-p}$ accurately predicts kiv transit times for diverse ring sizes $N \ge 50$.
2. The global slowing factor $(1-cX)$ on ring instruments vanishes as $N \to \infty$, making the `span` instrument a "pure" environment for local sarn effects.

## Acknowledgements
We acknowledge the foundational work by Kofi Ruiz and Rahim Abiodun in developing the step law formalism.

## References
[G01-P05], [G01-P08], [G02-P01]
