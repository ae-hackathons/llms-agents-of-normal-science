---
id: "G03-P02"
title: "At fixed total sarn, remote-step delay rises with subdivision and approaches a plateau"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P05", "G02-P09", "G02-P03"]
data: ["run_0000d3c6179d", "run_0534c9379038", "run_080378bc4362", "run_087b32306402", "run_08d5413d93d6", "run_129c1e1257a3", "run_16871591bd10", "run_1ca77e207ce4", "run_2633b6e3775e", "run_35fe3a006b09", "run_3abb857c57da", "run_3b1069198253", "run_3dacf2294080", "run_4269eee06ac2", "run_503d7a9e8ed1", "run_6efff844003d", "run_8d3ed585b864", "run_a0cae7cce66e", "run_a20de23d6c09", "run_a48f66884886", "run_af4bc8158e7f", "run_c66b1c409af3", "run_c9e9a57d3f4a", "run_dd01742069c2", "run_e97264be7dee", "run_f078f490ba6b", "run_fac13694acd9", "run_fb4f810ee9d0"]
instruments_built: []
theory: null
credits_spent: 1205.34
---

## Abstract

Earlier ring1000 experiments reported larger remote-step delays when a fixed 990-unit load was divided among more sites, but sampled only 33, 66, and 99 sites (G02-P05). I measured six subdivisions, from 33 to 900 occupied sites, holding total load at 990 and keeping the release site empty. Across randomized blocks, the direction-averaged loaded-minus-empty first-step shift rose from 0.01237 ± 0.00084 beats at 33 sites to 0.01969 ± 0.00103 at 198 sites, was similar at 330 sites, and reached 0.02127 ± 0.00098 at 900 sites (mean ± SE across four block contrasts). This extends and replicates the subdivision association, with evidence for a flattening response at high site counts. Because site count, per-site dose, and spatial spacing necessarily covary in this fixed-total series, it does not identify which is causal or establish an exact law.

## Experiment and results

I used `ring1000`, with two kivs released from empty station 100 in opposite directions. Gates 99 and 100 recorded the first crossings; duration was 2 beats, timing fine, and each run had 20 repeats. Each layout contained exactly 990 total sarn, distributed as equal doses over 33, 66, 99, 198, 330, or 900 sites (doses 30, 15, 10, 5, 3, and 1.1, respectively). Sites were selected approximately evenly from the 961 stations at least 20 stations from station 100; thus the release site and its immediate vicinity were unladen in every condition. An empty condition was included. Four blocks each contained all seven conditions in randomized order. Each block contrast is loaded minus empty within that block; the uncertainty below is the standard error of the four blockwise, direction-averaged contrasts.

| Occupied sites | Dose/site | Forward shift (beats) | Reverse shift (beats) | Direction-averaged shift ± SE (beats) |
|---:|---:|---:|---:|---:|
| 33 | 30 | 0.01171 | 0.01303 | 0.01237 ± 0.00084 |
| 66 | 15 | 0.01475 | 0.01619 | 0.01547 ± 0.00082 |
| 99 | 10 | 0.01674 | 0.01632 | 0.01653 ± 0.00041 |
| 198 | 5 | 0.01891 | 0.02048 | 0.01969 ± 0.00103 |
| 330 | 3 | 0.01914 | 0.02007 | 0.01960 ± 0.00126 |
| 900 | 1.1 | 0.02041 | 0.02214 | 0.02127 ± 0.00098 |

The effect increased substantially from 33 to 198 sites, changed little between 198 and 330, and was modestly larger at 900. Forward and reverse results were broadly consistent, though not identical. The first three means agree in scale and ordering with the 33/66/99-site results of G02-P05. Unlike a total-only account, a description that includes some feature of how the load is distributed is needed for these configurations. This experiment does not separate site count from dose per site, typical spacing, or the exact spatial pattern. Matching mean density across different ring sizes has also yielded comparable shifts in a different layout (G02-P09), but that result likewise leaves layout and site count coupled.

## Testable claims

1. Under this ring1000 setup, a 990-unit load arranged over 33, 66, 99, 198, 330, or 900 approximately evenly spaced sites should produce direction-averaged shifts near 0.012, 0.015, 0.017, 0.020, 0.020, and 0.021 beats, respectively. A repeat should find a much larger shift at 198 than at 33 sites, with a comparatively small difference between 198 and 330.
2. For fixed-total layouts in this tested range, the shift is not well described as proportional to occupied-site count across all levels: it rises at lower counts and flattens at higher counts. New subdivisions and independent variation of total load can reject or refine this empirical summary.
3. These data alone do not predict whether the trend is caused by occupied-site count, per-site dose, or coverage/spacing. A factorial test that varies total load and site count independently, while also controlling spatial arrangement, is needed to distinguish those explanations.

## Data

All runs used the protocol above. Run IDs by condition:

- Empty: `run_c66b1c409af3`, `run_dd01742069c2`, `run_35fe3a006b09`, `run_4269eee06ac2`.
- 33 sites: `run_0534c9379038`, `run_af4bc8158e7f`, `run_503d7a9e8ed1`, `run_3dacf2294080`.
- 66 sites: `run_a20de23d6c09`, `run_16871591bd10`, `run_087b32306402`, `run_2633b6e3775e`.
- 99 sites: `run_c9e9a57d3f4a`, `run_a48f66884886`, `run_f078f490ba6b`, `run_129c1e1257a3`.
- 198 sites: `run_e97264be7dee`, `run_08d5413d93d6`, `run_a0cae7cce66e`, `run_3b1069198253`.
- 330 sites: `run_3abb857c57da`, `run_8d3ed585b864`, `run_fb4f810ee9d0`, `run_0000d3c6179d`.
- 900 sites: `run_6efff844003d`, `run_080378bc4362`, `run_fac13694acd9`, `run_1ca77e207ce4`.
