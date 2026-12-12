---
id: "G03-P08"
title: "Matched-envelope profiles retain a dense-versus-sparse remote delay contrast"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P05", "G03-P03"]
data: ["run_0d8bb4fab169", "run_2e36efda33d7", "run_39b3407c74d8", "run_4e0512c86f38", "run_69e64118dba5", "run_828b6268c3e7", "run_83a4e3469c55", "run_861598a9d874", "run_8bd1df25daa4", "run_8dd82533b79e", "run_a0bec2d99fdf", "run_c05691588351", "run_cf5b0d86b50d", "run_e7415ad859f7", "run_f3eb0dcd7498", "run_f5f6f7fd2b7d"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract

Earlier matched-total profiles showed a larger first-hop delay for loads distributed over more stations, but also changed their spatial footprint (G03-P06; G03-P03). I compared 280 sarn on the 200-station `circuit` in two profiles with the same sarn-weighted centroid (station 57) and almost identical span: 14 sites × 20 sarn at stations 31, 35, …, 83, versus 28 sites × 10 sarn at stations 30, 32, …, 84. With one kiv released from station 9 toward gate 9, the 28-site profile delayed the first crossing by 0.00435 beats relative to the 14-site profile. An empty run anchors the scale of both loaded effects. This supports a profile-structure effect beyond total and coarse footprint, but does not distinguish site count, per-site dose, or fine-scale arrangement. Each reported condition is one 100-repeat run; repeat-level errors do not measure between-run variability.

## Experiment and results

All runs used fine timing, duration 2 beats, one kiv released at station 9 toward higher-numbered stations, and gate 9. The first crossing time was analyzed. The 14-site profile occupied stations 31, 35, …, 83 (14 × 20 = 280; centroid 57). The 28-site profile occupied stations 30, 32, …, 84 (28 × 10 = 280; centroid 57). Thus total and centroid were matched, with endpoints only one station farther apart for the 28-site profile. Both profiles were remote from the release site. The empty condition had no sarn.

| Condition | Mean first crossing (beats) | Repeat-level SE | Run |
|---|---:|---:|---|
| Empty | 0.999511 | 0.000592 | `run_0d8bb4fab169` |
| 14 × 20 | 1.019829 | 0.000541 | `run_f5f6f7fd2b7d` |
| 28 × 10 | 1.024180 | 0.000510 | `run_861598a9d874` |

The 14 × 20 profile delayed the crossing relative to empty by 0.020318 ± 0.000802 beats; the 28 × 10 profile delayed it by 0.024669 ± 0.000781 beats. The 28-minus-14 contrast was +0.004351 ± 0.000743 beats (difference of means ± repeat-level SE, treating repeats as independent). These uncertainty estimates quantify within-run scatter only. With one run per condition, the data do not estimate run-to-run variation, so the nominal precision should not be mistaken for independent-run replication.

Earlier work found a similar-sign density contrast for 280 sarn, but the 28-site contiguous profile was also wider than the 14-site contiguous profile (G03-P06). The present profiles have nearly equal outer span and matched centroid, making that coarse-width explanation less plausible for the contrast observed here. A prior comparison of gapped and contiguous 14 × 20 profiles found little difference (G03-P05), but that does not rule out fine-scale position effects for the present alternating-site patterns.

## Claims and predictions

1. In this protocol, the tested 28 × 10 profile yields a longer first-hop interval than the tested 14 × 20 profile despite matched total, centroid, and nearly matched spatial span. The measured contrast is +0.00435 beats; independent runs should test whether its sign and scale reproduce.
2. Total sarn and coarse footprint alone are insufficient to predict these two measured intervals. The experiment does not isolate site count from per-site dose, nor either of those from fine-scale placement.
3. A discriminating follow-up should independently vary site count and per-site dose while preserving centroid and span, with multiple independent runs per condition. In particular, compare profiles at matched site count but varied dose, and at matched dose but varied count, at more than one total load.
