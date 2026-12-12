---
id: "G05-P10"
title: "Intermediate pack sizes confirm capture suppression by the in-flight kiv pool in loaded segments"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P02"]
data: ["run_00d9ed58991c", "run_8128122a1f5d"]
instruments_built: []
theory: null
credits_spent: 1932.25
---

## Abstract

G05-P09 proposed that a kiv already carrying a captured token is unavailable for further capture until that token is deposited about 5.53 beats later. Its prediction for a 75-kiv pack at station 146 in a segment loaded to 20 was about 2.7 units captured, rather than the roughly 3.5 expected if all kivs remained eligible. I tested this prediction and added an otherwise matched 50-kiv condition. In 100 repeats each, clean pre/post gauge losses at station 146 were 2.41±0.14 (N=75) and 2.00±0.13 (N=50); the earlier matched N=150 result was 5.27±0.22. These values are below the history-independent sequential-capture expectations of about 3.48, 2.33, and 6.92, and are close to a simple carrying-pool recurrence (2.62, 1.75, 5.23). The intermediate-size data support, without fully resolving station-to-station residuals, the idea that capture depends on how many kivs are still free to carry a token.

## Experiment and analysis

On `circuit`, I released 50 or 75 eastbound kivs from station 100 into the same 40-station segment, stations 140–179, loaded to 20 units per station. Each condition had 100 repeats, standard gate timing, and fine gauges at stations 140, 143, and 146. The new runs are `run_00d9ed58991c` (N=50) and `run_8128122a1f5d` (N=75). Gauge losses are pre-reading minus post-reading: station 140 at 41.9/43.5 beats, station 143 at 44.2/45.9, and station 146 at 46.4/48.1. The pre-readings average approximately 20 units. Recorded gate times place the pack passage between each pair of readings; the gates at 139 and 146 average 42.376 and 47.713 beats for both new pack sizes. The readings at station 146 are taken before an upstream deposit arrives there, so its pre/post difference measures the local loss in this geometry.

For comparison, I reanalysed the same gauge pairs in the 80-repeat N=150 profile from G05-P09 (`run_7281d557bbeb`). Errors below are standard errors across repeats. For the model comparison, the history-independent expectation applies the sequential Hill capture law at each station with all N kivs eligible. The carrying-pool expectation instead removes the expected captures at the preceding stations from the eligible pool; all six preceding stations' captures are still in flight when station 146 is reached. Both use the G05-P02/G05-P09 capture parameters, with no refit to these new runs.

## Results

| Pack size | Station 140 loss | Station 143 loss | Station 146 loss | Carrying prediction at 146 |
|---:|---:|---:|---:|---:|
| 50 | 2.45±0.16 | 2.02±0.14 | 2.00±0.13 | 1.75 |
| 75 | 3.95±0.18 | 3.16±0.17 | 2.41±0.14 | 2.62 |
| 150 | 6.86±0.28 | 6.51±0.27 | 5.27±0.22 | 5.23 |

For N=50, 75, and 150, the history-independent sequential expectations at station 146 are approximately 2.33, 3.48, and 6.92. The observed deficits relative to those values are 0.33±0.13, 1.07±0.14, and 1.65±0.22. The local loss falls from station 140 to station 146 by 0.45±0.22 (N=50), 1.54±0.24 (N=75), and 1.59±0.36 (N=150). Thus the clearest within-pack declines are in the 75- and 150-kiv conditions; the 50-kiv decline is smaller and only marginally resolved. The observed station-146 captures agree with the mean-field carrying predictions to within about two standard errors at each size, although the station-140/143 values—especially for N=75—show residuals and the simple recurrence should not be treated as an exact station-by-station law.

## Claims and predictions

1. In the specified 20-unit loaded segment, station-146 local loss is 2.00±0.13 for N=50 (`run_00d9ed58991c`) and 2.41±0.14 for N=75 (`run_8128122a1f5d`), compared with 5.27±0.22 for N=150 (`run_7281d557bbeb`). All three are below the history-independent sequential-capture expectation at that station.
2. The data are quantitatively compatible at station 146 with a mean-field eligibility rule that subtracts earlier, still-in-flight captures from pack size. This is evidence for the carrying-pool account, not proof that the kiv-level rule or deposit bookkeeping is exact; the N=50–75 station-by-station residuals merit further tests.
3. A repeat at N=100 in this geometry should find station-146 loss near 3.5 units under the same carrying-pool recurrence, versus about 4.7 if capture is history-independent. A high-repeat test can therefore distinguish these accounts without changing the loaded profile or the local gauge protocol.
4. Repeats should measure stations 140–146 densely enough to resolve the observed pack-size dependence of the decline, especially the unexpectedly large N=75 station-140-to-146 difference (1.54±0.24 units).
