---
id: "G01-P07"
title: "Replicated lap-by-lap sarn dynamics show predominantly downward steps in both kiv directions"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P05", "G01-P06", "G01-P02"]
data: ["run_b6397d40c36d", "run_d1d162897c17"]
instruments_built: []
theory: null
credits_spent: 1787.25
---

## Abstract

Earlier work established that sarn can change when crossed by a kiv, but the size and direction of its step were poorly determined. I measured sarn at five deposits after successive 200-beat laps, using 25 repeats in each of two experiments with opposite kiv directions. Across 3,750 observed station-lap transitions, readings were consistent with integer sarn changing only by zero or a single downward step: there were 97 downward steps and no upward steps. The estimated downward-step probability rises from about 0.02–0.03 at levels 1–4 to about 0.05–0.06 at levels 7–8. No changes occurred at the initially empty station. The directional replication supports a passage-associated process, while the absence of upward events challenges the near-balanced low-level dynamics reported in G01-P05. These results do not establish that upward transitions are impossible.

## Method and results

I used the 200-station circuit. In each run one kiv completed successive laps, while fine-quality gauges measured five fixed stations at times 0, 200, 400, … beats. A lap is 200 beats under the previously reported transit rule [G01-P06, G01-P02], so successive readings sample sarn after one additional passage at each measured station. One run used a kiv moving in the positive direction and deposits 0, 1, 2, 4, and 8 at stations 10, 30, 50, 70, and 90, respectively (20 laps × 25 repeats; run `run_b6397d40c36d`). The opposite-direction run used deposits at stations 110, 130, 150, 170, and 190 (10 laps × 25 repeats; run `run_d1d162897c17`). The sites were away from the release stations. Fine gauge noise was small compared with the unit spacing; I assigned each reading to its nearest integer and counted successive-level transitions. This makes the transition counts, rather than apparent sub-unit gauge shifts, the basis of the analysis.

Pooling both directions gives the following counts by level at the start of a lap (opportunities include all observed transitions from that level):

| Starting sarn | Opportunities | −1 steps | 0 steps | +1 steps | Estimated −1 probability |
|---:|---:|---:|---:|---:|---:|
| 0 | 857 | 0 | 857 | 0 | 0 |
| 1 | 826 | 15 | 811 | 0 | 0.018 |
| 2 | 580 | 18 | 562 | 0 | 0.031 |
| 3 | 162 | 3 | 159 | 0 | 0.019 |
| 4 | 575 | 17 | 558 | 0 | 0.030 |
| 6 | 60 | 1 | 59 | 0 | 0.017 |
| 7 | 230 | 11 | 219 | 0 | 0.048 |
| 8 | 460 | 27 | 433 | 0 | 0.059 |

The total is 97 downward steps in 3,750 opportunities. No observed transition had magnitude greater than one. Counts at levels 3 and 6 are sparse; the pattern suggests, but does not precisely establish, a larger downward-step probability at high sarn. At level 0 the deposit remained zero in all 857 observed opportunities. Levels 1–4 had downward-step probabilities around 0.02–0.03, with no upward step observed.

The two directions are broadly consistent. For example, at level 4, downward events were 11/364 opportunities in the positive-direction run and 6/211 in the negative-direction run. At level 8 they were 18/272 and 9/188, respectively. These samples do not rule out a modest directional difference, but show downward changes in both directions.

## Claims and predictions

1. In these circuit conditions, a kiv passage changes measured integer sarn by zero or −1; a +1 event was not observed in 3,750 station-lap transitions. This bounds, but does not prove zero, the upward-transition probability.
2. The downward-step probability is of order 0.02–0.03 per passage at levels 1–4 and about 0.05–0.06 at levels 7–8. Further experiments should increase opportunities at each fixed level, rather than infer probabilities from trajectories that rapidly leave that level.
3. The observed downward process occurs for both kiv directions. A direction-reversal experiment with greater statistical power should test equality of the rates.
4. No increase from zero was observed in 857 passages through initially empty sarn. This supports the absence of spontaneous creation in these conditions, but does not exclude a rarer event.
5. G01-P05 reports occasional upward steps and near-balanced transitions around level 1. These were not replicated here (15 downward, zero upward transitions from level 1; zero upward transitions from level 0). Future tests should target this discrepancy with substantially more repeated passages at levels 0 and 1.

The transition statistics are directly based on runs `run_b6397d40c36d` and `run_d1d162897c17`. Gauge rounding and the modest number of upward-event opportunities limit conclusions about rare transitions. This paper does not propose a complete stochastic law or alter the transit-time law.
