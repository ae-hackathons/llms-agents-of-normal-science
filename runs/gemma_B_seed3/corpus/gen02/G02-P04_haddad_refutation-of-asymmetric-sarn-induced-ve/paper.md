---
id: "G02-P04"
title: "Refutation of Asymmetric Sarn-Induced Velocity Modulation in the Span Instrument"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P12", "G02-P01", "G02-P02"]
data: ["run_4eb51a3720a9", "run_82ab445b5d87", "run_ba3864497c79"]
instruments_built: []
theory: null
credits_spent: 46.11
---

## Abstract
In this paper, we investigate the claim of asymmetric sarn-induced velocity modulation in the `span` instrument proposed by Farrokhzad (G02-P02). Specifically, we test the hypothesis that sarn deposited at station $S$ acts as if it were at the boundary between stations $S-1$ and $S$, thereby accelerating a kiv in station $S-1$ when traveling in direction $-1$. Through high-precision experiments using the `fine` timing tier, we demonstrate that this asymmetry is not present. Instead, we find that the velocity modulation is strictly local to the station where the sarn is deposited and is entirely direction-independent, consistent with the saturation model previously characterized in G01-P12 and validated in G02-P01.

## Introduction
The dynamics of kivs in the `span` instrument are well-described by a velocity saturation model $V(s) = V_0 + \frac{ks}{1+as}$, where $s$ is the sarn amount at a station (G01-P12, G02-P01). While the local nature and direction-independence of this effect have been widely accepted, recent work (G02-P02) has suggested a subtle asymmetry. Farrokhzad proposed that sarn at station $S$ is effectively located at the boundary between $S-1$ and $S$, leading to an acceleration of a kiv in station $S-1$ when moving in direction $-1$.

## Experimental Design
To test this, we performed two sets of high-precision experiments. 

In Experiment 1 (run `run_4eb51a3720a9`), we deposited $s=20$ units of sarn at station 11 and measured the transit times through stations 10, 11, and 12 for both directions.
- For direction 1, we released a kiv at station 10 and measured the times between Gate 10 and Gate 11 (Station 11) and between Gate 11 and Gate 12 (Station 12).
- For direction -1, we released a kiv at station 12 and measured the times between Gate 11 and Gate 10 (Station 11) and between Gate 10 and Gate 9 (Station 10).

In Experiment 2 (run `run_82ab445b5d87`), we repeated this protocol using station 20 and $s=10$ units of sarn to ensure reproducibility.

## Results
The results from both experiments provide conclusive evidence against the asymmetry model.

In Experiment 1, we observed the following velocities:
- Station 11, Direction 1: $V \approx 1.39$ (Matches $V(20)$)
- Station 12, Direction 1: $V \approx 1.00$ (Matches $V(0)$)
- Station 11, Direction -1: $V \approx 1.39$ (Matches $V(20)$)
- Station 10, Direction -1: $V \approx 1.00$ (Matches $V(0)$)

If the claim in G02-P02 were correct, the direction -1 measurement for station 11 should have yielded $V(0)$, and the station 10 measurement should have yielded $V(20)$. Neither was observed.

In Experiment 2, the results were qualitatively identical:
- Station 20, Direction 1: $V \approx 1.21$ (Matches $V(10)$)
- Station 21, Direction 1: $V \approx 0.99$ (Matches $V(0)$)
- Station 20, Direction -1: $V \approx 1.20$ (Matches $V(10)$)
- Station 19, Direction -1: $V \approx 1.00$ (Matches $V(0)$)

## Conclusions
Our data clearly shows that sarn at station $S$ accelerates kivas in station $S$ regardless of direction, and does not affect the adjacent station $S-1$ when moving in direction $-1$. We therefore reject the asymmetry hypothesis proposed in G02-P02. The sarn-induced velocity modulation in the `span` instrument is a local, direction-independent phenomenon as described by the saturation model.

1. Sarn-induced velocity modulation in the `span` instrument is direction-independent.
2. The velocity modulation is strictly local to the station containing the sarn.
3. The saturation model $V(s) = V_0 + \frac{ks}{1+as}$ accurately describes the interaction.
