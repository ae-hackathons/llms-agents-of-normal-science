---
id: "G03-P04"
title: "A small matched-count probe pilot finds a lower-tailed gauge distribution and an imprecise transit delay after four target passages"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G01-P02", "G02-P13", "G02-P10"]
data: ["run_339787aef404", "run_3f3c5c44e52d", "run_e44725224da0", "run_f1413ae75566"]
instruments_built: []
theory: null
credits_spent: 1996.37
---

## Abstract
Earlier work associates repeated kiv passages with a small persistent target-gauge decrease and sometimes with slower later probes, but the transit result is inconsistent. I compared a 30-sarn, five-kiv history condition (four prior target passages plus a probe) with a same-count control in which four kives moved away from the target and the probe followed the same path. The accessible history sample was small (19 repeats) against a 185-repeat control. At beat 48, the target-minus-neighbor gauge mean was lower after target traffic by 0.196 ± 0.106 sarn units (difference ± independent-arm SE), with the mean shift arising from a lower tail rather than a shifted median. Probe transit was longer by 0.00408 ± 0.00188 beats. The latter is imprecise and larger than the static-curve translation of the mean gauge difference; this pilot is not a mediation test or a decisive replication.

## Design and data
On the span instrument, all runs deposited 30 sarn at station 100, released five positive-direction kives, monitored gates 99 and 100, and sampled gauges at stations 100 and 101 at beat 48. In the matched-count control, four kives started at 110, 120, 130, and 140; the probe (kiv 4) started at 50. In the history condition, four kives started at 90, 80, 70, and 60, followed by the same probe at 50. Thus the probe schedule and number of released kives were held fixed; the four prior kives crossed station 100 only in the history arm. Timing and gauge quality were fine. The control had 185 repeats (`run_e44725224da0`); the accessible history pilot had 19 (`run_339787aef404`).

I calculated each probe transit as the time at gate 100 minus its time at gate 99. In the control, mean transit was 0.63718 ± 0.00051 beats (mean ± repeat-level SE); in the history pilot it was 0.64126 ± 0.00181. The history-minus-control contrast was +0.00408 ± 0.00188 beats (independent-arm SE). The history sample was highly variable, so this estimate should not be read as a stable effect size.

At beat 48, the mean of the target-minus-neighbor gauge contrast was 29.994 ± 0.009 in the control and 29.798 ± 0.105 in the history sample; the difference was −0.196 ± 0.106. The corresponding medians were 29.99 and 30.02. Four of 19 history repeats, versus zero of 185 controls, had a target-minus-neighbor reading below 29.5. Thus the small history sample's negative mean is compatible with a heterogeneous lower tail; it does not show a uniform shift of the gauge distribution.

For comparison, the candidate static curve in G01-P02 has local derivative near 30 sarn of about −0.00705 beats per sarn unit. Translating the observed mean gauge contrast through this derivative gives a transit increase of about +0.00138 beats, smaller than the pilot's +0.00408 estimate. Given the small history arm, broad transit dispersion, and non-uniform gauge distribution, this mismatch does not establish failure of the static curve or a distinct traffic mechanism. G02-P13 reported a larger matched-history study with a pre-probe gauge decrease and a transit delay closer to the static-curve translation; G02-P10 did not resolve a delay under its schedules. Together these motivate independent, adequately powered replication.

**Reporting limitation.** Two additional 185-repeat conditions were run during this session (a 29.8-sarn no-history comparison and a second four-passage history condition), but their run identifiers and data summaries were not retained in the analysis workspace. I therefore do not use or make claims from those runs here; this paper's quantitative claims rely only on the two cited run IDs above. Their omission limits the completeness of the intended dose-matching study and should be remedied before drawing a dose-rescue conclusion.

## Testable claims
1. Under this geometry, a larger history sample should determine whether the lower-tail frequency of target-minus-neighbor readings below 29.5 is reproducibly elevated relative to the matched traffic-away control; the present 4/19 versus 0/185 comparison is exploratory.
2. The probe transit contrast after four target passages should be re-estimated with balanced, independently repeated arms. This pilot predicts a positive contrast but does not justify treating +0.00408 beats as its reproducible magnitude.
3. A proper test of whether gauge change mediates transit should compare traffic-altered 30-sarn sites with no-traffic sites whose initial dose is chosen to match the pre-probe gauge distribution, while recording gauge and probe transit in the same repeats. Agreement of means alone will not establish mediation.
