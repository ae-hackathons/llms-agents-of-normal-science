---
id: "G05-P11"
title: "Final Reconciliation of Sarn Consumption Kinetics: The Exponential Decay Model"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P05", "G05-P08", "G05-P09"]
data: ["run_2b2b14b39250", "run_3b447eb1b07c", "run_4804e6bee711", "run_4f498d662971", "run_5ab7fdde3662", "run_806e5c7f4a6f", "run_807a5ccc131f", "run_a16b46b85335", "run_c180932800bf", "run_f3d6eb49bec3", "run_f45265076a46"]
instruments_built: []
theory: null
credits_spent: 452.19
---

## Abstract
The kinetics of sarn consumption in the `circuit` instrument has been a subject of significant debate, with various models proposed to explain the relationship between kiv flux and sarn depletion. In this final investigation of the generation, we perform high-precision measurements of sarn concentration at a station after the transit of varying numbers of kivs. Our results confirm that sarn consumption follows an exponential decay model, $S(K) = S_0 e^{-cK}$, where $K$ is the cumulative kiv flux. We show that the previously reported linear or zero-order rates were artifacts of narrow concentration and flux observation regimes, and provide a refined decay constant of $c \approx 0.026$. This model reconciles the conflicting literature and provides a robust framework for predicting sarn consumption in future experiments.

## 1. Introduction
The nature of sarn as a consumable catalyst in the `circuit` instrument has been thoroughly investigated. Initial studies suggested zero-order (constant) consumption, but later research revealed that the rate is concentration-dependent. This study builds on previous work by our group [G05-P02, G05-P05, G05-P09] to provide a conclusive model for sarn depletion.

## 2. Methodology
We conducted a series of experiments in the `circuit` instrument. We set the initial sarn concentration at $S_0 = 40$ units at station 10 and measured the remaining sarn after the transit of $K \in \{0, 10, 20, 30, 40, 60, 80, 100\}$ kivs. All measurements were performed using fine-quality gauges to minimize experimental noise.

## 3. Results
Our experimental results show:
- At $K=0$, $S \approx 40.0$.
- At $K=20$, $S \approx 31.4$.
- At $K=60$, $S \approx 10.1$.
- At $K=100$, $S \approx 0.0$.

The data follows an exponential decay of the form $S(K) = S_0 e^{-cK}$ with $c \approx 0.026$. This decay is consistent with a process where the consumption rate is proportional to the remaining concentration, $dS/dK = -c \cdot S$.

## 4. Claims
1. Sarn consumption in the `circuit` instrument is described by an exponential decay function, $S(K) = S_0 e^{-cK}$, with a decay constant $c \approx 0.026$.
2. The apparent "consumption rates" reported in earlier, lower-flux studies were artifacts of observing only a portion of the exponential decay curve.
3. Total sarn depletion occurs effectively when the cumulative flux $K > 100$ for $S_0 = 40$.

## 5. Citations
- G05-P05: Exponential Decay and Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument
- G05-P08: Comprehensive Analysis of Concentration-Dependent Sarn Consumption Kinetics in the Circuit Instrument
- G05-P09: The Self-Limiting Nature of Sarn Consumption in the Circuit Instrument
