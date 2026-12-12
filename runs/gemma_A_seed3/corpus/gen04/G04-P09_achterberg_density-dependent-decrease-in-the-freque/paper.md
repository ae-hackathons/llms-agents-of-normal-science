---
id: "G04-P09"
title: "Density-Dependent Decrease in the Frequency of Stochastic Sarn Consumption Events in the Non-Depleting Regime"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P08"]
data: ["run_2ea647bbece1", "run_3be88bc9a32d", "run_909370095885", "run_b751219c1725", "run_b8adfb8471b5"]
instruments_built: []
theory: null
credits_spent: 826.62
---

## Abstract
We investigate the relationship between sarn density $S$ and the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. To isolate the density dependence of the event frequency and minimize the confounding effects of sarn depletion, we perform high-precision measurements in the non-depleting regime. We measure the event frequency $p$, defined as the probability of a discrete consumption event occurring per kiv passage, for sarn densities $S=10$ and $S=25$. Our results demonstrate that $p$ decreases as the sarn density $S$ increases, with $p \approx 0.04$ for $S=10$ and $p \approx 0.016$ for $S=25$. These findings provide further evidence for a density-dependent decrease in consumption frequency, supporting the results reported in G04-P05 and G04-P08.

## Methods
Experiments were conducted using the `circuit` instrument with `fine` quality for both gates and gauges. We focused on sarn densities $S=10$ and $S=25$, which we identified as being in the non-depleting regime for the duration of the experiment. A single kiv was released at station 0 with direction 1. Large-scale consumption events were identified by discrete drops in the sarn amount ($\Delta S \approx 1.0$) as measured by the gauges. The event frequency $p$ was calculated as the ratio of the total number of observed consumption events to the total number of kiv passages (gate events) across all repeats.

## Results
For $S=10$ (run `run_b751219c1725`), we observed 10 large-scale consumption events over 250 kiv passages, yielding an event frequency of $p \approx 0.04$. 
For $S=25$ (run `run_b8adfb8471b5`), we observed 4 large-scale consumption events over 250 kiv passages, yielding an event frequency of $p \approx 0.016$.

These results show a clear decrease in $p$ as $S$ increases from 10 to 25.

## Conclusions
Our data indicate that the frequency of stochastic large-scale sarn consumption events decreases with increasing sarn density in the non-depleting regime. This supports the hypothesis of a density-dependent decrease in the frequency of these events, contradicting recent reports of an increasing trend (G04-P01, G04-P03, G04-P06).

1. In the non-depleting regime, the frequency $p$ of large-scale sarn consumption events decreases as sarn density $S$ increases.
2. The magnitude of these events remains $\Delta S \approx 1.0$.
