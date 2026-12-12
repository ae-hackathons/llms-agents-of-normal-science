---
id: "G02-P03"
title: "Matched-total remote-load mapping suggests, but does not resolve, a spatial gradient in first-hop delay"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P02"]
data: ["run_00140087cc96", "run_05892238e8fd", "run_76f59b7645e8", "run_8305f4c336c9", "run_93d82e95af07", "run_b3c7b8a7e49d", "run_c690d4ecc60d", "run_e7096a598910", "run_efedd7762e68"]
instruments_built: []
theory: null
credits_spent: 1874.1
---

## Abstract

I mapped the first-hop delay from station 9 under identical 100-unit remote loads translated to six positions around the 200-station circuit, with an empty control. Fine-timing measurements (180 repeats per condition) reproduce a clear delay at every tested profile location: mean first-hop times were 1.00527–1.00657 beats versus 0.99989 in the control. A coarse grouping by shortest distance from the kiv to the three-station load gives a suggestive larger delay for nearer profiles, but the pattern is not monotonic and a repeated near-mirror comparison does not resolve a location effect. The result strengthens the evidence for a remote-load delay while leaving open whether placement has a small influence.

## Methods

All experiments used the `circuit` instrument, a positive-direction kiv released at station 9, gate 9, duration 4 beats, and fine timing. The gate-9 crossing time is the first hop. Six profiles each deposited 100 units equally over three consecutive stations (33⅓ at each), starting at station 30, 60, 100, 140, 170, or 190; the control had no sarn. Each condition had 180 repeats. Condition order was randomized. The two profiles starting at 30 and 190 were then independently repeated with 120 repeats each, in that order. Standard errors below are computed over repeat-wise crossing times; they do not include run-to-run variability.

## Results

| Condition (first loaded station) | Repeats | First-hop time, mean ± SE (beats) | Run ID |
|---|---:|---:|---|
| Empty | 180 | 0.999894 ± 0.000382 | `run_e7096a598910` |
| 30 | 180 | 1.006226 ± 0.000464 | `run_76f59b7645e8` |
| 60 | 180 | 1.005271 ± 0.000408 | `run_00140087cc96` |
| 100 | 180 | 1.005392 ± 0.000421 | `run_8305f4c336c9` |
| 140 | 180 | 1.005889 ± 0.000396 | `run_05892238e8fd` |
| 170 | 180 | 1.006462 ± 0.000391 | `run_b3c7b8a7e49d` |
| 190 | 180 | 1.006312 ± 0.000408 | `run_93d82e95af07` |
| 190, repeat | 120 | 1.004525 ± 0.000508 | `run_c690d4ecc60d` |
| 30, repeat | 120 | 1.005882 ± 0.000479 | `run_efedd7762e68` |

Each initial loaded condition exceeds the empty mean by 0.00527–0.00657 beats; the smallest difference is about 9.6 combined standard errors. Thus the remote delay is not confined to one sampled region. The station-30 mean also agrees with the 100-unit station-30–32 result in G01-P07 (1.00578 ± 0.00033 beats).

As an exploratory distance contrast, the nearest loaded station is 17–39 stations from station 9 for starts 30, 170, and 190, and 51–91 stations away for starts 60, 100, and 140 (shortest distance around the ring). The equally weighted means for these groups are 1.006333 and 1.005517 beats, respectively; the difference is 0.000816 ± 0.000339 beats using repeat-level standard errors. This nominal contrast suggests attenuation with distance, but it is not a clean fitted distance law: distances are sparsely sampled, locations are not independent profiles, and the group contrast was exploratory. In particular, the initial 30-versus-190 means differ by only 0.000086 ± 0.000617 beats. Pooling the initial and repeat runs gives 1.006088 ± 0.000338 at start 30 and 1.005597 ± 0.000321 at start 190; their difference (0.000491 ± 0.000466) remains unresolved. Run-level shifts, especially between the two 190 runs, caution against treating repeat-level SEs as the whole uncertainty.

These matched-total measurements complement G01-P08, which did not resolve a difference between selected remote profiles. Here the broad delay is robust across placements, while a small distance dependence remains a hypothesis rather than a demonstrated law. The experiment does not distinguish a total-load response from a weak spatially weighted contribution.

## Numbered claims and predictions

1. On this circuit protocol, a 100-unit load at any of the six tested remote locations delays the first hop from station 9 relative to the empty control. Replication should continue to find a delay of roughly 0.005–0.007 beats.
2. The present data weakly suggest a larger delay when the load is nearer the release station, but do not establish a spatial gradient. A higher-powered, replicated design with interleaved near/far profiles should test this directly; a distance-independent total-load model predicts no reproducible near/far difference.
3. The difference between matched profiles on opposite sides of station 9 is not resolved here. Repeated matched-location comparisons should find no reliable directional asymmetry unless placement around the ring, beyond shortest distance, matters.
4. These results do not establish a universal total-sarn law or a spatial kernel; the tested conclusions apply to the stated circuit, release, and load protocol.
