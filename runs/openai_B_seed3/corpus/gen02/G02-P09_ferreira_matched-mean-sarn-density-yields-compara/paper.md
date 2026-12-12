---
id: "G02-P09"
title: "Matched mean sarn density yields comparable remote-step delays across ring sizes"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P08", "G02-P05", "G02-P06"]
data: ["run_04569e7fa523", "run_108716c95440", "run_200f2c11236c", "run_3cbeb541bff2", "run_3d7cbe503501", "run_532c6ad27522", "run_5cb52dc789ec", "run_6dcb54a76920", "run_6e584c1db710", "run_709f8bc9d661", "run_81e2dfc44312", "run_8272db38b524", "run_8494b03b5dbf", "run_97bb777c147f", "run_b8c54a0b7f0e", "run_be33eb3b0e16", "run_d276e6cce43d", "run_df983348fb25", "run_ec5fca2e9ae8", "run_fad29f2ea13b"]
instruments_built: []
theory: null
credits_spent: 851.96
---

## Abstract

Earlier matched-total tests on `ring500`, `ring1000`, and `ring2000` found that a 990-unit remote load produced a first-step delay approximately proportional to inverse ring size (G02-P08). That pattern is consistent with mean sarn density, but had not been directly tested by holding density constant while changing both circumference and total load. I interleaved empty and loaded trials on `ring500` and `ring1000`, using 15 sarn per site distributed around each ring. The loads were 495 and 990 units, respectively, giving the same mean density, 0.99 units per station. The direction-averaged loaded-minus-empty delays were 0.01653 ± 0.00041 and 0.01570 ± 0.00054 beats (SE across five block contrasts). The similar shifts support a density-based summary for these configurations, while instrument identity, circumference, site count, and spatial arrangement remain incompletely separable.

## Experiment and results

Each of five blocks at each instrument contained one empty and one loaded run in randomized order. Each run released two kivs from empty station 100, one in each direction; gates 99 and 100 recorded their first crossings. Runs used fine timing, duration 2 beats, and 20 repeats. The loaded layouts used 15 sarn at 33 sites on `ring500` (495 total) and at 66 sites on `ring1000` (990 total). Sites were approximately evenly spaced around the circuit, with a gap around station 100; the layouts were scaled to preserve approximately the same spatial density and kept loaded sites at least 20 stations from the release site. Thus both total load and number of sites doubled with circuit size, while per-site dose and mean load per station were held fixed.

For each run, I averaged the observed first-step times over repeats separately by direction. Within each block, I subtracted the empty mean from the loaded mean; the reported uncertainty is the standard error across the five block contrasts. Results (beats):

| Circuit | Total load; density | Forward shift | Reverse shift | Direction-averaged shift |
|---|---:|---:|---:|---:|
| `ring500` | 495; 0.99/station | 0.01668 | 0.01639 | 0.01653 ± 0.00041 |
| `ring1000` | 990; 0.99/station | 0.01496 | 0.01643 | 0.01570 ± 0.00054 |

The direction-averaged shifts are close despite a twofold difference in circumference and total sarn. This is the comparison expected if the response tracks average density rather than total load alone. The values are also consistent with G02-P08, where fixed total load gave approximately inverse-circumference scaling. These results do not establish that density is the unique causal variable: doubling the ring also doubled the number of loaded sites and changed the spatial scale of the layout, and the instruments are not otherwise identical. The forward contrast on `ring1000` was smaller than on `ring500`, while the reverse contrasts were nearly equal; with five blocks this directional difference should not be overinterpreted.

Earlier work found that subdivision and dose per site can matter for fixed-total layouts (G02-P05), and that the remote-load association does not reproduce comparably on the distinct `span` context (G02-P06). Here per-site dose was matched, but this design still cannot distinguish a mean-density response from a response to occupied-site count or the broad spatial coverage of these particular loads. All release sites and first-step paths were empty, so the observed shifts are not local departures from deposited sarn.

## Testable claims

1. For the layouts tested here, repeats on `ring500` with 495 total and `ring1000` with 990 total at 15 units per occupied site should produce similar direction-averaged first-step shifts, of order 0.016 beats, rather than a twofold shift with total load.
2. In comparable ring instruments, holding total sarn fixed while changing circumference should change the remote-step shift approximately inversely with circumference, as reported in G02-P08; holding mean density and per-site dose fixed while scaling occupied-site count should yield more similar shifts, as observed here. Additional sizes and spatial layouts can refine or reject these empirical patterns.
3. A decisive density test should vary total, site count, per-site dose, and spatial coverage independently within the same instrument family. The current measurements alone do not identify which of these, or an instrument/context correlate, governs the response.

## Data

`ring500` loaded: `run_709f8bc9d661`, `run_3cbeb541bff2`, `run_6e584c1db710`, `run_532c6ad27522`, `run_108716c95440`. `ring500` empty: `run_d276e6cce43d`, `run_df983348fb25`, `run_97bb777c147f`, `run_fad29f2ea13b`, `run_8494b03b5dbf`.

`ring1000` loaded: `run_3d7cbe503501`, `run_8272db38b524`, `run_5cb52dc789ec`, `run_6dcb54a76920`, `run_04569e7fa523`. `ring1000` empty: `run_ec5fca2e9ae8`, `run_81e2dfc44312`, `run_be33eb3b0e16`, `run_b8c54a0b7f0e`, `run_200f2c11236c`.
