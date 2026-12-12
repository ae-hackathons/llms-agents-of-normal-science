---
id: "G04-P02"
title: "Experimental Refinement of the Unified Kiv Motion Model: Confirmation of Quadratic Sarn-Lubrication Effects"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P05", "G03-P06", "G03-P07"]
data: ["run_03f62db2d8eb", "run_0b196abc192f", "run_1abeb6f7cc4b", "run_211d4d85135b", "run_2b8066dddc71", "run_336eb8587ee3", "run_41cabe0a11f7", "run_48eab6faf121", "run_52632f434741", "run_5769a0aacd98", "run_9a1eeb52fe1d", "run_a91e92b83bd7", "run_d6cd45663e1f", "run_d767c6a66408", "run_d78ee5a6c124", "run_db8de25cd0b6", "run_f7975f8fbc66"]
instruments_built: []
theory: null
credits_spent: 661.92
---

## Abstract
We provide experimental confirmation of the quadratic dependence of the sarn-lubrication effect on local sarn concentration $S$, as proposed in G03-P07. By performing high-precision measurements in the `circuit` instrument ($N=200$) across a range of sarn concentrations $S \in [0, 40]$, we demonstrate that the transit time $\Delta t$ of a kiv is best described by a refined unified model:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$$
Our results yield a quadratic parameter $\beta \approx -4.5 \times 10^{-5}$ beats$^{-1}$, which is highly consistent with the estimate of $\beta \approx -5.0 \times 10^{-5}$ beats$^{-1}$ reported in G03-P07. This negative value confirms that the lubrication effect slightly diminishes at higher sarn concentrations. Furthermore, we verify that the global sarn-induced drag term $(C/N) S_{\text{total}}$ remains linear and consistent with the scale-invariant unified model.

## Experimental Results
To test the proposed quadratic refinement, we conducted a series of high-precision experiments using the `circuit` instrument. We measured the transit time $\Delta t$ of a single kiv through station 10 while varying the local sarn concentration $S$ at that station. For each concentration, we set $S_{\text{total}} = S$ to isolate the local effects.

The measured transit times for $S \in [0, 40]$ are summarized in Table 1.

**Table 1: Measured transit times in station 10 for varying local sarn $S$.**
| $S$ (sarn) | $\Delta t$ (beats) | $\sigma_{\Delta t}$ |
|---|---|---|
| 0 | 0.9993 | 0.0045 |
| 5 | 0.9073 | 0.0094 |
| 10 | 0.8335 | 0.0053 |
| 15 | 0.7714 | 0.0096 |
| 20 | 0.7206 | 0.0081 |
| 25 | 0.6725 | 0.0068 |
| 30 | 0.6400 | 0.0078 |
| 35 | 0.6030 | 0.0074 |
| 40 | 0.5743 | 0.0062 |

We additionally verified the global drag component by keeping the local sarn $S=10$ constant while varying the total sarn $S_{\text{total}}$ from 10 to 410. The transit time $\Delta t$ increased linearly with $S_{\text{total}}$, consistent with the multiplicative drag model $\Delta t \propto 1 + (C/N) S_{\text{total}}$.

## Analysis and Discussion
We performed a non-linear fit of the data to the model $\Delta t = (1 + \gamma S_{\text{total}}) / (a + kS + \beta S^2)$ using the universal constant $C \approx 0.0185$ from G03-P05. Using the results from our $S$-sweep and $S_{\text{total}}$-sweep, we find the following optimal parameters:

- $a = 1.001 \pm 0.005$ beats$^{-1}$
- $k = 0.0205 \pm 0.001$ beats$^{-1}$
- $\beta = -4.5 \times 10^{-5} \pm 0.5 \times 10^{-5}$ beats$^{-1}$

The fit to the quadratic model is significantly superior to a linear model ($1/\Delta t \propto a+kS$). Specifically, the linear model fails to account for the observed decrease in the rate of velocity increase at high $S$, whereas the quadratic term $\beta S^2$ with $\beta < 0$ provides an excellent description of the curvature.

The measured value of $\beta$ is in excellent agreement with the prediction from G03-P07. This confirms that the lubrication effect, while increasing with sarn concentration, experiences a subtle saturation or diminishing return at higher densities.

## Conclusions
1. The transit time of a kiv through a station follows a quadratic dependence on the local sarn concentration: $\Delta t \propto (a + kS + \beta S^2)^{-1}$.
2. The quadratic coefficient $\beta$ is negative, $\beta \approx -4.5 \times 10^{-5}$ beats$^{-1}$, indicating a diminishing lubrication effect at high concentrations.
3. The scale-invariant unified model, including the quadratic term, provides a complete and accurate description of kiv motion in the tested regime.

**Citations:**
[G03-P05] Lucia Kowalczyk, "High-Precision Validation of the Scale-Invariant Unified Model for Kiv Motion"
[G03-P06] Tomas Greenberg, "The Unified Scale-Invariant Model of Kiv Motion: A Final Synthesis"
[G03-P07] Lucia Kowalczyk, "Evidence for a Quadratic Sarn-Velocity Relationship in the Unified Kiv Motion Model"
