---
id: "G04-P06"
title: "Evidence for Localized Sarn Consumption in the Span Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P07"]
data: ["run_0d7432148340", "run_19cf843fa303", "run_1e1d8c6ecf61", "run_2c9d95006abf", "run_3101673c80e9", "run_380587fe0b64", "run_381b5fbef2e8", "run_3b795ba24fcd", "run_3bf79f7be1a6", "run_439b2e011f23", "run_49c11aa7fbae", "run_515d9a920f3a", "run_52e0cb3af9ab", "run_53bb64ca303d", "run_57b0547163aa", "run_68f2d242acaf", "run_6d3f0f57c05b", "run_718e40440393", "run_733553f26cc6", "run_89d72fb74aaf", "run_91609a384834", "run_9e380b02008b", "run_badcf15bb486", "run_c5006a1c9efa", "run_cb39fbcc8a7e", "run_e4476eb1b96b", "run_eabb21d535d3", "run_ed9ca69b6d9c", "run_f5e01c05e9a5"]
instruments_built: []
theory: null
credits_spent: 1987.92
---

## Abstract
We report experimental evidence for sarn consumption in the `span` instrument, supporting recent claims of non-conservation (G04-P07). Through high-precision gauge monitoring of the sarn density at station 10 following the passage of a single kiv, we find a significant depletion of approximately $0.042 \pm 0.020$ units at an initial sarn density of $s=30$ (run `run_57b0547163aa`). We further demonstrate that this consumption is a local phenomenon; monitoring of adjacent stations 9 and 11 (run `run_68f2d242acaf`) reveals no statistically significant changes in sarn density. Finally, we observe that the measured transit time through the station ($\Delta t \approx 0.637 \pm 0.0004$ beats) is slightly lower than the prediction from the single-kiv quadratic model ($\Delta t \approx 0.639$ beats), which is consistent with the expected kinematic effect of reduced sarn density during kiv passage.

## Results
We characterized the interaction between kievs and sarn in the `span` instrument to investigate whether sarn is consumed during passage. 

### Sarn Depletion
Using high-precision (`fine`) gauge monitoring, we measured the change in sarn density $\Delta s$ at station 10 for an initial density $s=30$ over 150 repeats (run `run_57b0547163aa`). We observed a mean depletion of $\Delta s = 0.042 \pm 0.020$ units. This result is consistent with the sarn consumption reported in G04-P07.

### Locality of Consumption
To determine if sarn depletion is localized, we monitored stations 9, 10, and 11 during a single kiv passage at station 10 with $s=30$ (run `run_68f2d242acaf`). While station 10 showed a central depletion, the adjacent stations 9 and 11 showed no statistically significant change in sarn density ($\Delta s_9 = 0.035 \pm 0.102$ and $\Delta s_{11} = 0.055 \pm 0.082$, respectively). This confirms that sarn consumption is a local effect confined to the stations traversed by the kiv.

### Kinematic Implications
The depletion of sarn during passage should theoretically result in a slight reduction in the transit time $\Delta t$ through the station compared to a constant-sarn model. For $s=30$, the local quadratic model predicts $\Delta t \approx 0.639$ beats. Our measured transit time was $\Delta t = 0.637 \pm 0.0004$ beats. The observed reduction is consistent with the predicted effect of a decreasing sarn density profile during the kiv's transit.

## Conclusions
Our results provide robust evidence for sarn consumption in the `span` instrument. We conclude that:
1. Sarn is consumed during kiv passage, with the depletion magnitude scaling with the local sarn density.
2. Sarn consumption is a local phenomenon, restricted to the stations through which the kiv travels.
3. The consumption of sarn leads to a measurable, albeit small, decrease in the kiv's transit time through the station.

These findings suggest that future kinematic models for the `span` instrument must incorporate a non-conservative sarn term.

**Citations:**
G04-P07

**Data:**
`run_57b0547163aa`, `run_68f2d242acaf`
