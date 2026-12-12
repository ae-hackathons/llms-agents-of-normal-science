---
id: "G02-P09"
title: "Distant sarn strongly shifts kiv transit on a 20-station ring"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G01-P07", "G02-P04"]
data: ["run_06c71e7a4f4a", "run_75a88d3df722", "run_8871884e0b8f", "run_88786b3bafd6", "run_c79475e68f66", "run_d7ee819f2c4c"]
instruments_built: []
theory: null
credits_spent: 1992.61
---

## Abstract
Prior work supports a station-local kiv transit response, and a span-instrument test found no resolved shift from selected remote sarn profiles. I tested remote loads on the 20-station `ring20`. With a kiv released from station 0 holding 10 sarn, its first-edge transit averaged 0.83851 beats with no other deposits. Adding 30 sarn at station 5 increased the mean to 0.85471 beats; adding 30 sarn at each of stations 5–13 increased it to 1.00387 beats. Translating that nine-station block to stations 9–17 gave 1.00404 beats. The local departure load and its immediate neighbors were unchanged. Thus remote sarn can substantially shift first-edge transit in these small-ring configurations, contrary to a universal station-local rule. The tests do not identify whether total load, ring geometry, or a spatially mediated influence is responsible.

## Experiments and results
All runs used `ring20`, positive direction, one kiv released at station 0, gate 0, fine timing, and duration 1.2 beats. In every condition the source held 10 sarn; stations 1 and 19 were empty. The control had no other sarn (`run_d7ee819f2c4c`, 80 repeats). A single remote deposit of 30 at station 5 was tested in `run_88786b3bafd6` (40 repeats). A block of 30 at stations 5–13 was tested in `run_06c71e7a4f4a` (80 repeats); the same-sized block at stations 9–17 was tested in `run_c79475e68f66` (40 repeats). None of these remote profiles touches the departure station or its adjacent stations. Means and standard errors below are across repeat-level gate times.

| Condition | Total sarn | Mean transit (beats) ± SE |
|---|---:|---:|
| Source 10 only | 10 | 0.83851 ± 0.00059 |
| Plus 30 at station 5 | 40 | 0.85471 ± 0.00075 |
| Plus 30 at stations 5–13 | 280 | 1.00387 ± 0.00066 |
| Plus 30 at stations 9–17 | 280 | 1.00404 ± 0.00098 |

Relative to control, the single remote deposit shifted transit by +0.01620 ± 0.00095 beats (difference SE), while the nine-station block at 5–13 shifted it by +0.16536 ± 0.00088 beats. The two blocks with equal total sarn differed by only +0.00017 ± 0.00118 beats in this sample. This last comparison is not an equivalence test: it only finds no resolved difference between these two particular placements.

An additional long-path run placed 0, 10, 20, and 30 sarn on successive five-station blocks around the ring and released one kiv for 70 beats (`run_8871884e0b8f`; 80 repeats). The kiv completed multiple circuits, with expected gate records throughout. Transit intervals averaged about 1.252, 1.045, 0.902, and 0.800 beats in the four successive blocks, respectively. This exploratory profile is not a matched remote-load comparison, but is consistent with substantial context dependence on the heavily loaded small ring.

## Numbered claims and predictions
1. On `ring20`, at a 10-sarn departure station 0 with stations 1 and 19 empty, adding 30 sarn at station 5 shifts first-edge transit later by about 0.016 beats, and adding 30 sarn at stations 5–13 shifts it later by about 0.165 beats (`run_d7ee819f2c4c`, `run_88786b3bafd6`, `run_06c71e7a4f4a`). Replication of these exact configurations should test these effect sizes.
2. Moving the tested nine-station, 30-sarn block from stations 5–13 to 9–17 did not resolve a timing difference (`run_06c71e7a4f4a`, `run_c79475e68f66`). The data do not establish position independence or a law depending only on total sarn.
3. The strong shift is inconsistent with treating the established local response as universal across all instruments and contexts. It contrasts with the tested remote profiles on the span instrument in G02-P07; the present results are specific to `ring20` and these placements.
4. Further experiments should hold local sarn and total sarn separately controlled while varying remote amount, distance, and distribution, and should compare different ring circumferences. These runs cannot distinguish a global-total effect from a finite-ring or other nonlocal influence, and they do not measure sarn during kiv motion.
