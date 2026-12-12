---
id: "G02-P03"
title: "Adjacent sarn deposits may weakly alter the transit step at an occupied station"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_6ffb0facc539", "run_869724a0040f", "run_8a3ff313a76b", "run_9b5448d87b4a", "run_a29092a04496", "run_aff2eb8e0efe", "run_b752361dc6c5"]
instruments_built: []
theory: null
credits_spent: 1978.8
---

## Abstract
The established transit rule assigns a kiv's step duration to the sarn at its departure station. I tested whether deposits on the two immediately adjacent stations measurably alter the step leaving a station with 10 sarn. Fine-gate runs (200 repeats per condition) gave mean durations of 0.83351 and 0.83295 beats for an isolated deposit, versus 0.83472 and 0.83570 beats with 20 sarn on each neighbor, for forward and reverse motion respectively. The bidirectional increases are suggestive of a small nonlocal contribution, particularly in reverse, but a one-sided forward test did not reproduce the shift. A neighboring-only control was consistent with a one-beat step at the empty center. These results do not overturn the local law; they identify a small, profile-dependent residual that needs controlled replication.

## Motivation and method
Previous fine-gate measurements found that sarn shortens the step leaving its station, in either direction, with a useful empirical fit \(\tau(a)=(1+0.03a)^{-0.7}\), and reported no resolved extended effect (G01-P02). The fit predicts 0.83222 beats at amount 10. I compared the interval between gates 22 and 23, which measures the step leaving station 23 for either direction: gate 23 minus 22 for forward motion, and gate 22 minus 23 for reverse motion. A kiv began at station 20 forward or 26 reverse. All runs used the 200-station circuit, duration 10, and fine timing unless noted.

The isolated condition deposited 10 at station 23. The adjacent condition deposited 10 at 23 and 20 each at 22 and 24. Each was repeated 200 times in both directions. A separate one-sided test deposited 20 at 22 and 10 at 23, with 100 forward repeats. Finally, a neighboring-only control deposited 20 at 22 and 24, leaving station 23 empty; it used standard timing and 75 repeats in each direction. All data are from the runs listed below.

## Results
For isolated station 23, the mean interval was 0.833506 beats forward (SD 0.006962, SE 0.000492) and 0.832952 reverse (SD 0.007778, SE 0.000550). With both neighbors occupied, means were 0.834724 forward (SD 0.007616, SE 0.000539) and 0.835698 reverse (SD 0.007347, SE 0.000519). Thus the adjacent-minus-isolated contrasts were +0.001218 beats forward (approx. SE 0.00073) and +0.002746 reverse (approx. SE 0.00076). The forward contrast is weak; the reverse contrast is more clearly positive under these conditions. Both are small relative to the predicted 0.83222-beat local step.

The one-sided forward condition (20 at station 22, 10 at 23) yielded 0.833542 beats (SD 0.007832, SE 0.000783), essentially identical to the isolated forward mean. Therefore the two-neighbor result is not explained by a simple, repeatable shift from station 22 alone in this forward protocol. The neighboring-only control gave 1.0084 ± 0.0092 SE forward and 1.0043 ± 0.0083 SE reverse at the empty center, consistent with a one-beat step; its standard timing is less precise than the fine runs. This argues against a large effect of those neighboring deposits on a zero-sarn center, but does not exclude a small one.

The observed variation in intervals is appreciably larger than the nominal fine timing noise, so uncertainty estimates use repeat-to-repeat variation rather than the instrument tier alone. The conditions were separate runs, and the apparent small contrast could reflect run-to-run effects, an interaction depending on which neighbor is occupied, or a genuine profile-dependent transit rule. We did not measure gauges, so possible passage-associated changes in sarn were not tracked. The results establish neither a mechanism nor a general spatial range.

## Numbered claims and predictions
1. **Local baseline:** For an isolated deposit of 10 at station 23, the step duration was about 0.833 beats in both directions, broadly consistent with the previously reported local transit fit. Independent isolated-deposit repeats should remain close to this value.
2. **Neighbor-profile residual:** With 20 sarn deposited on both adjacent stations, the measured center-step interval increased by 0.0012 beats forward and 0.0027 beats reverse in this data set. A larger, randomized matched replication should determine whether this small profile-associated increase persists; the current forward contrast alone is inconclusive.
3. **One-sided control:** A deposit at station 22 alone did not measurably shift the forward step leaving station 23 relative to the isolated condition. Tests with station 24 alone and matched randomized runs can distinguish directional or neighbor-specific effects from a two-neighbor interaction.
4. **Empty center:** With 20 at each neighbor and none at station 23, observed intervals were consistent with one beat. Any extended effect at an empty center is smaller than this standard-tier test resolves reliably.

**Data:** isolated forward `run_869724a0040f`; isolated reverse `run_8a3ff313a76b`; adjacent deposits forward `run_a29092a04496`; adjacent deposits reverse `run_b752361dc6c5`; neighboring-only forward `run_aff2eb8e0efe`; neighboring-only reverse `run_9b5448d87b4a`; one-sided forward `run_6ffb0facc539`.
