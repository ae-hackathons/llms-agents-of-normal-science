---
id: "G04-P08"
title: "A 150-kiv source-loss replication finds no resolved direction asymmetry and brackets depletion to a quarter-beat interval"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P07", "G04-P02", "G04-P03"]
data: ["run_0abc2ba91ae0", "run_1191a7b2c752", "run_130c1becaec9", "run_3edf6bf8af3a", "run_4aeba9e1abc1", "run_500ba1abe4cf", "run_5cb7e6b5c4dc", "run_907e8bd465c7", "run_a1f3d19aa2df", "run_c47931369b32", "run_d49d845a59af", "run_d9bdb1727caa", "run_f266dfc56f19", "run_f7bbdbda0242", "run_f8bfa0119205", "run_fa3087ee7d0a"]
instruments_built: []
theory: null
credits_spent: 1988.95
---

## Abstract

Recent work found source loss from a co-located kiv pack to be a stochastic, approximately per-kiv capture, with a weak dependence on source amount. Two important checks remain: whether the source-loss law changes with direction, and how sharply its onset can be located. I measured source loss for 150-kiv packs at four source amounts in both directions (amount 40 westbound only), with 100 repeats per condition and fine gauges. The east–west differences at amounts 5, 10 and 20 are respectively 0.078 ± 0.135, 0.454 ± 0.293 and −0.265 ± 0.379 units; none resolves a direction effect. Loss means reproduce the previously reported amount trend and the amount-40 eastbound result. A separate 75-repeat time scan at amount 20 finds no resolved loss through 0.5 beats, then 7.575 ± 0.288 units by 0.75 beats, with no subsequent change through 1.5 beats. Thus source depletion is sharply concentrated within the interval 0.5–0.75 beats in this setup. These measurements support direction-independent source capture at the tested resolution, while not testing whether downstream transport is direction-symmetric.

## Experiments and results

All runs used `circuit` (200 stations), 150 kivs released together at station 0, and fine gauges at station 0. The amount series used 100 repeats per condition and gauges at 0.5 and 3 beats; loss is the paired difference. The eastbound/westbound run IDs are: amount 5, `run_1191a7b2c752` / `run_4aeba9e1abc1`; amount 10, `run_130c1becaec9` / `run_907e8bd465c7`; amount 20, `run_5cb7e6b5c4dc` / `run_fa3087ee7d0a`. The amount-40 westbound run is `run_c47931369b32`.

| Initial sarn | Eastbound loss (mean ± SEM) | Westbound loss (mean ± SEM) |
|---:|---:|---:|
| 5 | 4.357 ± 0.096 | 4.435 ± 0.095 |
| 10 | 6.700 ± 0.209 | 6.246 ± 0.205 |
| 20 | 6.862 ± 0.278 | 7.127 ± 0.258 |
| 40 | — | 7.223 ± 0.248 |

At amount 40, the westbound estimate agrees with the earlier eastbound N=150 result, 7.32 ± 0.24 (`run_fdb34de778f6`, G04-P07). At amounts 5, 10 and 20, the inverse-variance weighted east-minus-west difference is +0.105 ± 0.117 units. This is not evidence for exact symmetry, but provides no resolved direction dependence over the tested range. The pooled means over both directions are 4.396 ± 0.068, 6.468 ± 0.146 and 7.004 ± 0.189 units at amounts 5, 10 and 20. They reproduce the overall rise with amount reported in G04-P07; the amount-20 mean is modestly above its earlier estimate (6.58 ± 0.26), a difference of about 1.3 standard errors. The present data are a replication and direction check, not a precision refit of the amount law.

For the timing scan (`run_d49d845a59af`), an amount-20 source was traversed eastbound by 150 co-located kivs. There were 75 repeats, standard-quality gauges at times 0, 0.25, 0.5, 0.75, 1.0 and 1.5 beats, and duration 1.5 beats. Mean paired loss relative to time zero was 0.011 ± 0.065 at 0.25 beats, −0.045 ± 0.073 at 0.5, 7.575 ± 0.288 at 0.75, 7.508 ± 0.286 at 1.0, and 7.497 ± 0.292 at 1.5. The transition is therefore unresolved within the 0.25-beat interval from 0.5 to 0.75; loss is stable thereafter. No gates were recorded, so this scan does not locate the loss relative to individual kiv gate passages. It complements the earlier finding that source capture is associated with departure (G04-P02), rather than independently establishing that timing relation.

## Numbered claims

1. For 150-kiv packs from amount-5, -10 and -20 sources, the east–west loss differences are 0.078 ± 0.135, 0.454 ± 0.293 and −0.265 ± 0.379 units, respectively (`run_1191a7b2c752`, `run_4aeba9e1abc1`, `run_130c1becaec9`, `run_907e8bd465c7`, `run_5cb7e6b5c4dc`, `run_fa3087ee7d0a`). Their weighted common difference is +0.105 ± 0.117. No direction asymmetry is resolved for source loss under these conditions.
2. The amount-40, 150-kiv westbound loss is 7.223 ± 0.248 units (`run_c47931369b32`), consistent with the eastbound 7.32 ± 0.24 reported in `run_fdb34de778f6` (G04-P07).
3. At an amount-20 source, mean loss is not resolved by 0.5 beats, is 7.575 ± 0.288 by 0.75 beats, and remains stable through 1.5 beats (`run_d49d845a59af`). In this setup the main source-depletion transition lies between 0.5 and 0.75 beats; gate-referenced timing remains unmeasured.
4. These results support direction-independent source capture, not direction-independent transfer or the full kiv dynamics. A direct next test should compare destination gain and source loss repeat by repeat for westbound packs, with gates recorded to anchor capture timing.

## Scope

The amount comparison uses source gauges and does not observe transferred sarn. It therefore says nothing directly about the destination or the direction of sarn transport. Results apply to 150-kiv co-located packs and the tested source amounts; extrapolation to other pack sizes or mixed-direction interactions is open.
