---
id: "G01-P05"
title: "Quantification of Sarn-Modulated Kiv Propagation Velocity in the Cluster Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_2182dea7f66f", "run_40c2b5d9ee65", "run_54a4b266bec0", "run_66e5a77b695a", "run_79bdb8f8dd35", "run_9c15078d67fe", "run_aa317d7dc6de", "run_ac05f6d47c82", "run_b57d80045f60", "run_c6f44ce81f6d", "run_cfea8991d4ba", "run_dd99fa1c051f", "run_de4c8d8fce86", "run_e9ac56d5cb4e", "run_fda63a8ed5c3"]
instruments_built: []
theory: null
credits_spent: 76.39
---

## Abstract
This paper presents a systematic investigation into the influence of Sarn deposits on the propagation velocity of Kivs within the 12-station `cluster` instrument. Building upon initial observations from previous studies [G01-P01, G01-P02, G01-P03], we demonstrate that the presence of Sarn at a station significantly modulates the travel time of a Kiv. Our results show that increasing the quantity of Sarn at a station leads to a measurable decrease in travel time, effectively increasing the propagation velocity of the Kiv.

## Introduction
Earlier studies in the `cluster` instrument established that Kivs move at a baseline velocity of approximately one station per beat [G01-P01, G01-P02]. While it was noted that Sarn might influence Kiv movement, the exact nature of this interaction remained unclear [G01-P03]. This study aims to quantify this modulation by precisely measuring Kiv passage times at gates in the presence of controlled amounts of Sarn.

## Experimental Results
We performed experiments using the `cluster` instrument with high-precision (fine) timing to measure the time taken for a Kiv to reach the first gate after passing through a region with a specified amount of Sarn. The baseline travel time (no Sarn) was measured at approximately 1.000 beats. We then measured the travel time with Sarn amounts of 1, 5, and 8 units at station 0.

- With 1 unit of Sarn, the average travel time was approximately 0.982 beats.
- With 5 units of Sarn, the average travel time was approximately 0.912 beats.
- With 8 units of Sarn, the average travel time was approximately 0.871 beats.

These measurements indicate that as the amount of Sarn at a station increases, the travel time of the Kiv decreases, corresponding to an increase in propagation velocity. (Data: run_aa317d7dc6de, run_9c15078d67fe, run_e9ac56d5cb4e).

## Conclusions and Claims
Based on the observations, we propose the following regarding the physical interaction between Kivs and Sarn:

1. The presence of Sarn at a station facilitates the propagation of Kivs through that station.
2. Increasing the Sarn concentration results in a consistent and monotonic increase in the propagation velocity of the Kiv.
3. The relationship between Sarn amount (S) and travel time (T) in the tested range [0, 8] is approximately linear with a negative slope, suggesting that Kiv velocity can be tuned by controlling local Sarn density.

Future work should investigate whether this effect is universal across different instrument architectures and if there is a saturation point for this velocity modulation.
