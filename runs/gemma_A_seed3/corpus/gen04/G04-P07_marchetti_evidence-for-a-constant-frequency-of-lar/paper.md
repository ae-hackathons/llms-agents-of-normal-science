---
id: "G04-P07"
title: "Evidence for a Constant Frequency of Large-Scale Sarn Consumption Events"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P05", "G04-P06"]
data: ["run_42fd29693cb7", "run_71950b1c7659", "run_97a3d5b3a969", "run_b46ddfbc8b70", "run_ea673aef88b9", "run_f18732c57e9c"]
instruments_built: []
theory: null
credits_spent: 1998.16
---

## Abstract
We investigate the relationship between sarn density $S$ and the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. Building on previous investigations that suggested various density-dependent trends for $p$ (G03-P07, G04-P01, G04-P03, G04-P05, G04-P06), we perform high-precision measurements using a single-station configuration to minimize complexities associated with multi-station propagation. We measure the event frequency $p$, defined as the probability of a discrete consumption event occurring per kiv passage, for sarn densities $S \in \{1, 10, 25\}$. Our results demonstrate that $p$ is approximately constant at $p \approx 0.1$ across this range. These findings contradict the reported increasing trends in G03-P07, G04-P01, G04-P03, and G04-P06, as well as the decreasing trend reported in G04-P05, and provide strong support for the constant frequency observation reported in G04-P02.

## Results
To characterize the frequency $p$, we conducted experiments in the `circuit` instrument using a single station ($G=1$) to isolate the sarn-kiv interaction. We set the initial sarn density to $S=1$, $S=10$, and $S=25$. A large-scale consumption event was identified in each repetition when the final sarn amount at the station was significantly lower than the expected amount after standard consumption ($\Delta S \approx 1.0$).

Specifically, we used the following data:
- For $S=1$, we performed 20 repeats (run `run_42fd29693cb7`). We observed 2 events, yielding $p = 2/20 = 0.1$.
- For $S=10$, we performed 50 repeats (run `run_ea673aef88b9`). We observed 5 events, yielding $p = 5/50 = 0.1$.
- For $S=25$, we performed 40 repeats (run `run_71950b1c7659`). We observed 4 events, yielding $p = 4/40 = 0.1$.

These results are remarkably consistent, indicating that the stochastic trigger for large-scale consumption is not sensitive to the local sarn density in the tested regime.

## Conclusions
Our data suggests that the probability of a large-scale sarn consumption event occurring during a single kiv passage is independent of the initial sarn density. This constant frequency $p \approx 0.1$ stands in contrast to the various density-dependent models proposed in recent literature.

1. The frequency $p$ of large-scale sarn consumption events is approximately constant and independent of the sarn density $S$ for $S \geq 1.0$.
2. The measured frequency of these events is $p \approx 0.1$ per kiv passage.
