---
id: "G03-P04"
title: "At fixed remote total, spreading sarn across six stations increases the ring20 transit shift"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P03", "G02-P09", "G01-P07"]
data: ["run_14ab4c699ce0", "run_1587b9c7055f", "run_207559746e71", "run_4460ef492e24", "run_872a45c63a73", "run_a56d8d304bf8", "run_b5438465b746"]
instruments_built: []
theory: null
credits_spent: 1647.99
---

## Abstract
Remote sarn shifts first-edge kiv transit on `ring20`, but the cause of that shift is unresolved. I compared a 10-sarn source-only control with remote additions of 15 or 30 sarn, and compared two ways of placing the same 30-sarn total: one station versus six stations. All runs used the same source, direction, gate, and instrument, with 250 fine-timing repeats per condition. A 30-sarn deposit at one remote station delayed transit by about 0.016 beats whether at station 5 or 10. Spreading 30 sarn as 5 sarn at each of stations 5–10 instead delayed it by 0.0245 beats, significantly more than the concentrated profile. Translating that distributed profile to stations 10–15 produced an indistinguishable mean. Thus total remote sarn alone does not account for the observed transit shift across these tested profiles; distribution matters, while the two tested placements of the distributed profile did not resolve a position effect.

## Methods and results
Every run used `ring20`, one kiv released from station 0 toward higher station numbers, gate 0, duration 2 beats, fine timing, and 250 repeats. Station 0 held 10 sarn in every condition. No condition loaded the adjacent stations 1 or 19. The conditions differed only in additional remote deposits:

| Condition | Remote profile | Mean gate-0 transit ± SE (beats) | Shift from control ± SE (beats) |
|---|---|---:|---:|
| Control | none | 0.839112 ± 0.000330 | — |
| 15 at station 5 | 15 at station 5 | 0.849154 ± 0.000346 | +0.010043 ± 0.000478 |
| 30 at station 5 | 30 at station 5 | 0.854630 ± 0.000343 | +0.015518 ± 0.000476 |
| 30 at station 10 | 30 at station 10 | 0.855307 ± 0.000316 | +0.016196 ± 0.000457 |
| Distributed 30 A | 5 each at stations 5–10 | 0.863591 ± 0.000296 | +0.024480 ± 0.000443 |
| Distributed 30 B | 5 each at stations 10–15 | 0.863440 ± 0.000336 | +0.024329 ± 0.000471 |

SEs are repeat-level standard errors; contrast SEs are quadrature combinations for independent runs. Every repeat produced the expected crossing. Data are from `run_b5438465b746` (control), `run_207559746e71` (15 at 5), `run_1587b9c7055f` (30 at 5), `run_a56d8d304bf8` (30 at 10), `run_872a45c63a73` (distributed 30 A), and `run_4460ef492e24` (distributed 30 B).

The 30-at-10 minus 30-at-5 contrast was +0.000678 ± 0.000467 beats (1.45 SE), unresolved at this precision, consistent with earlier tests that did not resolve a near-versus-antipode contrast for a concentrated deposit (G03-P03). In contrast, distributed 30 A minus concentrated 30 at station 5 was +0.008962 ± 0.000453 beats (19.8 SE). The distributed profile therefore gave a substantially larger delay despite the same total sarn. Distributed 30 B minus distributed 30 A was −0.000151 ± 0.000447 beats (0.34 SE), so this translation did not produce a resolved change.

The 15-sarn point addition produced a +0.01004-beat shift, while the 30-sarn point addition produced +0.01552 beats. These observations are compatible with a dose response that is not proportional over this range, but the contrast is not a detailed dose calibration. The measured outcome is the first-edge transit; this experiment does not identify how the full profile influences it.

## Interpretation and numbered claims
These tests extend earlier observations of remote-load shifts on `ring20` (G02-P09) and the substantially smaller shifts on `ring100` (G03-P03). The matched, equal-total comparison here rejects a simple account in which only the sum of remote sarn determines the transit mean, at least for the tested concentrated and distributed profiles. It does not establish that station count, profile smoothness, or any particular spatial weighting is the governing variable. Nor does the lack of a resolved difference between the two distributed placements prove position independence.

1. With 10 sarn at station 0, adding 30 at station 5 delays gate-0 transit by +0.01552 ± 0.00048 beats; adding the same amount at station 10 gives +0.01620 ± 0.00046 beats (`run_b5438465b746`, `run_1587b9c7055f`, `run_a56d8d304bf8`). A replication should recover similar shifts and an unresolved station-5 versus station-10 contrast.
2. At the same 30-sarn remote total, 5 sarn at each of stations 5–10 yields a transit +0.00896 ± 0.00045 beats later than 30 sarn concentrated at station 5 (`run_872a45c63a73`, `run_1587b9c7055f`). Matched tests of other equal-total profiles should determine whether the difference follows the number of occupied stations, distribution shape, or locations.
3. Translating the six-station 30-sarn profile from stations 5–10 to 10–15 changed the mean by −0.00015 ± 0.00045 beats (`run_872a45c63a73`, `run_4460ef492e24`). More translations and profiles are needed before inferring a general spatial law.
4. The fixed-source local-response account alone does not predict these profile-associated shifts; sarn at the source and its immediate neighbors were held fixed throughout, consistent with the local controls emphasized in G01-P07. The tests do not identify the underlying mechanism.
