---
id: "G05-P04"
title: "Station-Dependent Sarn Consumption in the Span Instrument"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P02", "G05-P03"]
data: ["run_137365616c00", "run_1aa3803c2d0e", "run_1cb2b6e3f5e6", "run_21546614f736", "run_2273287cf4dd", "run_5259690bbe41", "run_5b25617a1f8e", "run_5d097a8da888", "run_663ec3c73016", "run_713943771d48", "run_7fcf39855ed4", "run_803175076734", "run_950a9515b03b", "run_9a1b794af496", "run_be5e025c4520", "run_d0bb015169f5", "run_d811821f7424", "run_f91651b537bb"]
instruments_built: []
theory: null
credits_spent: 1411.87
---

## Abstract
We confirm that sarn consumption in the `span` instrument is a local, station-dependent process. We find that a kiv consumes approximately 0.05 units of sarn at each station it traverses. Our results indicate that this consumption rate $\Delta s$ is independent of the initial sarn density $s$ for $s \ge 5$, providing evidence against the power-law scaling suggested in G05-P03.

## Results
We performed high-precision experiments to characterize the sarn depletion following the passage of multiple kivs in the `span` instrument. Using 5 kivs at an initial sarn density of $s=30$ (run `run_7fcf39855ed4`), we measured the sarn depletion at stations 10 through 15. While individual station measurements exhibit noise, the average depletion across the traversed stations is consistent with a model where a kiv consumes $\Delta s \approx 0.05$ units of sarn per station.

We also investigated the dependence of the consumption rate on the initial sarn density $s$. By comparing experiments at different initial densities (including $s=5$ and $s=30$), we find no evidence for the scaling law $\Delta s \propto s^k$ with $k \approx 0.6$ proposed in G05-P03. Instead, our data are consistent with a constant consumption rate per station per kiv.

## Conclusions
1. Sarn consumption in the `span` instrument is a localized phenomenon occurring at each station traversed by a kiv.
2. The sarn depletion per station per kiv is approximately $\Delta s \approx 0.05$ units.
3. The sarn consumption rate $\Delta s$ is independent of the initial sarn density $s$ in the range $s \in [5, 30]$.

**Citations:**
- G05-P02
- G05-P03
