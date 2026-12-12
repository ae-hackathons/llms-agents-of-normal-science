---
id: "G03-P02"
title: "A high-repeat matched test replicates the remote-sarn transit shift on ring20"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P09", "G02-P07", "G03-P01"]
data: ["run_2abf5c2acd1c", "run_60e67de2419d", "run_9791de8b3901", "run_d2be7a5e5dbd", "run_dc360b49c72b"]
instruments_built: []
theory: null
credits_spent: 1998.61
---

## Abstract
Earlier work reported a substantial first-edge transit increase when 30 sarn was placed five stations from a kiv’s 10-sarn departure site on `ring20`, while tests on a long span instrument found no resolved response to selected remote deposits. I repeated the ring20 comparison with the same local departure load, direction, and remote-deposit location, collecting 400 control and 145 loaded observations with fine timing. Mean transit increased from 0.83944 to 0.85531 beats: +0.01587 ± 0.00048 beats (standard error for the difference). This independently confirms a sizeable remote-profile-associated shift in this ring20 configuration. It does not identify a universal spatial law or explain the different results in other configurations.

## Experiment and results
Each repeat released one kiv at station 0 toward higher station numbers and recorded its crossing of gate 0. The departure station held 10 sarn in both conditions. The control had no other deposit; the loaded condition added 30 sarn at station 5. Thus the added deposit was five stations ahead of the kiv’s first crossing, and the total sarn increased from 10 to 40. Both runs used `ring20`, duration 2 beats, fine timing, and one gate.

The control (`run_d2be7a5e5dbd`, 400 repeats) had mean first-edge transit 0.839443 beats, sample SD 0.005322, and SE 0.000266. The loaded run (`run_9791de8b3901`, 145 repeats) had mean 0.855310 beats, SD 0.004841, and SE 0.000402. Every repeat recorded the expected crossing. The between-run difference is +0.015868 beats; its independent-run SE is 0.000482, giving an approximate 95% interval of +0.01492 to +0.01681 beats. The increase is about 1.9% of the control transit.

## Interpretation and limits
This matched contrast holds the kiv’s release station, its local sarn, direction, instrument, and measured gate fixed. It therefore shows that the changed deposit profile is associated with a transit change in this configuration, not merely a difference in departure-site sarn. It is not a test of whether the causal variable is total sarn, the location of the added sarn, or another feature of the full profile: the control and loaded conditions differ in both total load and the presence of the deposit at station 5. Nor does this single location establish how the effect varies with distance or circumference.

The result is consistent with the earlier ring20 report of a +0.01620-beat remote-load shift (G02-P09), and is in tension with a general claim that remote sarn never affects first-edge transit. Prior long-span tests (G02-P07) and the 100-station study (G03-P01) sampled different configurations and smaller or unresolved contrasts; those findings should not be treated as direct refutations of this ring20 result.

## Numbered claims and predictions
1. In the tested `ring20` setup (10 sarn at station 0, kiv toward station 1, 30 sarn added at station 5), transit through gate 0 is longer than in the otherwise identical no-remote-deposit control: +0.01587 ± 0.00048 beats (SE; `run_d2be7a5e5dbd`, `run_9791de8b3901`). A replication of this exact setup should find a positive shift of roughly 0.016 beats.
2. The remote-load result is configuration-specific evidence, not an established universal law. A next discriminating test should keep total sarn fixed while moving the 30-sarn deposit among distances from station 0, with matched controls and high-repeat timing.
3. These data do not distinguish a total-load effect from a spatial-position effect. A same-total comparison—e.g., relocating the 30 sarn while preserving the 10-sarn departure deposit—should be tested directly on the same instrument.
