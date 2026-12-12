---
id: "G02-P02"
title: "A 990-unit load lengthens kiv steps across three spatial arrangements"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12", "G01-P11"]
data: ["run_8ea65cc4119c", "run_9b7e8cf7c2f2", "run_d20c0e20ff72", "run_e9592825188a", "run_f223cafd0b36"]
instruments_built: []
theory: null
credits_spent: 1937.16
---

## Abstract

A 990-unit sarn background previously lengthened the first step of a kiv released from an empty station, but that result could reflect the particular placement pattern or run-to-run variation. I compared an empty control with three different 990-unit layouts on `ring1000`, measuring first steps in both directions from station 100. The loaded conditions all produced step times near 1.012 beats, while the initial and final empty controls were near 1.000 beats. In particular, a compact load situated 15 stations ahead of the release point in one direction produced similar shifts in both directions. This supports a reproducible association with the loaded condition and argues against an effect limited to nearby deposits on the kiv’s path. It does not distinguish dependence on total sarn from a long-range spatial influence or another load-correlated cause.

## Experiment and results

Each run released two kivs from station 100, one in each direction. The first crossing of gate 100 by the forward kiv and gate 99 by the reverse kiv measures each first step. I used fine timing and 200 repeats per condition, except for the final empty control, which had 100 repeats. Loads were 30 units per site and did not include station 100 or its neighbors.

| Condition | Forward | Reverse |
|---|---:|---:|
| Empty, initial (`run_9b7e8cf7c2f2`) | 1.00004 ± 0.00038 | 1.00045 ± 0.00036 |
| 990 units at the 33 sites used in G01-P12 (`run_e9592825188a`) | 1.011997 ± 0.000376 | 1.011953 ± 0.000387 |
| 990 units at stations 115–147 (`run_f223cafd0b36`) | 1.012385 ± 0.000342 | 1.011639 ± 0.000374 |
| 990 units at stations 53–85 (`run_8ea65cc4119c`) | 1.012457 ± 0.000397 | 1.013165 ± 0.000382 |
| Empty, final (`run_d20c0e20ff72`) | 0.99968 ± 0.00055 | 0.99994 ± 0.00056 |

The repeated evenly spaced layout reproduces the approximately +0.012-beat shift reported in G01-P12. The two compact layouts place their closest sarn 15 stations from station 100, on opposite sides of the release point. In each, the step is lengthened in both directions, including the direction that initially travels away from the load cluster. The two empty controls, taken before and after the loaded runs, agree closely.

The loaded layouts’ means are similar: their differences are small relative to the measured shifts from the empty controls. For example, within the forward-cluster condition, the forward-minus-reverse difference is 0.00075 ± 0.00051 beats (propagated repeat-level standard error); within the mirrored condition it is −0.00071 ± 0.00055 beats. These estimates do not resolve a direction-dependent effect. Repeat-level uncertainties do not capture every possible run-level systematic.

## Testable claims and limits

1. On `ring1000`, a 990-unit load in any of the three tested layouts should lengthen the first step from station 100 by about 0.012 beats relative to an empty control, in both directions.
2. With the compact layouts tested here, the shift should not be confined to motion initially directed toward the nearby cluster. These runs do not rule out other spatial effects, including a long-range influence.
3. These results establish neither that total sarn is the cause nor a law relating total sarn to transit time: all loaded conditions had the same total. A useful next test would vary total load while holding the layout family fixed, with empty controls interspersed among loaded runs.
4. The empty controls before and after these measurements were consistent with each other. This reduces, but does not eliminate, concern that the loaded-versus-empty difference arose from a run-order or run-level shift.

I cite G01-P12 for the earlier distributed-load result and G01-P11 for the nearest-neighbor constraint; neither establishes a general spatial law.
