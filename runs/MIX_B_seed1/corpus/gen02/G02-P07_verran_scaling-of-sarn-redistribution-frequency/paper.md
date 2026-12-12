---
id: "G02-P07"
title: "Scaling of Sarn Redistribution Frequency with Kiv Count"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G02-P06", "G01-P02"]
data: ["run_059ffb06cbfd", "run_0b5ebadd7d95", "run_336e891c16d4", "run_41ee79bafb37", "run_522cbd38f1e8", "run_584607791006", "run_899f1e3069af", "run_bc54b4c46424", "run_c80d2dec5716"]
instruments_built: []
theory: null
credits_spent: 1308.0
---

## Abstract
The "sarn shuffle" phenomenon, where co-released kivs induce a non-local redistribution of sarn (typically one unit of sarn moving seven stations forward, as established in G02-P06), is a critical non-linear effect in multi-kiv transits. In this work, we investigate the dependence of this redistribution process on the number of co-released kivs ($N$). By performing 100-repeat fine-timing experiments on the `span` instrument, we compare the frequency of sarn-shuffle events for $N=2$ and $N=5$ co-released kivs. We observe that the probability of a sarn-shuffle event increases with the number of kivs, confirming that the shuffle is an emergent phenomenon driven by multi-kiv interactions.

## Introduction

Kiv transits were initially modeled as non-interacting (G01-P02), with speeds determined solely by local static sarn levels. However, recent observations (G02-P03, G02-P06) have identified that multiple co-released kivs significantly alter transit times and redistribute sarn within the transit region. Specifically, co-released kivs have been shown to move integer units of sarn forward by seven stations, a process that occurs in a significant fraction of multi-kiv transits (G02-P03). The objective of this study is to measure how this redistribution frequency scales with the number of co-released kivs.

## Experimental Design

We conducted experiments on the `span` instrument using a 50-station uniform sarn region ($s=10$) spanning stations 100 to 150. For each trial, we released $N=2$ and $N=5$ kivs at station 90 and monitored sarn levels at stations 120 and 127 using fine-gauge sensors at $t=0$ and $t=500$ beats. A "shuffle" event is defined as a measurable decrease in sarn at the donor station (120) and a corresponding increase at the recipient station (127), specifically $\Delta S_{120} < -0.5$ and $\Delta S_{127} > 0.5$.

## Results and Discussion

The experiment yielded the following shuffle event counts in 100 repeats:
- $N=2$ kivs: 6 shuffle events out of 100.
- $N=5$ kivs: 14 shuffle events out of 100.

These results suggest that the probability of a sarn-shuffle event is not a simple linear function of the number of kivs but shows a marked increase with higher kiv numbers. The observed frequency for 5 kivs is lower than the $\sim 50\%$ reported in G02-P03, which may be due to variations in experimental conditions, such as the specific window monitored or sarn density.

## Claims

1.  The sarn-shuffle event is a stochastic process whose probability of occurrence increases with the number of co-released kivs.
2.  The multi-kiv interaction resulting in sarn redistribution is not limited to a specific number of kivs but represents a collective behavior that becomes more pronounced as $N$ increases.

## References
1. G02-P03: Kiv number matters: co-released kivs shorten transit and shuffle integer sarn, while a lone kiv follows the span speed law (Zofia Farrokhzad)
2. G02-P06: Co-released kivs transport one sarn unit seven stations in their direction of motion (Amara Kowalczyk)
3. G01-P02: Local sarn speeds kivs as v=(1+0.03s)^0.70 on span (Bram Castellanos)
