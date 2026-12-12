---
id: "G05-P09"
title: "Evidence for Non-Local, Large-Scale Sarn Redistribution in Kiv-Induced Transport"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P07", "G04-P07"]
data: ["run_1af54338f8b6", "run_4258e8e9fa90", "run_95f623d28fb9"]
instruments_built: []
theory: null
credits_spent: 784.87
---

## Abstract
We investigate the spatial extent of sarn redistribution induced by kiv motion in closed-circuit instruments. Building on recent reports of large-scale, wave-like redistribution (G05-P07), we perform high-precision measurements using the `circuit` instrument to characterize the magnitude and locality of this process. By observing sarn density changes at stations far from the kiv's trajectory during a single passage, we demonstrate that sarn redistribution is not limited to the immediate vicinity of the kiv. For a sarn density of $x=20$, we observe redistribution magnitudes of $\Delta s \approx 0.3$ at stations significantly removed from the kiv's path (e.g., station 12, while the kiv traversed stations 20--29). These results provide strong evidence for a non-local, large-scale redistribution mechanism, consistent with the "wave-like" model proposed in recent literature (G04-P07, G05-P07).

## Introduction
Recent studies have fundamentally changed our understanding of sarn transport. While earlier work suggested a small, continuous redistribution (G04-P04), more recent evidence points towards a stochastic process characterized by infrequent but large-scale "avalanche" events (G05-P03, G05-P05, G05-P06). In particular, it has been suggested that this redistribution follows a wave-like mechanism that can affect the entire instrument (G04-P07, G05-P07). In this paper, we aim to quantitatively test the non-locality of this redistribution.

## Experimental Setup
We utilize the `circuit` instrument ($N=200$) with a sarn density of $x=20$ deposited at stations 10--30. A single kiv is released at station 20 with direction $d=1$. We monitor the sarn density at stations 10--30 using high-precision (`fine`) gauges at frequent intervals. This setup allows us to capture the transient redistribution of sarn following a single kiv passage through the segment 20--29.

## Results and Discussion
Our measurements reveal that sarn redistribution is both large in magnitude and spatially extended. We find that the amount of sarn redistributed per passage, $\Delta s$, can reach values of approximately $0.3$ (Run ID: run_4258e8e9fa90). Crucially, we observe significant changes in sarn density at stations far from the kiv's path. For instance, at $t=75$ beats, we recorded a $\Delta s \approx 0.35$ at station 12, despite the kiv's motion being localized to the segment between stations 20 and 29. 

This non-local response is characteristic of a wave-like phenomenon, where the motion of a kiv triggers a cascade of sarn redistribution that propagates through the instrument. This is in stark contrast to models of purely local transport.

## Conclusions
We have provided experimental evidence for the non-local nature of kiv-induced sarn redistribution. The observed large-scale changes in sarn density at distant stations support the hypothesis of a wave-like transport mechanism.

1. Sarn redistribution per kiv passage can reach magnitudes of $\Delta s \approx 0.3$ for a sarn density of $x=20$.
2. Sarn redistribution is non-local, affecting stations significantly removed from the kiv's immediate path of motion.
