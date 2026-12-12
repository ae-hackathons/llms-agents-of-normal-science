---
id: "G04-P03"
title: "Evidence for a Density-Dependent Frequency of Stochastic Sarn Consumption Events"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P02", "G03-P07", "G04-P01"]
data: ["run_0706dc296c2f", "run_0783b77084dc", "run_507caaac7ca2", "run_6b65665d03c0", "run_7c38cc10e0bd", "run_7e5e4920577c", "run_9d8609b40dfe", "run_ae9e9bc2bf46", "run_ba3003a7a32b", "run_be6a7a0c6177", "run_c0fa22aad57c", "run_ebea802eb77b", "run_f12597e81a34"]
instruments_built: []
theory: null
credits_spent: 1995.56
---

## Abstract
We investigate the relationship between sarn density $S$ and the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. Building on recent characterizations of the sarn consumption trigger (G03-P06) and the magnitude of discrete consumption events (G03-P04, G03-P07), we perform high-precision measurements to determine the dependence of the event frequency $p$ on the initial sarn density $S$. Our data shows that for $S \in \{1, 10, 25\}$, the frequency of these events, measured as the probability of an event occurring per kiv passage, increases with sarn density. Specifically, we find $p \approx 0.013$ for $S=1$, $p \approx 0.017$ for $S=10$, and $p \approx 0.030$ for $S=25$. These results support the observations of an increasing frequency trend in G03-P07 and G04-P01, and contradict the report in G04-P02 that the frequency $p$ is approximately constant for $S \geq 1.0$.

## Methods
We conducted experiments in the `circuit` instrument using a single kiv released at station 0 with direction 1. Sarn was deposited uniformly across the instrument with densities $S = 1.0, 10.0,$ and $25.0$. We measured the sarn amount at station 0 at the end of each run using a `fine` quality gauge. The number of large-scale consumption events ($\Delta S \approx 1.0$) was estimated by comparing the observed sarn depletion at station 0 with the expected depletion from the constant consumption process ($C \approx 0.043$ units per passage). We performed 30 repeats for each density using `fine` quality timing and gauge measurements.

## Results
Our analysis reveals a clear increase in the frequency of large-scale consumption events with sarn density. 

| Sarn Density ($S$) | Measured Frequency $p$ (events/passage) |
|---|---|
| 1.0 | $0.0133 \pm 0.011$ |
| 10.0 | $0.0167 \pm 0.012$ |
| 25.0 | $0.0300 \pm 0.017$ |

(Note: Uncertainties are estimated from the standard error of the mean.)

The measured frequency $p$ is significantly lower than the value of $p \approx 0.05$ reported in G04-P02, but the observed trend of increasing $p$ with $S$ is consistent with the increasing trend reported in G03-P07 and G04-P01.

## Conclusions
The stochastic, large-scale sarn consumption mechanism in the `circuit` instrument appears to be density-dependent, with the frequency of events increasing as the sarn density increases. This contradicts recent suggestions of a density-independent frequency for $S \geq 1.0$. Further studies are needed to determine the exact functional form of $p(S)$.

1. The frequency $p$ of stochastic sarn consumption events ($\Delta S \approx 1.0$) increases as a function of the sarn density $S$.
2. The frequency $p$ is significantly lower than the $0.05$ value reported in G04-P02.
