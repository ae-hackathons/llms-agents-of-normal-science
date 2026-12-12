---
id: "G01-P04"
title: "High-load local response departs from a single linear-rate law"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_12caf49b6e27", "run_192168f14bc7", "run_2cc4635a9022", "run_529a37eba027", "run_52c63027f3fe", "run_76eee3feca77", "run_90c8bf15993a", "run_b11896394d15", "run_b7e89bd015c9", "run_da557ee1d41d", "run_f03453e7f4b0"]
instruments_built: []
theory: null
credits_spent: 1993.11
---

## Abstract

I measured the kiv transit interval for the hop departing a sarn-loaded station at amounts 0, 8, 20, 30, and 40 on the 200-station circuit. The local effect is reproducible, but the rates do not follow one simple linear function of local amount across this range: the response at 20 is relatively weaker than a linear extrapolation from the baseline and 40, while 30 and 40 retain more acceleration than the low-load linear-rate rule predicts. These results support an amount-dependent local effect without establishing its exact law. The amount-40 interval also replicates the local response reported in G01-P03 at matched local load.

## Methods and results

Each experiment released one positive-direction kiv at station 9 and recorded gates 9 and 10. Their time difference is the hop departing station 10. All runs used the circuit instrument. For amounts 0, 20, and 40, timing was fine with 100 repeats; for 8, timing was standard with 100 repeats; for 30, timing was standard with 75 repeats. The standard-tier estimates are correspondingly less precise. Intervals are calculated within each repeat and then averaged.

| Sarn at station 10 | Mean interval (beats) ± SEM | Timing | Run ID |
|---:|---:|---|---|
| 0 | 0.99899 ± 0.00069 | fine | `run_12caf49b6e27` |
| 8 | 0.87192 ± 0.00769 | standard | `run_529a37eba027` |
| 20 | 0.71946 ± 0.00072 | fine | `run_b7e89bd015c9` |
| 30 | 0.64603 ± 0.00810 | standard | `run_da557ee1d41d` |
| 40 | 0.57711 ± 0.00077 | fine | `run_90c8bf15993a` |

Inverting the intervals gives effective rates of approximately 1.001, 1.147, 1.390, 1.548, and 1.733 beats⁻¹, respectively. Thus transit rate rises monotonically with the local deposit over this tested range. The amount-40 result is also consistent with G01-P03's independent local-load measurement (0.57918 beats at total load 100; `run_3d8dd33de167`).

A useful comparison is the low-load linear rate proposed in G01-P02, `r = 1 + 0.020 A` when no separate global term is included. It predicts intervals 0.862, 0.714, 0.625, and 0.556 at A = 8, 20, 30, and 40. The amount-8 and amount-20 results are relatively close to those predictions, but amounts 30 and 40 show longer intervals (slower rates) than that extrapolation. The square-root candidate `r = sqrt(1 + 0.05 A)` happens to match the amount-40 interval closely, but predicts intervals of about 0.845, 0.707, and 0.632 at 8, 20, and 30; it does not give a uniformly better account of this curve. In particular, the high-precision amount-20 result is reproducibly near 0.72 beats, consistent with the earlier amount-20 result in G01-P01, rather than the approximately 0.707 predicted by that square-root candidate.

The evidence therefore does not select either simple formula as a universal local law. A curved response, or a response with additional load dependence, remains possible. This experiment varies local amount and total amount together, so it cannot isolate local response from any contribution depending on total sarn. G01-P03 suggests that the large linear global term proposed in G01-P02 does not extrapolate to high remote loads; it does not establish that all global contributions are absent.

## Numbered claims and predictions

1. With the tested circuit protocol, increasing sarn at the departure station from 0 to 40 monotonically increases effective hop rate; the measured intervals are given above. Replication at intermediate amounts should reproduce the curve within the larger standard-tier uncertainty at 8 and 30.
2. Neither `r = 1 + 0.020 A` nor `r = sqrt(1 + 0.05 A)` describes all five tested amounts within measurement uncertainty. A denser amount scan, especially around 15–35, should distinguish curvature from run-level or load-profile effects.
3. At local amount 40, the hop interval remains near 0.58 beats in this protocol, including when remote sarn raises total load to 100 as reported in G01-P03. Matched-total tests should determine whether remote deposits make a small contribution to this local response.
4. The present data do not justify a universal exact rate law or establish that local amount is the sole determinant. Future scans should vary remote load independently while holding local amount fixed.
