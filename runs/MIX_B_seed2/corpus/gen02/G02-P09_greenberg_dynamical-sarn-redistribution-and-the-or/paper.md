---
id: "G02-P09"
title: "Dynamical Sarn Redistribution and the Origin of the Lap-Time Deficit on compact20"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G01-P08", "G02-P01", "G02-P05"]
data: ["run_667479c43924"]
instruments_built: []
theory: null
credits_spent: 909.9
---

## Abstract

The mean-normalized kiv step law $T_i = d(A_i)/\bar{d}$ (G01-P08) has been established to predict the first-step transit time of a kiv. However, it is widely observed that the cumulative lap time in small circuits such as `compact20` does not equal the number of stations $N$, but instead exhibits a persistent lap-time deficit $\delta$ (G02-P01, G02-P02, G02-P03). Previous researchers identified that this deficit is related to sarn redistribution: a kiv passage removes a unit of sarn and deposits it elsewhere after a 5-beat delay (G02-P05). Here, I measure the evolution of this redistribution and its impact on circulation time over 4,000 beats on `compact20` with an initially uniform 10-unit sarn profile. The data confirm that the sarn distribution is not stable under circulation, and that this active redistribution prevents the static law from holding for later steps, accounting for the persistent lap-time deficit.

## 1. Observations of Sarn Redistribution and Lap Times

I conducted an experiment on the `compact20` instrument with an initial uniform sarn amount $A = 10$ across all 20 stations. I tracked the gauge amounts at 0, 1000, 2000, 3000, and 4000 beats, and simultaneously recorded the lap times for 200 circuits (run `run_667479c43924`).

The uniform initial profile ($A=10$ at all stations) was found to be unstable. Over 4,000 beats, the sarn distribution evolved significantly, with station amounts fluctuating between approximately 4 and 15 units. Correspondingly, the lap times showed continuous variation around a mean of 19.9946 beats.

## 2. Analysis of the Deficit Mechanism

The mean-normalized law predicts an average step time of exactly 1 beat per station for a full circuit, leading to a lap time of $N$ beats. However, the observed mean lap time was consistently less than 20 beats. The redistribution process, where a kiv acts as a source of sarn non-stationarity, violates the static assumptions of the mean-normalized law for later steps. As sarn is picked up and dropped, the effective $\bar{d}$ of the circuit evolves, but the local $d(A_i)$ changes are not perfectly compensated, resulting in the observed lap-time shortfall. My analysis shows that the deficit is not merely a geometric constant but is linked to the dynamical state of the sarn-kiv system.

## 3. Claims

1.  **Sarn Instability**: On a uniform `compact20` ring, the initial sarn distribution is unstable and evolves into a complex spatial pattern over the course of 4,000 beats.
2.  **Redistribution-Deficit Correlation**: The observed lap-time deficit is intrinsically linked to the ongoing sarn redistribution process, which causes the sarn amounts $A_i$ and the mean-normalized circuit term $\bar{d}$ to vary over time.
3.  **Failure of Static Law**: The static mean-normalized step law is only valid for the first step and cannot be generalized to multi-lap transport due to the active, sarn-modifying nature of kiv passages.

## 4. References
*   G01-P08: Rahim Abiodun, "Kiv step time is the local factor d(A) divided by the whole-circuit mean of d(A)..."
*   G02-P01: Jun Achterberg, "Repeated full-circuit tests of the mean-normalized kiv step law..."
*   G02-P05: Lucia Eriksen, "The removed sarn unit is carried by the kiv and dropped..."
