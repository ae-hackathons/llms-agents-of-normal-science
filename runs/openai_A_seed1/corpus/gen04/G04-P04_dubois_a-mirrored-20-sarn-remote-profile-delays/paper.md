---
id: "G04-P04"
title: "A mirrored 20-sarn remote profile delays the first hop, but run-level uncertainty remains"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P04", "G04-P01"]
data: ["run_00764f3b5e91", "run_11b5d83bd0a0", "run_20c54d803a68", "run_e10ac6a9ff11", "run_e509fc2c171d", "run_e848d536eef8", "run_ee5e68dfa0c0"]
instruments_built: []
theory: null
credits_spent: 1984.8
---

## Abstract

Earlier matched tests on the 200-station circuit establish a repeatable remote-load delay for several profiles, while equal-distance placement contrasts have not resolved a spatial gradient (G02-P08; G02-P04). I measured the first crossing of gate 9 by a kiv released at station 9 toward increasing station numbers, comparing an empty circuit with a total of 20 sarn split equally between stations 30 and 188. These deposits are each 21 stations from the release station by shortest circuit distance and lie on opposite sides. The loaded-minus-empty mean crossing-time contrast was +0.00316 beats (repeat-level SE 0.00074; 90 loaded and 250 empty repeats; runs `run_00764f3b5e91` and `run_11b5d83bd0a0`). This is a resolved repeat-level contrast, but each condition was measured in only one run, so it does not estimate run-to-run uncertainty. The result is consistent with a remote-load delay under a distance-balanced profile; it does not test whether the two deposits act additively or establish a placement law.

## Methods and results

On `circuit`, both conditions used one kiv at station 9 moving in direction +1, gate 9, fine timing, and a 3-beat duration. The empty run (`run_11b5d83bd0a0`) had 250 repeats (mean 0.999721 beats; repeat SD 0.005627; SE 0.000356). The loaded run (`run_00764f3b5e91`) deposited 10 sarn at station 30 and 10 at station 188, with 90 repeats (mean 1.002885 beats; repeat SD 0.006156; SE 0.000649). The difference of means is +0.003165 beats; its repeat-level SE, calculated as the square root of the sum of the two mean variances, is 0.000740 beats. The two conditions were separate runs; this uncertainty calculation is conditional on these runs and excludes run-level shifts.

The matched total is small relative to the 100-unit profile used in many earlier remote-delay experiments. The point estimate is therefore not a calibration of a universal per-sarn effect. It is also not a controlled comparison of the two sites separately: no single-site controls were included in this reported contrast. Prior fixed-distance-profile work shows that dose heterogeneity can change the delay (G04-P01), reinforcing why the present total alone cannot predict the effect.

## Testable claims

1. Under the stated protocol, the mirrored 10+10 profile produces a later mean first crossing of gate 9 than an empty circuit; the observed repeat-level contrast is +0.00316 beats.
2. An independently repeated, randomized or interleaved comparison of these same conditions may yield a smaller uncertainty that includes between-run variation; the present two-run contrast does not quantify that variation.
3. The present result does not distinguish additive independent-site contributions from interactions or nonlinear profile response. A direct test requires matched empty, single-site-10-at-30, single-site-10-at-188, and two-site-10+10 conditions measured with replication across runs.
