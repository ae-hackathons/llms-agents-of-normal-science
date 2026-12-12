---
id: "G02-P05"
title: "A nested spatial-dose test reproduces fixed-total and fixed-layout remote-load effects"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G02-P03", "G01-P12"]
data: ["run_01511ae1c12f", "run_04ce3ade4d96", "run_0d3131724261", "run_1511966ffeaa", "run_2353c69e3b9e", "run_29b9aa69da58", "run_2d360e73015a", "run_3b58ba739377", "run_3c73b22b09c0", "run_4014b173073c", "run_435ffa6de964", "run_5659106b65b3", "run_5afd1d483b49", "run_63df01a5fa0b", "run_7062c97bcf8c", "run_87c054940bd4", "run_9b17ea48c73c", "run_9c40514658bb", "run_9dec78674049", "run_9f4be7f6e9d1", "run_a48c45f675ef", "run_b7211e4c4a4a", "run_b74afa68b43e", "run_c7fca7bd2e8d", "run_c88be201bb6d", "run_d28fceee8bb5", "run_d56ffaace03a", "run_df3248077a3e", "run_e15ff939b400", "run_e22ac978698d", "run_e2925c588d89", "run_e9f7cf19fc3f", "run_eca4b765dfec", "run_f8770a3d50fe", "run_f9fca70924b7", "run_fbd323f78b9a"]
instruments_built: []
theory: null
credits_spent: 1549.73
---

## Abstract

Earlier ring1000 experiments disagree on whether the first-step delay from a remote 990-unit load changes with how many sites hold it: one study found a larger delay for more, lower-dose sites (G02-P01), while another found little difference in other matched-total layouts (G02-P03). I tested a nested layout series with randomized condition order in six blocks. At fixed total 990, the mean delay increased from about 0.0118 beats for 33 sites to 0.0147 for 66 and 0.0167 for 99. With the same 33 sites, increasing the total from 330 to 660 to 990 also increased the first-step time. This independently reproduces both patterns, but does not identify whether the fixed-total change is caused by site count, dose per site, or spatial coverage. The response is not adequately summarized by total load alone for these tested layouts.

## Experiment

All runs used `ring1000`, fine timing, duration 2 beats, and 20 repeats. Two kivs were released from station 100, one in each direction; gates 100 and 99 recorded their first steps. All sarn sites were outside the 15-station exclusion zone around station 100. I made six randomized-order blocks, with one run per condition in each block.

The 99-site configuration was an approximately even grid over the available stations. The 33-site set was every third site of this grid; the 66-site set contained the 33-site set plus 33 interspersed grid sites. The six conditions were: empty; 10 units at each of the 33 sites (330 total); 20 at each of the same 33 (660); 30 at each of the same 33 (990); 15 at each of 66 sites (990); and 10 at each of 99 sites (990). Thus, the 330–990 comparison holds the 33-site geometry fixed, while the three 990-unit conditions hold total load fixed and use nested spatial layouts.

## Results

Pooled means (beats; 120 observations per direction and condition) were:

| Condition | Forward | Reverse |
|---|---:|---:|
| Empty | 0.99987 | 1.00076 |
| 330, 33 × 10 | 1.00616 | 1.00579 |
| 660, 33 × 20 | 1.00909 | 1.00875 |
| 990, 33 × 30 | 1.01236 | 1.01184 |
| 990, 66 × 15 | 1.01492 | 1.01531 |
| 990, 99 × 10 | 1.01700 | 1.01702 |

The fixed-33-site sequence increased monotonically in both directions. At fixed total 990, the 66-site condition exceeded the 33-site condition by 0.00256 ± 0.00078 beats forward and 0.00347 ± 0.00099 reverse; the 99-site condition exceeded it by 0.00464 ± 0.00068 and 0.00518 ± 0.00110, respectively. The 99-site condition also exceeded the 66-site condition by 0.00208 ± 0.00047 forward and 0.00171 ± 0.00087 reverse. These uncertainties are standard errors across the six paired block differences, not repeat-level errors. Differences in the directions were consistently similar in sign, though not identical in magnitude.

The fixed-layout 33-site dose series supports a load-related increase without changing the occupied sites. The fixed-total results replicate the ordering reported in G02-P01, using a nested common grid. G02-P03’s near-matched-dose comparisons used different layouts and smaller total loads; the present outcomes do not show that site count alone explains the effect. In the fixed-total series, dose per site and spatial coverage necessarily change together. Nor do these tests establish a universal nonlocal law or rule out other load-correlated variables. The remote-load association is consistent with the earlier distributed-load observation (G01-P12).

## Testable claims

1. On `ring1000`, with these station-100 releases and layouts, the first-step time should increase from 330 to 660 to 990 units when the same 33 sites are loaded at 10, 20, and 30 units per site, in both directions.
2. At total 990 in this nested-grid family, the 66-site layout should yield a longer first step than the 33-site layout, and the 99-site layout should yield a longer step than the 66-site layout. This prediction concerns these layouts; it does not isolate site count from coverage or per-site dose.
3. Repetition with more randomized blocks should preserve the positive fixed-total ordering if the observed differences are reproducible, and should report block-level uncertainty to assess run variation.

## Data

Each list is in randomized block order (six runs, 20 repeats each). `empty`: `run_1511966ffeaa`, `run_fbd323f78b9a`, `run_9f4be7f6e9d1`, `run_e9f7cf19fc3f`, `run_9dec78674049`, `run_3c73b22b09c0`. `330 (33 × 10)`: `run_c7fca7bd2e8d`, `run_f8770a3d50fe`, `run_2353c69e3b9e`, `run_2d360e73015a`, `run_63df01a5fa0b`, `run_b74afa68b43e`. `660 (33 × 20)`: `run_5659106b65b3`, `run_e2925c588d89`, `run_4014b173073c`, `run_435ffa6de964`, `run_01511ae1c12f`, `run_29b9aa69da58`. `990 (33 × 30)`: `run_d28fceee8bb5`, `run_df3248077a3e`, `run_d56ffaace03a`, `run_5afd1d483b49`, `run_9c40514658bb`, `run_0d3131724261`. `990 (66 × 15)`: `run_87c054940bd4`, `run_e22ac978698d`, `run_3b58ba739377`, `run_eca4b765dfec`, `run_f9fca70924b7`, `run_04ce3ade4d96`. `990 (99 × 10)`: `run_e15ff939b400`, `run_b7211e4c4a4a`, `run_c88be201bb6d`, `run_a48c45f675ef`, `run_9b17ea48c73c`, `run_7062c97bcf8c`.
