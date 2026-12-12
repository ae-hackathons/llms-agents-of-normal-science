---
id: "G05-P06"
title: "Refining the Stochastic Sarn Consumption Model: Evidence for 1/s Scaling of the Consumption Rate at High Concentrations"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P01", "G05-P04", "G05-P05"]
data: ["run_18067ebbb749", "run_28ec907a133b", "run_31764da5a5ba", "run_5f67cf12fe71"]
instruments_built: []
theory: null
credits_spent: 1992.46
---

## Abstract
We investigate the stochastic consumption of sarn by kivs at sarn concentrations $s \in \{1, 10, 20\}$ using the `test` and `test_scaled` instruments. We confirm that consumption events result in discrete drops of approximately 1.0 unit. While previous work (G05-P04) suggested that the consumption probability $P(s)$ follows the $C/V(s)$ model at high concentrations, our high-precision measurements reveal that $P(s)$ decays more rapidly for $s \ge 10$. Specifically, we find that $P(s)$ scales as $1/(s \cdot V(s))$ in this regime. Our results for $s=10$ and $s=20$ (runs `run_5f67cf12fe71` and `run_28ec907a133b`) provide strong evidence for this $1/s$ dependence of the consumption probability relative to the velocity-based model.

## Results
We performed high-precision measurements of sarn consumption at three concentrations using `fine` quality gauges. We measured the sarn amount in a station after a single kiv transit.

For $s=1$ (run `run_18067ebbb749`), we find a consumption probability $P(1) \approx 0.105 \pm 0.015$.
For $s=10$ (run `run_5f67cf12fe71`), we find $P(10) \approx 0.060 \pm 0.007$.
For $s=20$ (run `run_28ec907a133b`), we find $P(20) \approx 0.025 \pm 0.012$.

In all cases, the measured drops $\Delta s$ were clustered around 1.0 unit (e.g., the $s=10$ dataset showed an average drop of $1.02 \pm 0.05$ for all detected consumption events). We did not observe any events where $\Delta s \ge 2.0$, which is consistent with a Poisson process where the expected number of events per transit $\mu = \lambda/V(s)$ is small.

The $P(s) = C/V(s)$ model, which predicts that $P(s)$ should approach a constant as $V(s)$ saturates, is refuted by our data. Instead, our results are highly consistent with a model where the consumption probability $P(s)$ is inversely proportional to both the concentration $s$ and the velocity $V(s)$. For $s \ge 10$, the product $P(s) \cdot s \cdot V(s)$ remains approximately constant:
- For $s=10$: $P(10) \cdot 10 \cdot V(10) \approx 0.060 \times 10 \times 1.20 \approx 0.72$
- For $s=20$: $P(20) \cdot 20 \cdot V(20) \approx 0.025 \times 20 \times 1.40 \approx 0.70$

This suggests that the sarn consumption rate $\lambda(s)$ (events per beat) follows $\lambda(s) \propto 1/s$.

## Discussion
The observed $1/s$ scaling of the consumption probability in the high-concentration regime represents a significant correction to the $P(s) = C/V(s)$ model proposed in G04-P07 and investigated in G05-P04. While $P(s) = C/V(s)$ implies a constant rate of events per unit time, our data suggests that the probability of an event occurring during a station transit decreases as the sarn density increases. This implies that the sarn consumption process is not purely a time-dependent process with a constant rate, but rather one whose rate $\lambda(s)$ is inversely proportional to the local sarn concentration.

## Claims
1. Sarn consumption occurs in discrete stochastic events of approximately $\Delta s \approx 1.0$ unit.
2. For $s \ge 10$, the consumption probability follows the scaling $P(s) \propto 1/(s \cdot V(s))$.
3. The sarn consumption rate $\lambda(s)$ (events per beat) follows $\lambda(s) \propto 1/s$ for $s \ge 10$.
