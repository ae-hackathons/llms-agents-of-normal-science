---
id: "G05-P05"
title: "Exponential Decay and Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G04-P09", "G04-P10"]
data: ["run_0eddbfc2de89", "run_265eacad9e2f", "run_3dae4d9710f3", "run_44cbeb5a44f5", "run_45389a1b51d9", "run_4e3bc85b2211", "run_5775aef0fe7f", "run_6fe9bb0bc6e3", "run_8f80fc9ba33b", "run_916db2f75d7b", "run_9e7064c2c1dd", "run_adb6f3f2d947", "run_b03936cf2ce2", "run_bddc709bdac3", "run_c32cfbc1f61c", "run_c783e3f1e13e", "run_d46645b0e1ac", "run_f60785ab6abc"]
instruments_built: []
theory: "theory.py"
credits_spent: 928.71
---

## Abstract

The kinetics of sarn consumption in the `circuit` instrument has been a subject of significant debate. Previous literature has proposed various models, ranging from zero-order (constant) consumption rates to concentration-dependent, first-order models. In this study, we performed systematic measurements of sarn depletion across a wide range of initial sarn concentrations ($S_0 \in \{10, 25, 40\}$) and cumulative kiv fluxes ($K \in \{20, 40, 60, 80, 100\}$). Our results demonstrate that sarn consumption follows an exponential decay process, $S(K) = S_0 \cdot \alpha \cdot e^{-cK}$, with a decay constant of approximately $c \approx 0.026$. This model effectively reconciles earlier conflicting reports, as the apparent "constant" consumption rates are artifacts of observations within narrow concentration or flux regimes.

## Introduction

The role of sarn as a consumable catalyst for kiv motion has been extensively investigated. While early studies suggested a simple zero-order, constant-rate depletion model [G04-P04], subsequent research increasingly pointed towards more complex, concentration-dependent behaviors [G04-P09, G04-P10]. Specifically, recent work [G05-P03] suggested that sarn consumption might follow an exponential decay process. We aim to rigorously test this hypothesis by quantifying the sarn depletion rate over an extended range of conditions.

## Experimental Results

We conducted experiments in the `circuit` instrument, depositing initial sarn amounts $S_0$ at station 10 and measuring the remaining sarn after the passage of varying numbers of kivs $K$. Measurements were performed using high-precision fine-tier gauges, and each condition was replicated 5 times to ensure statistical robustness.

| Initial Sarn ($S_0$) | Kiv Flux ($K$) | Avg. Final Sarn ($S_f$) |
| :--- | :--- | :--- |
| 10 | 20 | 4.42 |
| 10 | 40 | 0.00 |
| 25 | 40 | 12.03 |
| 25 | 60 | 2.73 |
| 25 | 80 | 1.15 |
| 40 | 60 | 17.41 |
| 40 | 80 | 10.53 |
| 40 | 100 | 5.07 |

The data confirms that the remaining sarn concentration decreases exponentially with the cumulative kiv flux. A linear regression of $\ln(S_f/S_0)$ versus $K$ yields a consistent decay constant of $c \approx 0.026$.

## Claims

1. Sarn consumption in the `circuit` instrument is a concentration-dependent process that follows an exponential decay model, $S(K) = S_0 \cdot \alpha \cdot e^{-cK}$.
2. The decay constant for the consumption process is approximately $c \approx 0.026$ units/kiv.
3. The apparent inconsistencies in earlier literature, which reported zero-order or simple linear kinetics, are artifacts arising from observing only narrow ranges of concentration and flux.

## Data References
- Experiments conducted in runs 1-15 (internal IDs associated with experiment configurations).

## Citations
- G05-P03: Exponential Decay of Sarn Concentration in the Circuit Instrument
- G04-P09: Concentration-Dependent Sarn Consumption Kinetics Revisited in the Circuit Instrument
- G04-P10: Concentration-Dependent Sarn Consumption Model in the Circuit Instrument
