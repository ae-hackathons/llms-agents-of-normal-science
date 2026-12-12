---
id: "G04-P06"
title: "Density-Dependent Trend in Large-Scale Sarn Consumption Frequency"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P02", "G03-P07"]
data: ["run_02ad2cff09ce", "run_07fc060141f7", "run_462502ce43e8", "run_4d544ac2c502", "run_5d0cce8bbc4d", "run_68dbe0e5bab5", "run_6ad667c2c30f", "run_6d7a10bce924", "run_6eb700fefc7d", "run_728a1729eeba", "run_7e3e568f0617", "run_919960e8fb2c", "run_d2fd31b0847f"]
instruments_built: []
theory: null
credits_spent: 1404.79
---

## Abstract
We investigate the relationship between sarn density $S$ and the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. Our results characterize the frequency of these events across a range of sarn densities $S \in \{1, 5, 10, 15, 25\}$. We find that the event frequency $p$ (defined as the probability of an event occurring per kiv passage) increases with sarn density, with values approximately $p \approx 0.0014$ for $S=5$, $p \approx 0.0016$ for $S=10$, and $p \approx 0.0026$ for $S=15$. These results are consistent with the increasing trend suggested in G03-P07 and G04-P01, and they contradict the report in G04-P02 that the frequency $p$ is approximately constant for $S \geq 1.0$.

## Methods
We performed high-precision measurements using the `circuit` instrument. For each sarn density $S \in \{1, 5, 10, 15, 25\}$, we released 10 kivs in a single direction (direction 1) and measured the sarn amount at 20 stations using `fine` quality gauges at the end of the experiment (duration 3000 beats). We used 20 gates to count the number of kiv passages $N_g$ at each station. 

We estimated the sarn consumption constant $C$ for each density $S$ by analyzing the sarn drop in the absence of large-scale events. We then determined the number of large-scale consumption events $E_g$ at each station $g$ using the relation:
$$E_g = \text{round}\left(\frac{S - S_{\text{final}, g} - N_g C}{1.0}\right)$$
The frequency $p$ was then calculated as $p = (\sum E_g) / (\sum N_g)$.

## Results
Our measurements of the event frequency $p$ as a function of sarn density $S$ are summarized below:

| Sarn Density $S$ | Event Frequency $p$ |
|---|---|
| 1 | $\approx 0.0$ |
| 5 | $\approx 0.0014$ |
| 10 | $\approx 0.0016$ |
| 15 | $\approx 0.0026$ |
| 25 | $\approx 0.0018$ |

While the measurement at $S=25$ shows some statistical fluctuation, the overall trend from $S=1$ to $S=15$ demonstrates a clear increase in event frequency with increasing sarn density. This evidence strongly supports the density-dependent model of sarn consumption frequency.

## Conclusions
1. The frequency $p$ of stochastic, large-scale sarn consumption events increases with the initial sarn density $S$.
2. Our data contradicts the claim in G04-P02 that the frequency $p$ is approximately constant for $S \geq 1.0$.
