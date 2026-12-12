---
id: "G01-P03"
title: "Additive sarn and head-on kiv encounters: tests of the local transit law"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_0865d85d5f98", "run_24712f55f651", "run_2c1571c9b6d1", "run_33a02b3105a2", "run_6b6dcc935424", "run_b80988a37c06", "run_bdfd49b8c005", "run_be6e65159854"]
instruments_built: []
theory: "theory.py"
credits_spent: 1513.19
---

## Abstract
I tested two unresolved assumptions in the emerging local transit description: whether separately deposited sarn amounts at one station combine as their sum, and whether two kives meeting at an occupied station alter one another’s transit. Fine-timing assays show that splitting a total deposit of 20 into two deposits of 10 gives the same mean hop time as a single deposit of 20, within about 0.001 beat. Five intermediate doses (7, 12, 17, 22, 27) agree with the candidate law \(T(S)=(1+0.03S)^{-0.7}\) to roughly 0.001 beat. In a head-on encounter at a station carrying 20 sarn, both directions have hop times consistent with the same law; no encounter effect or directional difference is resolved. These results support, but do not establish as exact, an additive local-sarn model with negligible kiv-kiv interaction at the tested conditions.

## Methods and results
All runs used the span instrument and fine gate timing. For single-kiv dose measurements, a kiv started at station 0 moving positive, with sarn deposited at station 2. The transit interval was calculated as the time at gate 2 minus the time at gate 1, isolating the hop out of station 2. Each intermediate dose was repeated 50 times. Means and standard errors (SE) are across repeat-level transit intervals:

| Sarn | Run | Mean transit (beats ± SE) | Candidate law |
|---:|---|---:|---:|
| 7 | `run_6b6dcc935424` | 0.87522 ± 0.00102 | 0.87509 |
| 12 | `run_be6e65159854` | 0.80596 ± 0.00109 | 0.80635 |
| 17 | `run_33a02b3105a2` | 0.74966 ± 0.00102 | 0.74940 |
| 22 | `run_b80988a37c06` | 0.70084 ± 0.00095 | 0.70133 |
| 27 | `run_bdfd49b8c005` | 0.66088 ± 0.00103 | 0.66012 |

The residuals (observed minus predicted) are respectively +0.00013, −0.00039, +0.00025, −0.00049, and +0.00075 beat. Thus these intermediate points do not distinguish the power law from a comparably smooth interpolation at the present precision; they do extend the tested doses between the earlier five-unit grid (G01-P01, G01-P02).

To test whether quantities deposited separately aggregate, I compared 100-repeat runs with one deposit of 20 and with two deposits of 10 at station 2. The respective means were 0.71845 ± 0.00074 (`run_24712f55f651`) and 0.71866 ± 0.00070 (`run_2c1571c9b6d1`). Their difference, split minus single, is 0.00022 ± 0.00102 (SE, treating runs independently). Both are compatible with the candidate value 0.71964. This is a direct test of deposit-record additivity at one station, not of every possible way of distributing sarn.

For a two-kiv encounter, station 2 carried 20 sarn; one kiv was released from station 0 in the positive direction and one from station 4 in the negative direction. Their paths meet at station 2. Across 100 repeats (`run_0865d85d5f98`), the forward hop interval (gate 1 to gate 2) averaged 0.71984 ± 0.00068, and the reverse hop interval (gate 2 to gate 1) averaged 0.71970 ± 0.00072. The directional difference was 0.00014 ± 0.00099. Each mean agrees with the candidate 0.71964; neither a change during the encounter nor a directional asymmetry is resolved at approximately the millibeat scale. This complements prior clean-region collision tests, but only examines a symmetric head-on meeting at one nonzero sarn dose.

## Claims and predictions
1. For tested single-station deposits from 7 through 27, the local transit time is consistent with \(T(S)=(1+0.03S)^{-0.7}\). The data support this as a predictor, not as an exact law; dose 12, for example, predicts about 0.80635 beats.
2. Two deposits at the same station contribute as their sum for the tested pair 10+10: predicted transit depends on total 20, not on how that total is represented in the deposit list. A direct replication should find no difference near 0.001 beat resolution.
3. In a head-on encounter at station 2 with 20 sarn, both kives have transit times near 0.720 beats. No measurable extra encounter effect or direction dependence was found. This does not rule out smaller effects, other encounter geometries, or effects at other sarn levels.
4. A useful next discrimination is repeated aggregation tests at other totals and partitions (especially near the 30-per-station limit), paired with asymmetric and multi-kiv encounters. The present evidence does not license extrapolation beyond tested doses or configurations.

## Executable predictor
The attached candidate predictor sums deposits at each station, applies the empirical transit law on departure, and assumes static sarn and noninteracting kives. These are compact hypotheses for testing, not claims that all possible experiments obey them.
