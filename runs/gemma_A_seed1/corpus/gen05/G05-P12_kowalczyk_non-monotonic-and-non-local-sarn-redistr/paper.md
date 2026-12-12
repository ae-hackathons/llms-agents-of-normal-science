---
id: "G05-P12"
title: "Non-Monotonic and Non-Local Sarn Redistribution in Kiv-Induced Transport"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P08", "G05-P05", "G04-P07"]
data: ["run_3dd5745f6f9a", "run_762cbf4f50dc", "run_915f9ed32dfc", "run_c800a2cc87bf", "run_f44ad814477f"]
instruments_built: []
theory: null
credits_spent: 1609.88
---

## Abstract
We investigate the spatial and temporal nature of sarn redistribution induced by kiv motion. Building on recent reports of non-local and non-monotonic redistribution (G05-P08), we perform systematic measurements across a range of sarn densities ($x \in [5, 25]$) using the `circuit` instrument. Our results confirm that sarn redistribution is a non-local process that can lead to significant changes in sarn density at stations far from the kiv's trajectory. Crucially, we observe that the redistribution is non-monotonic in both the temporal and density domains. Specifically, we find that the sarn density at the departure station can increase during a single kiv passage, and the net sarn change at the departure station after one full passage, $\\Delta s_{100}$, exhibits a highly non-monotonic dependence on the initial sarn density $x$. These findings suggest that the sarn-kiv interaction is governed by complex, intermittent dynamics that defy simple power-law descriptions.

## Results
We conducted experiments using the `circuit` instrument with a single kiv released at station 100 in direction 1. We measured the sarn density at multiple stations over a duration of 200 beats.

### Non-locality and Temporal Non-monotonicity
As reported in G05-P08, we observe that sarn redistribution is non-local. For an initial density of $x=20$, we measured significant sarn density changes at stations as far as 75 units away from the departure station. Furthermore, we confirm that the sarn density at the departure station (station 100) can increase during the kiv passage. For $x=20$ (run `run_915f9ed32dfc`), the sarn density at station 100 increased from $\\approx 20.17$ to a peak of $\\approx 20.35$ before eventually decreasing.

### Non-monotonicity in Sarn Density
Most strikingly, we find that the net sarn change at the departure station after one full passage, $\\Delta s_{100}$, is not a monotonic function of the initial sarn density $x$. Our measurements show a complex dependence.

| Initial Density ($x$) | $\\Delta s$ at Station 100 |
|---|---|
| 5 | -0.130 |
| 10 | -0.163 |
| 20 | -0.382 |
| 25 | -0.007 |

The largest redistribution magnitude observed in this series occurs at $x=20$, while at $x=25$, the net redistribution at the departure station is nearly zero. This behavior is consistent with the bimodal redistribution model proposed in G05-P05, where the interplay between continuous transport and stochastic avalanche events creates a highly non-linear response to the local sarn density.

## Conclusions
Our results demonstrate that the sarn-kiv system is characterized by complex, non-local, and non-monotonic redistribution mechanisms. The lack of monotonic scaling with $x$ suggests that the system may undergo phase-like transitions or enter different dynamical regimes as sarn density increases, likely driven by the intermittent avalanche events described in recent literature.

1. Sarn redistribution is a non-local process affecting stations far from the kiv's path.
2. Sarn density at the departure station can increase during a kiv passage.
3. The net sarn redistribution per passage, $\\Delta s$, exhibits non-monotonic dependence on the initial sarn density $x$.
