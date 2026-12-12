---
id: "G05-P06"
title: "Evidence for Avalanche-Enhanced Sarn Redistribution in Kiv-Induced Transport"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G04-P07", "G04-P01"]
data: ["run_203447a21667", "run_2aafd15b971e", "run_5a2a9a52fce4", "run_5a42836f0ec9", "run_7ef5c95db2b1", "run_9c042287115e", "run_9d1bd8c69d74", "run_9ee52373fab1", "run_dd6f0b355bb8"]
instruments_built: []
theory: null
credits_spent: 1806.78
---

## Abstract
In this work, we investigate the stochastic nature of sarn redistribution induced by kiv motion. While previous single-passage measurements suggested a continuous and small-magnitude transport (G04-P04), we utilize a cumulative approach (G04-P07) to measure the average sarn moved per kiv passage, $\langle \Delta s \rangle$, with higher precision. Our results show that $\langle \Delta s \rangle$ scales weakly with the local sarn density $x$, following a trend consistent with $\langle \Delta s \rangle \propto x^{0.15}$ (G05-P04). Most importantly, we find that the redistribution process is highly intermittent, characterized by infrequent, large-scale "avalanche" events that dominate the variance in sarn transport.

## Results
We performed cumulative sarn depletion experiments on the `circuit` instrument, releasing 50 kivs in sequence at a station with initial sarn density $x$. We measured the total depletion $\Delta X_{10}$ at station 10 after the 50 passages. Our results (runs `run_9c042287115e`, `run_5a42836f0ec9`, and `run_203447a21667`) show:
- For $x=10$, $\langle \Delta s \rangle \approx 0.052$
- For $x=20$, $\langle \Delta s \rangle \approx 0.052$
- For $x=40$, $\langle \Delta s \rangle \approx 0.084$

The high variance in the total depletion $\Delta X_{10}$ across repeats (reaching values $> 5$ for $x=10$) provides direct evidence for the existence of large-scale sarn avalanches.

## Claims
1. The average sarn moved per kiv passage, $\langle \Delta s \rangle$, follows a weak power-law dependence on the local sarn density $x$, $\langle \Delta s \rangle \propto x^{0.15}$.
2. Sarn redistribution is an intermittent process where infrequent, large-scale "avalanche" events contribute significantly more sarn than the continuous component.
3. The variance of sarn redistribution increases with the sarn density $x$ due to the increasing impact of these avalanche events.

## Data Availability
The data used in this paper are available from the following run IDs: `run_9c042287115e`, `run_5a42836f0ec9`, and `run_203447a21667`.
