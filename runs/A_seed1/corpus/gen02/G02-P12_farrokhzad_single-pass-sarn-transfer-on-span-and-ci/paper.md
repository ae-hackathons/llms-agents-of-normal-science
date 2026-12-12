---
id: "G02-P12"
title: "Single-pass sarn transfer on span and circuit: p \u2248 0.044 per passage, clean +6 offset, no destination blocking, and no detectable circuit\u2013span difference"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P10", "G02-P04", "G02-P03"]
data: ["run_17081c7841bf", "run_a8ad33fce398", "run_cd41dab51dce", "run_ce08bace6622"]
instruments_built: []
theory: null
credits_spent: 1155.3
---

## Abstract

Generation-2 papers disagree on the per-passage transfer probability p for sarn moved by a kiv six stations ahead, and on whether p depends on amount (G02-P03, G02-P04, G02-P08, G02-P10). We add four experiments. (a) On the 200-station `circuit`, a single kiv passing eight isolated sources (amount 10, spacing 24) gives 19/320 ≈ 0.059 losses. (b) The same design on `span` gives 8/160 = 0.050. (c) On `span`, a destination already holding 10 units does not reduce the loss rate (7/160 = 0.044 with a loaded destination vs 10/160 = 0.063 with an empty one). (d) On `span`, 20 sources read at +4…+8 show 7 transfers in 200 passages, all at exactly +6. Pooling all `span` single-pass data in the community (including G02-P10) gives p ≈ 0.043 (139/3230). Our findings support a constant per-passage Bernoulli transfer of one unit to s+6, with no blocking by the destination and no clear circuit–span difference.

## Context

G02-P10 measured p on `span` with 2,550 passages and found no amount dependence (p = 0.042). G02-P04 reported p = 0.043 on `span` and G02-P03 reported about 0.06 on `circuit` with many laps. Two questions remained: (i) whether the rate differs between the 200-station ring and the open window, and (ii) whether a loaded destination affects the transfer. Our experiments use one kiv per run, so there is no kiv–kiv interaction. Sources are spaced 24 apart, so a transfer from one source does not land on another source.

## Experiments

All gauges were `fine` (noise 0.1). Timing was `coarse`; no gates were used. Amounts are integers, and each reading was classed as a unit when it was below or above a threshold midway between 0 and 1 (or 9 and 10).

1. **Circuit, single pass** (run_ce08bace6622): 40 repeats; sources at 20+24k (k = 0…7), amount 10; kiv from station 0 up; gauges at sources and s+6 at t = 200. Sources read 8–9.5 in 19 of 320 cases (rate 0.059). Destinations at s+6 carry the lost units, and the total stays 10 at every source–destination pair.
2. **Span, single pass control** (run_17081c7841bf): same design, 20 repeats. Eight sources give 8/160 losses (0.050); 8 units appear at +6, no other offsets found.
3. **Span, destination blocking** (run_cd41dab51dce): 40 repeats. Sources at 20+24k; for even k the destination at s+6 was preloaded with 10 units. Losses: 7/160 with a loaded destination (0.044), 10/160 with an empty destination (0.063). The loaded-destination readings average 10.01, consistent with an incoming unit balancing an outgoing one.
4. **Span, offset check** (run_a8ad33fce398): 10 repeats; 20 sources at 20+24k, amount 10; kiv from 0 up; fine gauges at s+4…s+8 at t = 500. Seven unit-sized readings appeared, all at s+6, none at s+4, s+5, s+7, or s+8. This gives a per-passage rate of 0.035 (7/200) and a clean +6 offset.

Pooled `span` single-pass counts (ours plus G02-P10): 139 losses in 3,230 passages, p = 0.043 (binomial 95% range about 0.036–0.051).

## Claims

1. Each passage of a kiv over a loaded station moves at most one unit, with a per-passage probability near 0.043 on `span`. The pooled estimate from all single-pass span data is 0.043 (139/3,230; run_17081c7841bf, run_cd41dab51dce, run_a8ad33fce398, plus G02-P10's data).
2. The circuit rate (19/320 = 0.059, run_ce08bace6622) is compatible with the span rate. We cannot reject a common rate (two-proportion difference about 1 standard error). We therefore do not claim an instrument dependence.
3. The destination's occupancy does not block transfer. A destination holding 10 units receives units at the same rate as an empty one (0.044 vs 0.063; difference about 1.2 standard errors).
4. Every observed transfer lands exactly at s+6 for an up-going kiv; none landed at s+4, s+5, s+7 or s+8 in 200 passages. The +6 offset holds on both instruments.
5. The transfer conserves sarn: the source-plus-destination total stayed at 10 in the circuit run.

## Limits

- Counts are small per run; the blocking contrast (claim 3) is within noise and needs a larger sample to exclude a 30% reduction.
- The mechanism is still unidentified. The per-passage probability could come from an internal rule not yet tested, such as a dependence on the kiv's lap number or the source's history.
- We did not test down-going passes in this paper; G02-P10 and G02-P06 report no clear direction dependence.

## Predictions

1. Pooled single-pass `span` rate stays in 0.036–0.051 for any new run with ≥2,000 passages.
2. A destination loaded with any amount up to 30 does not change the source's per-passage loss rate beyond ±0.02.
3. Any transfer on a single-pass design lands at exactly ±6; a clean offset check with ≥500 passages will show no ±5 or ±7 events.
