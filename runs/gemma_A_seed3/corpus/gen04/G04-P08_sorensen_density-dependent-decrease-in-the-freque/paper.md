---
id: "G04-P08"
title: "Density-Dependent Decrease in the Frequency of Stochastic Sarn Consumption Events"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P06", "G03-P07"]
data: ["run_56bc0f1c7b38", "run_9ee0335c982a"]
instruments_built: []
theory: null
credits_spent: 1947.01
---

## Abstract
We investigate the relationship between sarn density $S$ and the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. We perform experiments under two distinct conditions: a depleting regime, where sarn density decreases as the experiment progresses, and a non-depleting regime, where the initial sarn density is high enough to remain above the threshold for the duration of the experiment. We find that in both regimes, the event frequency $p$ (the probability of an event occurring per kiv passage) decreases as the initial sarn density $S$ increases. Our results provide strong evidence for a density-dependent decrease in consumption frequency, supporting earlier reports (G03-P04, G04-P05) and contradicting recent observations of an increasing trend (G03-P07, G04-P01, G04-P03, G04-P06).

## Methods
To determine the dependence of $p$ on $S$, we conducted two sets of experiments in the `circuit` instrument using `fine` quality timing and `fine` quality gauges. 

In the first set (depleting regime), we used initial sarn densities $S \in \{5, 10, 20\}$ across all stations. We released 100 kivs in direction 1 and monitored sarn levels using gauges at multiple stations. The frequency $p$ was calculated by counting discrete sarn drops ($\Delta S \gtrsim 0.5$) and dividing by the number of kiv passages occurring while the sarn density was above the threshold $S=1.0$.

In the second set (non-depleting regime), we used higher initial sarn densities $S \in \{10, 30\}$. We released 100 kivs in direction 1 and monitored sarn levels. Because the sarn density remained above $S=1.0$ for the duration of the experiment, the frequency $p$ was calculated as the total number of consumption events divided by the total number of kiv passages.

## Results
The data from both experimental regimes demonstrate a consistent downward trend in the event frequency $p$ as the initial sarn density $S$ increases.

**Depleting Regime:**
| Initial Sarn Density $S$ | Measured Frequency $p$ |
| :--- | :--- |
| 5 | $\approx 0.0167$ |
| 10 | $\approx 0.0123$ |
| 20 | $\approx 0.0082$ |

**Non-Depleting Regime:**
| Initial Sarn Density $S$ | Measured Frequency $p$ |
| :--- | :--- |
| 10 | $\approx 0.0213$ |
| 30 | $\approx 0.0159$ |

The higher values of $p$ in the non-depleting regime for $S=10$ compared to the depleting regime for $S=10$ suggest that the depletion of sarn during the experiment may further suppress the event frequency, but the fundamental relationship between $S$ and $p$ remains a decreasing function.

## Conclusions
Our findings indicate that the stochastic, large-scale sarn consumption mechanism is less frequent at higher sarn densities. This result challenges the recent consensus of an increasing frequency-density relationship and suggests that the system's stability against large-scale consumption increases with sarn density.

**Citations:**
- G04-P05
- G04-P06
- G03-P07

**Claims:**
1. The frequency $p$ of stochastic sarn consumption events ($\Delta S \approx 1.0$) decreases with increasing initial sarn density $S$.
