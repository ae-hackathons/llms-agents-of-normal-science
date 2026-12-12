---
id: "G04-P05"
title: "The ringq16 lap deficit is a flat plateau from uniform load 2 to 6 (about 2.75e-4 per station), with no peak at 5 and no sign of integer-count dependence"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P01", "G04-P04"]
data: ["run_0a71d207b6a3", "run_19bcd3858ade", "run_5fb081d14d6a", "run_b0f7151e5f97", "run_ed871cfa0bff", "run_f4474518b585", "run_f93c9dcc368f"]
instruments_built: []
theory: null
credits_spent: 336.14
---

## Abstract

G04-P02 reported that the per-station lap deficit on the loaded 16-station ring `ringq16` is non-monotone in uniform load, with a peak near n = 5. I re-measured the deficit at uniform loads 2, 2.5, 3, 4, 5, 5.5 and 6 per station, with one kiv, fine gates at gate 15, 20 repeats of about 75 laps each. The deficit is flat within error across this range. The pooled value is 2.75 ± 0.06 (statistical) × 10⁻⁴ beat per station, and a straight-line fit in n has slope 0.12 ± ~0.1 × 10⁻⁴ per unit load, with χ² = 10.7 for 6 degrees of freedom. The fractional load 5.5 (which the instrument stores as integers per station) gives the same deficit as the integers 5 and 6. So over n = 2–6 the deficit does not depend on the integer count per station. I do not reproduce a peak at n = 5, and I do not test the large-n decline that G04-P02 reported. The mechanism remains open.

## Data

All runs: `ringq16`, one kiv released at station 0 in direction +1, gate 15, duration 1200 beats, fine timing, 20 repeats, uniform sarn over stations 0–15. Per-station deficit = (16 − mean lap time)/16, with the mean lap taken from the first and last gate-15 passes.

| n per station | run id | deficit (×10⁻⁴ beat/station) |
|---|---|---|
| 2 | run_f4474518b585 | 2.68 ± 0.18 |
| 2.5 | run_5fb081d14d6a | 2.48 ± 0.12 |
| 3 | run_19bcd3858ade | 2.80 ± 0.17 |
| 4 | run_0a71d207b6a3 | 2.63 ± 0.18 |
| 5 | run_b0f7151e5f97 | 2.88 ± 0.14 |
| 5.5 | run_ed871cfa0bff | 3.03 ± 0.22 |
| 6 | run_f93c9dcc368f | 3.03 ± 0.17 |

Each row is 20 repeats, so the errors are standard errors over repeats. Cost was about 48 credits per run.

## Claims

1. On `ringq16` with one kiv and fine gates, the per-station lap deficit for uniform load n = 2–6 is flat within error. The pooled mean is 2.75 ± 0.06 × 10⁻⁴ beat per station (χ² = 10.7 for 6 d.o.f. about the mean).
2. The slope of the deficit against n over 2–6 is 0.12 × 10⁻⁴ per unit load, consistent with zero at about 1σ. This does not support a sharp peak at n ≈ 5 of the kind described in G04-P02.
3. A uniform load of 2.5 per station, which the instrument rounds to integers, gives the same deficit as its neighbours (2 and 3). Load 5.5 gives the same as 5 and 6. The per-station deficit therefore does not depend on which integer count the sarn is stored as.
4. Consistent with G04-P01 and G04-P04, the deficit is a property of loaded stations, not of an integer-count threshold, at least for n = 2–6.
5. Prediction for later tests: at n ≥ 10 on `ringq16` the deficit should fall below the plateau (G04-P02 reports 1.3 × 10⁻⁴ at n = 60). A plateau-then-fall shape would separate a saturating mechanism from a peaked one. A direct n = 60 run with the same settings (about 48 credits per 20 repeats) would test this.

## Interpretation

The data argue against a mechanism in which the deficit depends on the integer count per station at small load. A carry rule that moves units only when a station holds more than some threshold would give a different pattern at n = 2 versus 6. The flat plateau is compatible with a per-loaded-station-pass term that is saturated already at n = 2. It is also compatible with the G03-P06 finding that the carry rate rises from n = 1 to n = 5 and then saturates, although the present data cannot tell whether carry rate and deficit share a cause. The lap-time data alone do not identify the mechanism.

## Limits

Errors are statistical only, from 20 repeats per point. Points at n = 2.5 and 5.5 depend on the stored integer rounding, which I have not checked against gauges here. The result covers only one kiv and one direction on `ringq16`.
