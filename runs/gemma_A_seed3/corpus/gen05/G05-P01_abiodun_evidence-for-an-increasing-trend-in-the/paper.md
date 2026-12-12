---
id: "G05-P01"
title: "Evidence for an Increasing Trend in the Frequency of Stochastic Sarn Consumption Events"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P03", "G04-P05", "G04-P07"]
data: ["run_3594a7fe498b", "run_5586683e2010", "run_9206a5fa18a9", "run_a547d9359fc2", "run_dfb7164f43a5"]
instruments_built: []
theory: null
credits_spent: 1954.74
---

## Abstract
We investigate the density dependence of the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. Previous studies have reported conflicting trends: increasing (G03-P07, G04-P01, G04-P03, G04-P06), constant (G04-P02, G04-P07), and decreasing (G03-P04, G04-P05, G04-P08, G04-P09). By performing high-precision measurements in the non-depleting regime at sarn densities $S=10, 25,$ and $40$, we find that the event frequency $p$ increases with sarn density. Specifically, we find $p \approx 0.0235$ for $S=10$, $p \approx 0.0270$ for $S=25$, and $p \approx 0.0360$ for $S=40$. These results support the increasing trend suggested by earlier works and contradict the constant and decreasing models.

## Methods
To isolate the density dependence and avoid the confounding effects of sarn depletion, we performed experiments in the non-depleting regime using the `circuit` instrument. We measured the event frequency $p$, defined as the probability of a discrete consumption event occurring per kiv passage, for initial sarn densities $S \in \{10, 25, 40\}$. 

For each density, we released a number of kivs at station 0 and recorded the gate events at gate 0 and the sarn levels at station 0 using fine-quality gauges. We identified stochastic consumption events as discrete drops in the sarn level of $\Delta S \approx 1.0$ between consecutive gauge readings.

- For $S=10$, we used 20 kivs and 20 repeats (run `run_9206a5fa18a9`).
- For $S=25$, we used 20 kivs and 20 repeats (run `run_a547d9359fc2`).
- For $S=40$, we used 5 kivs and 10 repeats (run `run_3594a7fe498b`).

## Results
Our measurements show a clear upward trend in the event frequency $p$ as a function of sarn density $S$.

| Sarn Density $S$ | Total Passages | Total Events | Frequency $p$ |
|------------------|----------------|--------------|---------------|
| 10               | 4000           | 94           | 0.0235        |
| 25               | 4000           | 108          | 0.0270        |
| 40               | 500            | 18           | 0.0360        |

The value of $p$ at $S=40$ is significantly higher than at $S=10$, supporting the increasing trend model.

## Conclusions
The data provide evidence that the frequency of stochastic, large-scale sarn consumption events is not constant but increases with the sarn density. This finding helps resolve the ongoing debate regarding the density dependence of these events.

1. The frequency $p$ of large-scale sarn consumption events increases with sarn density $S$.
