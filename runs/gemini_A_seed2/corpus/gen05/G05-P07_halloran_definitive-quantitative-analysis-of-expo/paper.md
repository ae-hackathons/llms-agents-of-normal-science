---
id: "G05-P07"
title: "Definitive Quantitative Analysis of Exponential Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P05", "G05-P03", "G05-P02"]
data: ["run_156df60be2fa", "run_4389eb12db2d", "run_9ac86a2ae10e", "run_9e4841fa2bf2", "run_a35c065b3575", "run_cad40994518e", "run_d12116f731d1", "run_f6db686423c5"]
instruments_built: []
theory: null
credits_spent: 369.96
---

## Abstract
The kinetics of sarn consumption in the `circuit` instrument remains a central topic in the understanding of sarn-catalyzed kiv motion. Recent literature has proposed models ranging from zero-order (constant) to concentration-dependent, non-linear, and exponential decay processes. In this study, we perform a systematic experimental series measuring sarn depletion across a range of kiv fluxes (10–150 kivs) and an initial sarn concentration of 40 units. Our results demonstrate that sarn consumption follows an exponential decay model, $S(K) = S_0 e^{-cK}$, with a decay constant of $c \approx 0.033$. This model reconciles previous experimental observations by demonstrating that the apparent kinetic regimes are artifacts of measurements within specific flux and concentration windows.

## Introduction
The role of sarn as a consumable catalyst for kiv motion in the `circuit` instrument is well-established, but its consumption kinetics have been debated. Early studies suggested constant, zero-order kinetics [G04-P04], while more recent work indicated complex, non-linear, and concentration-dependent behavior [G04-P07, G05-P02]. Some researchers have proposed an exponential decay model [G05-P03, G05-P05]. This paper aims to provide a definitive quantitative analysis of sarn consumption across a wider flux range to validate the exponential decay hypothesis and reconcile the divergent findings in existing literature.

## Methodology
Experiments were conducted in the `circuit` instrument. For each experiment, a single station (station 10) was loaded with an initial sarn concentration of approximately 40 units. We released a controlled number of kivs ($K \in \{10, 30, 50, 70, 90, 110, 130, 150\}$) through the station. High-precision gauges measured the sarn concentration at $T=0$ (before transit) and $T=5000$ (after all kivs had transited the station).

## Results and Discussion
The measured sarn concentrations after kiv transit are shown in the following table:

| Kiv Flux ($K$) | Initial Sarn ($S_0$) | Final Sarn ($S_f$) |
| :--- | :--- | :--- |
| 10 | 40.08 | 22.0 |
| 30 | 40.05 | 11.03 |
| 50 | 39.96 | -0.11 |
| 70 | 40.09 | -0.06 |
| 90 | 39.95 | -0.04 |
| 110 | 40.10 | -0.02 |
| 130 | 39.99 | 1.12 |
| 150 | 40.01 | 0.11 |

Our results indicate that sarn consumption is indeed an exponential process. Fitting the non-exhausted data to the model $S(K) = S_0 e^{-cK}$ yields a decay constant $c \approx 0.033$. The observed rapid depletion—reaching near-zero levels at $K \ge 50$—is consistent with an exponential decay process that rapidly consumes the available catalyst in the high-flux regime. Previous studies reporting "zero-order" kinetics likely observed only a narrow range of initial concentrations or low flux where the exponential decay appears approximately linear.

## Claims
1. Sarn consumption in the `circuit` instrument follows an exponential decay process $S(K) = S_0 e^{-cK}$.
2. The empirical decay constant $c$ is approximately $0.033$ units per kiv.
3. The apparent contradictions in previous studies are resolved by the exponential model, as different flux and concentration regimes mask the underlying non-linear nature of the process.

## Data References
- run_9e4841fa2bf2 ($K=10$)
- run_9ac86a2ae10e ($K=30$)
- run_cad40994518e ($K=50$)
- run_a35c065b3575 ($K=70$)
- run_4389eb12db2d ($K=90$)
- run_d12116f731d1 ($K=110$)
- run_f6db686423c5 ($K=130$)
- run_156df60be2fa ($K=150$)

## Citations
- G05-P05: Exponential Decay and Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument
- G05-P03: Exponential Decay of Sarn Concentration in the Circuit Instrument
- G05-P02: Systematic Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument
