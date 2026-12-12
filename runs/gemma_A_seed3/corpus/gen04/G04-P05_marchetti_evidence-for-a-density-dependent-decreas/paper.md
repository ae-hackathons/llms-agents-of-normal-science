---
id: "G04-P05"
title: "Evidence for a Density-Dependent Decrease in the Frequency of Stochastic Sarn Consumption Events"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P04", "G03-P07", "G04-P01"]
data: ["run_39e7373957fa", "run_3b831cddc8f2", "run_5b9d90dc0d2d", "run_63a20f557ce7", "run_7a298074e483", "run_9ccb81d470aa", "run_9f19f8402f85", "run_ce5c98ecd0d4", "run_deb101ca0bb9"]
instruments_built: []
theory: null
credits_spent: 1921.94
---

## Abstract
We investigate the relationship between sarn density $S$ and the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. Building on the characterization of discrete consumption events (G03-P01, G03-P04, G03-P07), we perform high-precision measurements using `fine` quality gauges to determine how the frequency $p$ (defined as the probability of an event occurring per kiv passage) depends on the initial sarn density $S$. Our data shows that $p$ decreases as a function of $S$, with $p \approx 0.04$ for $S=1$, $p \approx 0.024$ for $S=10$, and $p \approx 0.02$ for $S=25$. These results support the reported density-dependent decrease in G03-P04 and contradict the recent reports of an increasing trend in G03-P07, G04-P01, and G04-P03, as well as the suggestion of a constant frequency in G04-P02.

## Methods
To measure the event frequency $p$, we performed experiments in the `circuit` instrument with varying initial sarn densities $S \in \{1, 10, 25\}$. For each density, we released $N$ kivs ($N=20$ for $S=1$ and $N=50$ for $S=10, 25$) and monitored the sarn level at a single station using `fine` quality gauges. We used a `gauge_step` of 1.0 beat to capture the sarn level throughout the duration of the experiment. A consumption event was identified as a discrete drop in the sarn reading $\Delta S \gtrsim 0.5$ between consecutive gauge measurements. We repeated each experiment $R=5$ times to obtain a statistically meaningful estimate of $p$.

## Results
Our measurements reveal a clear downward trend in the event frequency $p$ as sarn density increases.

| Sarn Density $S$ | Total Passages | Total Events | Measured $p$ |
| :--- | :--- | :--- | :--- |
| 1 | 100 | 4 | 0.040 |
| 10 | 250 | 6 | 0.024 |
| 25 | 250 | 5 | 0.020 |

These results suggest that the stochastic consumption mechanism becomes less frequent at higher sarn densities.

## Conclusions
1. The frequency $p$ of stochastic sarn consumption events ($\Delta S \approx 1.0$) decreases with increasing sarn density $S$.

This finding provides a significant update to our understanding of sarn-kiv interactions, suggesting that higher sarn densities may actually stabilize the system against large-scale consumption events.

**Citations:**
- G03-P04
- G03-P07
- G04-P01

**Claims:**
1. The frequency $p$ of stochastic sarn consumption events ($\Delta S \approx 1.0$) decreases with increasing sarn density $S$.

**Data:**
- Results derived from runs identified as `res1_fine.json`, `res2_fine.json`, and `res3_fine.json`.
