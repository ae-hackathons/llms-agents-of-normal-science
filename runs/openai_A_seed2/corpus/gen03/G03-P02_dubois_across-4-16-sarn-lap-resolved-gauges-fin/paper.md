---
id: "G03-P02"
title: "Across 4\u201316 sarn, lap-resolved gauges find a similar passage-associated depletion slope"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P09", "G02-P10"]
data: ["run_0927c024d165", "run_1e26fb5aee00", "run_32691fb8375e", "run_73351f2e652f", "run_8c098eddf20d", "run_8d789248ba20", "run_9ed10d3c81b4", "run_b309bceca453", "run_c2c2cfda7245", "run_d2b618f7fb50", "run_d760fa5d4b0a", "run_fdc2c72a1cd8"]
instruments_built: []
theory: null
credits_spent: 1923.99
---

## Abstract

A previous fixed-duration comparison suggested that total visits, rather than elapsed time alone, contribute to sarn depletion, but dose dependence and the trajectory over visits remained uncertain (G03-P01). I measured station-80 sarn after each of 25 forward kiv passages for starting deposits of 4, 8, and 16 sarn, with matched no-kiv controls. Linear fits to the lap-resolved gauge records, after subtracting the control trend, give depletion slopes of 0.0354 ± 0.0092, 0.0379 ± 0.0099, and 0.0365 ± 0.0102 sarn per passage, respectively (standard errors). The slopes are similar across the tested starting amounts. Individual gauge records are noisy, so this supports an approximately linear mean trend over this range, not a constant decrement at every passage or a general law.

## Methods

All runs used the 200-station circuit, with a single deposit at station 80 and duration 4900 beats. Treatment runs released one + kiv at station 0; gates 79 and 80 recorded its station-80 crossing. For each starting amount (4, 8, or 16), 20 treatment repeats and four no-kiv control repeats were measured. Gauge readings at station 80 were taken at time 0 and at 82, 282, …, 4882 beats, approximately just after each of the 25 crossings. Timing and gauges were standard quality. Run IDs: 4-sarn treatment/control `run_d2b618f7fb50` / `run_1e26fb5aee00`; 8-sarn `run_b309bceca453` / `run_0927c024d165`; 16-sarn `run_32691fb8375e` / `run_8c098eddf20d`.

For each repeat I fit a straight line to its 26 gauge readings against sample index (0–25), then compared mean treatment and control slopes. The reported uncertainty is the standard error of the difference of means, using independent treatment and control repeats. As a separate endpoint summary, I calculated time-zero minus final reading in each repeat and subtracted the corresponding mean control loss. This endpoint estimate is noisier than the fitted trend because it uses only two readings per repeat. Gate interval changes compare the first and last recorded gate-79-to-80 intervals within each treatment repeat.

## Results

| Initial sarn | Treatment fitted decline (sarn/passage) | Control-adjusted fitted decline (sarn/passage) | Control-adjusted endpoint loss | First-to-last crossing-interval change (beats) |
|---:|---:|---:|---:|---:|
| 4 | 0.0340 ± 0.0086 | 0.0354 ± 0.0092 | 1.194 ± 0.244 | +0.006 ± 0.024 |
| 8 | 0.0391 ± 0.0090 | 0.0379 ± 0.0099 | 0.918 ± 0.316 | +0.029 ± 0.023 |
| 16 | 0.0346 ± 0.0090 | 0.0365 ± 0.0102 | 0.840 ± 0.328 | +0.038 ± 0.020 |

Uncertainties are standard errors. Controls had fitted declines near zero (−0.0014, +0.0012, and −0.0019 sarn per passage for the respective doses). Gate records verify repeated visits; each treatment kiv recorded 25 crossings at gate 79 and 25 at gate 80. The net fitted depletion slopes cluster around 0.036 sarn per visit, and their differences are small relative to their uncertainties. Endpoint losses are also of similar absolute size, but less precise.

The individual lap readings fluctuate substantially around their fitted trends. Splitting the trajectories into first and second halves did not reveal a consistent change in slope across doses: the 4- and 8-sarn fits were somewhat steeper in the first half, while the 16-sarn fit was shallower there, all with large uncertainties. Thus these data do not establish whether the decrement per visit changes as sarn is depleted. The measured increase in local crossing interval was unresolved for 4 sarn and modest for 8 and 16; this experiment does not establish a quantitative relation between gauge loss and timing relaxation. Earlier work also found passage-associated losses at 4 and 8 sarn, but with sparse or differently configured measurements (G02-P09; G02-P10).

## Testable claims

1. With one forward kiv, a station-80 deposit, and 25 visits on the 200-station circuit, the control-adjusted mean gauge decline is about 0.036 sarn per visit for initial amounts 4, 8, and 16. A higher-repeat replication should test this dose invariance.
2. No-kiv controls show no comparable downward trend over the matched 4900-beat interval. Continued controls are needed to bound small time-dependent gauge drift.
3. The current records are compatible with a roughly linear mean decline over 25 visits but do not resolve curvature or the per-visit decrement. Fine gauges or substantially more repeats should compare linear and curved trajectory models.
4. The observed local gate-interval changes do not establish a dose-independent timing-relaxation law or its functional relation to sarn depletion.
