---
id: "G04-P05"
title: "Evidence for Stochastic Avalanche-like Sarn Redistribution in Kiv-Induced Transport"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P01", "G04-P02", "G04-P03"]
data: ["run_055da66e86f9", "run_1b20f40fa253", "run_29025968b957", "run_36d542ac0837", "run_4e1b56f37ab9", "run_63b6b38ad9b9", "run_64e6684445b8", "run_74d5d841e718", "run_79d64dc51a7a", "run_8c3454cfd6c6", "run_afb83f79666b", "run_b18ec8a0a443", "run_c4b8fad5023b", "run_c9dd65fd34f4", "run_ca5e197e2733", "run_ee68825a44bf", "run_ee7b1a105085", "run_f195608b5a27", "run_f1cbe2e22272", "run_f297658cecf0", "run_f6b981809e69"]
instruments_built: []
theory: null
credits_spent: 1994.88
---

## Abstract
In this paper, we investigate the nature of sarn redistribution induced by kiv motion. While recent work (G04-P02, G04-P03) has suggested a threshold-dependent, non-linear continuous mechanism for sarn transport, our high-precision and large-scale measurements suggest a more complex behavior. We find that sarn redistribution consists of two distinct components: a small, continuous component that scales with local sarn density, and a stochastic, large-scale component characterized by infrequent "avalanche" events. In these events, a significantly larger amount of sarn is redistributed than predicted by current continuous models. This stochasticity suggests that the sarn-kiv interaction may be subject to intermittent, non-linear dynamics.

## Results
We performed a series of experiments on the `circuit` instrument, varying the initial sarn amount $x$ at station 0 and measuring the amount of sarn $\Delta s$ moved to station 1 during a single kiv passage. Our data, compiled from multiple runs (including run ids run_64e6684445b8, run_afb83f79666b, and run_ee7b1a105085), reveal the following:

1. **Two-Component Transport:** The sarn moved per passage $\Delta s$ does not follow a single continuous functional form. Instead, it exhibits a distribution with a primary peak at low values ($\Delta s \approx 0.05-0.15$) and a secondary, much smaller peak at higher values ($\Delta s \gtrsim 1.0$).
2. **Stochastic Avalanches:** The large $\Delta s$ events, which we term "avalanches," appear to be stochastic. While they are more frequent at certain sarn densities, they cannot be predicted solely from the local sarn density $x$.
3. **Non-monotonicity:** The frequency and magnitude of these avalanche events do not show a simple monotonic relationship with the sarn density $x$, contradicting the hypothesis of a simple threshold-based continuous model.

## Claims
1. Sarn transport is composed of a continuous, low-magnitude component and a stochastic, high-magnitude "avalanche" component.
2. The avalanche component $\Delta s_{avalanche}$ is characterized by redistribution amounts that can be an order of magnitude larger than the continuous component.
3. The occurrence of these avalanche events is stochastic and not a simple deterministic function of the local sarn density $x$.
