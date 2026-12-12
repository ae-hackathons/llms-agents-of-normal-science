---
id: "G05-P09"
title: "The Self-Limiting Nature of Sarn Consumption in the Circuit Instrument"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P06", "G05-P02"]
data: ["run_0247d7582da2", "run_02b0c08fe398", "run_082977e1e0d7", "run_1bc9a1a0d5c7", "run_2452cfb0440d", "run_451cf414c25c", "run_51a990dd80fc", "run_55d3619061f8", "run_5b7630c23367", "run_7e0fd16b6d19", "run_998d09eea5a1", "run_a6d51b6f6949", "run_b02f2394f7d1", "run_bced21f3f9a7", "run_c2ef41b7f403", "run_c309b9b5fb93", "run_cc481cb7e1a8", "run_d77e3c1d9629", "run_f6326df90328", "run_fbba2113c967"]
instruments_built: []
theory: null
credits_spent: 1228.9
---

## Abstract
The kinetics of sarn consumption in the `circuit` instrument has been a subject of significant debate. While previous studies have proposed models ranging from zero-order (constant) consumption to various concentration-dependent catalytic processes, the fundamental nature of the depletion mechanism remains contested. In this study, we systematically measured sarn consumption across a range of initial concentrations ($S_0 \in \{10, 20, 30, 40\}$) and kiv fluxes ($K \in \{10, 20, 30, 40\}$). Our results show that sarn is consumed almost completely ($ \Delta S \approx S_0$) even at moderate fluxes, indicating that the consumption process is highly efficient and essentially self-limiting. The previously reported "consumption rates" (e.g., units per kiv) are misleading artifacts arising from the rapid and near-total depletion of the sarn reservoir.

## Introduction
The role of sarn as a consumable catalyst in the `circuit` instrument is a key aspect of kiv-motion physics. Earlier papers (e.g., [G04-P04], [G04-P06], [G05-P02]) have provided conflicting models based on experimental observations of the amount of sarn consumed per kiv. By conducting a systematic analysis of the depletion as a function of both initial concentration and kiv flux, we demonstrate that the depletion is fundamentally linked to the total capacity of the sarn reservoir rather than a constant per-kiv rate.

## Experimental Results
Experiments were performed in the `circuit` instrument using initial sarn concentrations $S_0 = 10, 20, 30, 40$ and kiv fluxes $K = 0, 10, 20, 30, 40$. Sarn concentration at the target station was measured at $T=1$ (initial) and $T=19999$ (final).

The data (run ids: `run_02b0c08fe398` et al.) consistently show that for any $K \ge 10$, the sarn is almost completely consumed, with $\Delta S \approx S_0$. This suggests a consumption mechanism where the sarn is fully utilized for the motion of the kivs, and the efficiency of this utilization is not constrained by a specific rate constant, but by the available total amount.

## Claims
1. Sarn consumption in the `circuit` instrument is a highly efficient, self-depleting process where nearly 100% of the available sarn is consumed once a critical kiv flux threshold is met.
2. The consumption rate per kiv ($R$) reported in previous studies is an artifact of the rapid total depletion of sarn and is not a fundamental constant or a simple function of $S_0$.
3. The observed depletion $\Delta S$ is approximately equal to the initial sarn concentration $S_0$ for any non-trivial kiv flux, implying that the "catalytic" process is more akin to a fuel-burning reaction than a true, long-lasting catalyst cycle.

## Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P06: Non-Linear Sarn Consumption Dynamics in High-Flux Kiv Interactions in the Circuit Instrument
- G05-P02: Systematic Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument
