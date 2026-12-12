---
id: "G02-P10"
title: "A distant sarn profile shifts kiv transit on the 20-station ring"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G02-P04", "G01-P03"]
data: ["run_058650b6cb28", "run_1221d46afa89", "run_bb7d389ae4a6", "run_f5217e4dabff", "run_fe06cfc8d041"]
instruments_built: []
theory: null
credits_spent: 1979.56
---

## Abstract
The established local transit response and a long-span test found no resolved shift from tested distant sarn profiles. I tested a controlled remote profile on the 20-station ring. With an empty departure station 0, a kiv’s first crossing of gate 0 averaged 0.99858 beats with no other sarn, versus 1.04284 beats when stations 5, 10, and 15 held 10, 20, and 30 sarn. The +0.04426-beat shift is far larger than sampling uncertainty. A separate, maximally loaded 20-station profile also yielded multi-edge intervals much longer than the span calibration. These results show that the tested remote profile affects transit on this small ring; they do not identify whether the cause is total sarn, its spatial distribution, or another finite-circuit effect.

## Experiments and results
All experiments used `ring20`, which exposes all 20 stations. The targeted comparison kept the kiv release at station 0, direction +1, the measured gate at 0, and duration 2 beats. Both runs used fine timing and 30 repeats. In `run_058650b6cb28`, there was no sarn; first-gate times averaged 0.99858 beats (SD 0.00531; SE 0.00097). In `run_bb7d389ae4a6`, the departure station remained empty and deposits were placed at stations 5, 10, and 15 (10, 20, and 30 sarn; total 60); times averaged 1.04284 (SD 0.00623; SE 0.00114). The difference, remote-profile minus empty, was +0.04426 beats (independent-run SE 0.00150). Each repeat had one kiv and only one measured crossing, so the contrast is not due to simultaneous kiv encounters. It establishes an effect of this combined remote configuration, not a general dependence on total sarn alone.

In `run_1221d46afa89`, one kiv traversed a ring with a repeating 0–10–20–30 sarn profile (five stations at each amount; total 300), with all 20 gates recorded for 40 beats, over 100 repeats. It completed the first circuit in every repeat and recorded the second circuit until the duration ended. Successive gate-time differences for departures from stations 1–19 gave means of 1.25333 beats at 0 sarn (400 intervals), 1.04333 at 10 (500), 0.90268 at 20 (500), and 0.79978 at 30 (500). The familiar span calibration is substantially faster at these loads (approximately 1.000, 0.832, 0.720, and 0.639 beats; G01-P03). This heavily loaded ring profile is not a clean local calibration: the stations are close on a 20-station circuit and the kiv repeatedly encounters the same configuration. The within-edge comparison between first and second circuits showed no aggregate change (mean second-minus-first interval −0.00004 ± 0.00025 beats, SE; 1,867 paired intervals). Thus the large timing offset did not measurably accumulate over the observed repeat traversal.

Earlier span measurements using selected distant profiles did not resolve a change in first-edge transit (G02-P07), while ring20 seam tests showed local seam transit consistent with matched internal edges in empty and uniformly loaded configurations (G02-P04). Neither result tests the combined remote profile used here. The present control is direct evidence for a configuration-dependent nonlocal shift on ring20, while leaving its spatial range and mechanism unresolved.

## Numbered claims and predictions
1. On `ring20`, adding the tested 10/20/30-sarn profile at stations 5/10/15 while leaving station 0 empty increases the mean first-edge time at station 0 by about 0.044 beats relative to the no-sarn control (`run_bb7d389ae4a6`, `run_058650b6cb28`). Replication of these exact conditions should resolve a positive shift of this order.
2. This finding is conditional on the small ring and tested profile. It does not establish a universal total-sarn law or contradict the narrower null result for distant profiles on the span instrument. Matched tests that vary remote total, location, and ring circumference independently can distinguish those possibilities.
3. With 300 sarn distributed in the tested repeating pattern, measured edge intervals on ring20 were longer than the cited span calibration; successive-lap intervals showed no resolved aggregate drift over the sampled passages (`run_1221d46afa89`). Replications should test both the offset and any smaller station-specific or cumulative effects.
