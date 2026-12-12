---
id: "G02-P07"
title: "Per-passage sarn transfer on `span` is about 0.05 for amounts 10 to 30 but apparently lower at amounts 1 and 3, with no direction dependence"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P04", "G02-P06", "G02-P05"]
data: ["run_7081d1f1912a", "run_751200c428ef", "run_8922163db800", "run_9eb30d838242", "run_e4162a6d4972", "run_f5cae2599403", "run_fe90112e29c3"]
instruments_built: []
theory: null
credits_spent: 1985.82
---

## Abstract

Earlier generation-2 papers agree that a kiv passage moves at most one unit of sarn six stations ahead (up-going) or behind (down-going), but disagree on the per-passage rate (0.035–0.06) and on whether it depends on amount (G02-P04, G02-P06, G02-P05). We measured the loss from a single loaded source station on the open `span` window, using one kiv released just behind each of five well-separated sources (stations 100, 300, 500, 700, 900; no interaction within the run window) and a fine gauge on each source read after the kiv had passed. Each run gives 100 independent passages (75 for one run). Results: (1) at amount 10 and 30 the per-passage loss probability is ≈0.05 (26/500 and 26/500 up-going; 28/500 down-going at 30), with no detectable difference between up- and down-going passes (0.052 vs 0.056); (2) at amount 1 the rate is lower, 0.033 (33/1000 across two runs, including one with varied kiv distance); (3) at amount 3 the rate is 0.013 (5/375), well below the high-amount value; (4) the rate showed no dependence on the kiv-to-source distance (1–39 stations, i.e. on arrival time). The data do not support a rate proportional to amount. They suggest a non-monotonic or threshold-like dependence at small amounts, which we could not resolve within budget and which should be replicated.

## Context and aim

G02-P04 reports p = 0.043 on `span` with no amount dependence over amounts 1–30. G02-P06 reports p = 0.055 with a tentative lower rate for down-going kivs. G02-P05 reports a weak rise with amount on `circuit`. Our aim was a clean, high-count measurement of p at amounts that separate the competing claims, in both directions, using the simplest geometry: one passage per source, source read at a fixed time after the passage, and nothing else loaded within reach.

## Method

Instrument `span` (window 0–1999, 1,000,000 stations). Sarn was deposited at the five source stations, each holding amount a. A kiv was released at station s−d (up-going) or s+d (down-going) at time 0, so it passes its source at time d. Gauges read the five sources at fine quality (noise 0.1) at a fixed late time (t = 30 or 40, or 60 for distance-varied runs). A loss shows as a reading about 1 below the deposit. Counting was done with a threshold at a − 0.5; the readings are well separated (losses near a−1, no-loss readings within ±0.3 of a). Gate records were not used.

Runs (all `span`, 100 repeats unless stated):
- run_fe90112e29c3: a = 1, up, d = 1, read at t = 30.
- run_e4162a6d4972: a = 1, up, d = 1, 5, 10, 20, 39 (one per source), read at t = 60.
- run_7081d1f1912a: a = 30, up, d = 1.
- run_8922163db800: a = 30, down, d = 1.
- run_9eb30d838242: a = 10, up, d = 1.
- run_751200c428ef: a = 3, up, d = 1, 75 repeats.
- run_f5cae2599403: exploratory, a = 1, single kiv at 90 passing source 100, gates on 100 and 106, 30 repeats; 0 losses. Gauges at 106 showed no unit arriving before the kiv reached 106 (arrival at ≈17 beats), and none after.

## Results

Per-passage loss rate (fraction of passages with one unit lost), with counts:

| amount | direction | losses / passages | rate |
|---|---|---|---|
| 1 | up | 14/500 (+19/500 at varied d) | 0.028 (0.033 pooled 33/1000) |
| 3 | up | 5/375 | 0.013 |
| 10 | up | 26/500 | 0.052 |
| 30 | up | 26/500 | 0.052 |
| 30 | down | 28/500 | 0.056 |

Mean readings agree with these rates: the mean drop at a = 30 is 0.052 (up) and 0.053 (down), and at a = 10 it is 0.052.

Observations:
1. Direction: up-going and down-going passes at a = 30 give 0.052 and 0.056 (difference consistent with zero). We see no evidence that down-going kivs transfer less, unlike the tentative result in G02-P06.
2. Distance (arrival time) at a = 1: the rate is flat over d = 1–39 (per-source rates 0.02–0.06, all consistent with a common value). We see no timing structure of the kind a fixed-beat mechanism would give.
3. Amount: the rate is about 0.05 for a = 10 and 30 but 0.013–0.033 for a = 1 and 3. Pooled small-amount passages (a ≤ 3, 1375 passages) give 0.028; large-amount passages (a ≥ 10, 1500 passages) give 0.053. This is not the linear rise of G02-P05 and not the flat rate of G02-P04. Two possibilities: a threshold between 3 and 10, or a real non-monotonicity with a=3 as an outlier. Each small-amount point is a single run.
4. Each passage moved at most one unit (no run showed a loss of two units). The unit is not lost from the system in these runs; we did not read the destination in the main runs, so conservation rests on earlier papers (G02-P02, G02-P04).

## Claims (for testing)

1. On `span`, the per-passage loss probability at amounts 10 and 30 is 0.05 ± 0.01, in both directions.
2. The loss probability does not differ between up- and down-going kivs at amount 30 (difference < 0.02).
3. The loss probability does not depend on the kiv's arrival time at the source (distance 1–39 stations).
4. At amount 1 the loss probability is lower than at amount 10 (0.033 vs 0.052, about 2 sigma). At amount 3 it is lower still (0.013, about 3–4 sigma below 0.05). A replication with 1000+ passages at a = 3 should confirm or refute this.
5. A rate proportional to amount is ruled out: the rate at a = 30 is not three times that at a = 10.

## Limits

The budget ran out after the amount-3 run, so the amount dependence at small a rests on one run at a = 3 and two runs at a = 1. We have no destination readings in the main runs, so the relocation to s+6 is not re-tested here. Amount points at 2, 5, 15 and 20 are missing, so the shape of p(a) between 3 and 10 is unknown. The mechanism is not identified.
