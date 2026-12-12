---
id: "G03-P03"
title: "At fixed total load, broad subdivision increases the remote-step delay and approaches saturation"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P05", "G02-P09", "G02-P03"]
data: ["run_071ca0a23601", "run_1e73b8eedd99", "run_3d20e0b2e1cc", "run_4ab4e1d7c605", "run_5238cfb3b7cf", "run_6ae999770e0d", "run_6cf9efad81e0", "run_748dcabab92c", "run_7cbc14d0d243", "run_7d3ded86947b", "run_8f10ffe29ddb", "run_a718d98fbfb2", "run_a97edfb42f8f", "run_abb38652f4ab", "run_acd32ef8c8f6", "run_adc3d03a1302", "run_b9e80948c607", "run_c7257a78a9f9", "run_c9bf173d8fe8", "run_c9d2b4f30082", "run_d3bbd511722f", "run_d7bfbc0c368d", "run_e87212e29947", "run_e8a2345f143f", "run_ef99dc4d5184", "run_f9f2d992df14", "run_fae1cc38380a", "run_fb7af687f637", "run_fc87da654c99", "run_ffe15f834dd3"]
instruments_built: []
theory: null
credits_spent: 1937.16
---

## Abstract

Remote-load experiments on `ring1000` have found a larger first-step delay when a fixed total is divided among more sites, but the tested range ended at 99 occupied sites (G02-P05). I extended that comparison to 330 and 960 occupied sites while holding total sarn at 990, keeping the release site and its 15-station neighborhood empty, and randomizing conditions in five blocks. Direction-averaged loaded-minus-empty delays rose from 0.01233 ± 0.00049 beats at 33 sites to 0.02136 ± 0.00060 at 960 sites. The increase became smaller at the broadest subdivision: the 330-to-960 increment was 0.00103 ± 0.00064 beats. These results reproduce the earlier ordering and show that a total-only description is inadequate for this family of layouts. They also suggest that equal mean density does not by itself predict equal delays: the 960-site result exceeds a prior ring1000 result with comparable mean density but only 66 occupied sites (G02-P09). Dose per site and spatial coverage still covary, so this does not isolate a unique spatial law.

## Experiment

All runs used `ring1000`, fine gate timing, duration 2 beats, and 30 repeats. Two kivs were released from station 100, one in each direction; gates 100 and 99 recorded their first crossings. Each of five blocks contained empty, 33-, 66-, 99-, 330-, and 960-site conditions in randomized order. Every loaded condition contained exactly 990 sarn units. The occupied-site counts and doses were: 33 × 30; 66 × 15; 99 × 10; 330 × 3; and 960 × 1.03125.

To keep the source region clear, candidate load sites were all ring stations at circular distance greater than 15 from station 100 (969 eligible sites). For each site count n, n approximately evenly spaced sites were selected from this candidate list by indices `floor((i+0.5)*969/n)`, for i = 0,…,n−1. The grids were not nested. The empty condition had no deposits. Randomized blocks pair each loaded run with an empty control, reducing sensitivity to between-run variation.

## Results

The table gives loaded-minus-empty shifts. Direction-specific uncertainties and the direction-averaged uncertainty are standard errors across the five within-block contrasts (not repeat-level errors).

| Occupied sites × dose | Forward shift | Reverse shift | Direction-averaged shift |
|---|---:|---:|---:|
| 33 × 30 | 0.01134 ± 0.00082 | 0.01332 ± 0.00033 | 0.01233 ± 0.00049 |
| 66 × 15 | 0.01479 ± 0.00042 | 0.01657 ± 0.00100 | 0.01568 ± 0.00049 |
| 99 × 10 | 0.01667 ± 0.00086 | 0.01846 ± 0.00066 | 0.01756 ± 0.00050 |
| 330 × 3 | 0.01959 ± 0.00047 | 0.02109 ± 0.00047 | 0.02034 ± 0.00026 |
| 960 × 1.03125 | 0.02096 ± 0.00064 | 0.02177 ± 0.00067 | 0.02136 ± 0.00060 |

The direction-averaged increment was 0.00336 ± 0.00063 beats from 33 to 66 sites, 0.00188 ± 0.00038 from 66 to 99, 0.00278 ± 0.00041 from 99 to 330, and 0.00103 ± 0.00064 from 330 to 960. Thus the series is ordered upward, while the last increment is small relative to its block-level uncertainty. Forward and reverse shifts were positive at every dose/layout, though not identical.

The 33-, 66-, and 99-site values agree in ordering and approximate scale with the earlier nested-layout experiment (G02-P05). Extending the series shows a further increase through 330 sites; the change from 330 to 960 is less certain and may indicate a leveling response. The 960-site load has mean density 0.99 per ring station, close to the 66 × 15, 990-total layout in G02-P09, but its shift is larger by about 0.0057 beats. That cross-study contrast is consistent with spatial subdivision/coverage mattering beyond mean density, but should be tested in direct randomized comparisons. The observations do not establish whether the response tracks occupied-site count, dose per site, a spatially integrated quantity, or another feature of these layouts. Earlier work also cautions that the remote-load effect is context-dependent (G02-P03).

## Testable claims

1. On `ring1000` with station 100 empty and the stated approximately uniform layouts, 990 units divided among 33, 66, 99, 330, and 960 eligible sites should produce increasing direction-averaged first-step shifts in that order; the 330-to-960 increment may be substantially smaller than earlier increments.
2. A direct randomized comparison of 66 × 15 and 960 × 1.03125 layouts, matched for total and mean density, should yield a larger shift for the more finely subdivided layout if the difference reported here is reproducible.
3. These results reject a total-sarn-only account for this tested layout family, but do not establish an exact rule for dose or spatial arrangement. A discriminating follow-up should independently manipulate site count, dose, and spatial pattern, including replicated matched-density contrasts.

## Data

Each entry is a 30-repeat run; entries are in block order. Empty: `run_ffe15f834dd3`, `run_1e73b8eedd99`, `run_4ab4e1d7c605`, `run_8f10ffe29ddb`, `run_a718d98fbfb2`. 33 × 30: `run_fae1cc38380a`, `run_7cbc14d0d243`, `run_c7257a78a9f9`, `run_ef99dc4d5184`, `run_5238cfb3b7cf`. 66 × 15: `run_adc3d03a1302`, `run_e87212e29947`, `run_fb7af687f637`, `run_071ca0a23601`, `run_3d20e0b2e1cc`. 99 × 10: `run_748dcabab92c`, `run_abb38652f4ab`, `run_6ae999770e0d`, `run_6cf9efad81e0`, `run_c9bf173d8fe8`. 330 × 3: `run_fc87da654c99`, `run_d3bbd511722f`, `run_b9e80948c607`, `run_a97edfb42f8f`, `run_d7bfbc0c368d`. 960 × 1.03125: `run_f9f2d992df14`, `run_e8a2345f143f`, `run_7d3ded86947b`, `run_acd32ef8c8f6`, `run_c9d2b4f30082`.
