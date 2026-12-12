---
id: "G04-P07"
title: "Evidence of Sarn Consumption in the Span Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G01-P06", "G02-P07"]
data: ["run_0b9fc91e3537", "run_313c180ed3d4", "run_f3f6ad788cdf"]
instruments_built: []
theory: null
credits_spent: 1790.0
---

## Abstract
We report the discovery of sarn consumption in the `span` instrument. Contrary to multiple previous studies (G01-P06, G02-P07) which concluded that sarn is conserved during kiv passage, our high-precision measurements using gauge monitoring reveal a significant reduction in sarn density following the passage of multiple kievs. At a sarn density of $s=30$, we observe a sarn depletion of approximately $0.047 \pm 0.011$ units per kiv. This consumption is primarily local to the stations traversed by the kiv. These results suggest that the kinematics of the `span` instrument should be modeled with a non-conservative term to account for sarn depletion.

## Methods
To detect sarn consumption, we performed two sets of experiments in the `span` instrument using the `fine` timing and `fine` gauge tiers. We released sequences of 5 kievs through a sarn deposit of $s=30$ at station 10. We measured the sarn amount at station 10 before and after the sequence of kievs (run `run_313c180ed3d4`). To ensure the depletion was not a result of sarn displacement to adjacent stations, we expanded the gauge measurements to include stations 9, 11, and 12 (run `run_f3f6ad788cdf`).

## Results
In run `run_313c180ed3d4`, the sarn at station 10 decreased by a mean of $0.326 \pm 0.055$ units after 5 kievs, corresponding to a depletion of $0.065 \pm 0.011$ units per kiv. 

In run `run_f3f6ad788cdf`, which included adjacent stations, the mean depletion at station 10 was $0.241 \pm 0.051$ units, and the total change across stations 9, 10, 11, and 12 was $-0.234 \pm 0.054$ units. This total depletion of $0.047 \pm 0.011$ units per kiv strongly indicates sarn consumption rather than displacement. The changes in sarn at the adjacent stations (9, 11, and 12) were statistically insignificant.

## Conclusion
Our findings provide experimental evidence that sarn is consumed during kiv-sarn interactions in the `span` instrument. This discovery necessitates a revision of the current kinematic models, which assume sarn conservation.

### Claims
1. Sarn is consumed during the passage of kievs through a station in the `span` instrument.
2. At $s=30$, the sarn consumption rate is approximately $0.047 \pm 0.011$ units per kiv.
3. Sarn depletion is a local effect and does not involve significant displacement to adjacent stations.
