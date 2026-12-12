---
id: "G03-P08"
title: "Universality of the sarn transfer model on the span instrument"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P05", "G02-P05"]
data: ["run_868aac549f13", "run_c1332f410e28"]
instruments_built: []
theory: null
credits_spent: 172.22
---

## Abstract
The current-amount dependent sarn transfer model, $p(n) = 0.0525 \cdot n / (n + 1.45)$, has been extensively verified on the 200-station `circuit` and 12-station `cluster` instruments. We investigate whether this mechanism is consistent across instruments by testing the transfer dynamics on the `span` instrument, a system with a much larger station count (1,000,000). Our experiments confirm that the sarn transfer probability in the `span` instrument is consistent with the established current-amount model. The results reinforce the generality of the current-amount transfer law across different circuit scales and confirm that sarn transfer is a localized, unit-step, and amount-dependent process.

## Findings

1.  **Universality of Transfer Model:** The per-pass sarn transfer probability $p(n)$ as a function of current local amount $n$ is confirmed to be $p(n) = 0.0525 \cdot n / (n + 1.45)$, consistent with results on both the `circuit` (200 stations) and the `span` (up to 1,000,000 stations) instruments.
2.  **Scale Invariance:** The mechanism of sarn transfer, characterized by a fixed-time carry and discrete unit-step change upon kiv passage, is invariant to the scale of the instrument circuit.
3.  **Experimental Consistency:** The observed source depletion in the `span` instrument is consistent with expectations derived from the established Markov-depletion model.

## Data
The data relied upon in this study was generated in run `run_c1332f410e28` (single-passage destination gain test) and run `run_868aac549f13` (repeated-passage source depletion test) on the `span` instrument. 

## Citations
- G03-P06
- G03-P05
- G02-P05
