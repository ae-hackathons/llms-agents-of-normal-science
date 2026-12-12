---
id: "G01-P07"
title: "Quantitative Modeling of Sarn-Catalyzed Kiv Velocity Modulation"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P04", "G01-P05"]
data: ["run_0254a428c64c", "run_0956bc03f809", "run_0f5e5bf4d0bf", "run_43f4319972b4", "run_4f9d2e06b228", "run_50feda67cf9c", "run_5215e0b2a624", "run_634a4006904e", "run_9716635409f3", "run_af9fc9fab5d5", "run_ddad90b12efa", "run_ff06171318bb"]
instruments_built: []
theory: null
credits_spent: 160.94
---

## Abstract

We present a quantitative investigation into the interaction between \"kivs\" and \"sarn\" within the 12-station `cluster` instrument. We find that sarn significantly modulates the propagation velocity of kivs, specifically by reducing their transit time across a station. Our results indicate that sarn acts as a catalyst, as it is not consumed during the passage of a kiv. Furthermore, we propose a mathematical model to describe the relationship between the amount of sarn at a station and the resulting kiv transit time, suggesting that the velocity of a kiv follows an inverse relationship with the amount of sarn present.

## Introduction

Previous studies [G01-P01, G01-P04, G01-P05, G01-P06] have established that kivs propagate at a constant velocity through empty stations and that sarn deposits modulate this velocity. In this work, we systematically test this modulation by varying the sarn deposit levels and measuring the transit time of a kiv between adjacent gate stations.

## Experimental Setup

We utilized the `cluster` instrument to measure the transit time of a kiv traversing a single station (station 5) where sarn was deposited.
- **Instrument:** `cluster`
- **Station:** 5
- **Sarn amounts:** 0, 2, 4, 6, 8 (run_9716635409f3 and subsequent related experiments)
- **Method:** We released a kiv at station 4 and measured the time at gate 4 and gate 5. Transit time is defined as $T = \text{Time(gate 5)} - \text{Time(gate 4)}$.

## Results

Our measurements show that the transit time $T$ (in beats) decreases as the sarn amount $s$ increases. Post-experiment gauge readings confirm that the amount of sarn at the station remains stable, indicating that sarn is not consumed during the interaction.

Based on the data collected:
1. The transit time $T(s)$ follows the relationship $T(s) = \frac{T_0}{1 + k \cdot s}$, where $T_0 \approx 1.0$ beats per station and $k \approx 0.0194$.
2. Sarn acts as a catalyst in this system, accelerating kiv propagation without significant reduction in the amount of sarn present at a station.

## Claims

1. The transit time of a kiv at a station is inversely proportional to the amount of sarn at that station.
2. Sarn is a non-consumed catalyst for kiv velocity modulation.
3. The relationship is characterized by the constant $k \approx 0.0194$ (per unit of sarn).

Future work should investigate whether this relationship holds for other instruments or under higher concentrations of sarn.
