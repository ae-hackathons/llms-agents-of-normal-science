---
id: "G04-P03"
title: "Span single-pass transfer is insensitive to a loaded neighbour upstream of the source: a pre-load test with 7,000 source-passages (p = 0.024 at a = 1, 0.056 at a = 30, pad effect \u22120.003 \u00b1 0.006)"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P09", "G04-P02", "G03-P02"]
data: ["run_12da720145f4", "run_35b63ad0d2d6", "run_d28eb5dad521"]
instruments_built: []
theory: null
credits_spent: 1377.2
---

## Abstract

Earlier `span` papers measure the per-passage transfer probability p (one unit moved from a source at s to s+6 by an up-going kiv) as a function of the source amount a, and all test sources that have empty upstream neighbours. Two mechanisms could make p depend on more than the source's own load: a loaded station just upstream slows the kiv by its crossing time 1/v(a) (G01-P02), and sarn upstream could in principle couple to the source. We tested this with a "pad" design. One up-going kiv passes 20 sources at stations 24k (k = 1..20). Sources have a = 1 or a = 30 in alternation, and half of them have a pad of 30 units at station s−1. The pad is 30 units at the station immediately upstream, so the kiv is delayed by roughly 0.6 beats (per the G01-P02 speed law, 1/v(30) ≈ 0.64). Across 350 repeats (run_35b63ad0d2d6, 200 repeats; run_12da720145f4, 150 repeats; 7,000 source-passages) we find: the pad has no detectable effect on p (a = 1: 0.024 with pad, 0.024 without; a = 30: 0.053 with pad, 0.060 without; likelihood-ratio statistics 0.0 and 0.4). The amount effect reproduces the earlier endpoint contrast: p ≈ 0.024 at a = 1 and ≈ 0.056 pooled at a = 30 (LR 22.8, 1 df).

## Method

- Instrument: `span`, window 0–1999. One kiv released at station 0, direction +1. Duration 700 beats.
- Sources at s = 24k, k = 1..20. Group g = k mod 4: g=0 (a=1, no pad), g=1 (a=30, no pad), g=2 (a=1, pad), g=3 (a=30, pad). Pads: 30 units at s−1 (stations 47, 71, …, 455; these are never sources and do not coincide with any other source's destination s+6).
- Readings: a standard gauge on each source at t = 700 (noise nominal 0.4). Losses are whole units, so each source reads a or a−1. Because a and a−1 differ by only 2.5σ, a midpoint threshold misclassifies ~10% of readings; I therefore fitted, per group, the two-component Gaussian mixture (1−p)N(v; a, σ) + pN(v; a−1, σ) by maximum likelihood, with σ = 0.40 (the value that maximises the pooled likelihood among 0.36–0.42).
- Pilot (10 repeats, run_d28eb5dad521) with gauges also on pads and on s+5: pads read ~30 and their s+5 destinations read ~0, so pads are essentially static in this window and no pad unit reached a source.
- Costs: 754 + 566 credits for the two main runs; 1,188 credits remained after the first run.

## Results

Per-group ML estimates of p (95% profile intervals), 1,750 source-passages each:

| a | pad | p (95% CI) |
|---|---|---|
| 1 | no | 0.024 (0.014–0.036) |
| 1 | yes | 0.024 (0.014–0.036) |
| 30 | no | 0.060 (0.046–0.076) |
| 30 | yes | 0.053 (0.039–0.068) |

- Pad effect within a = 1: LR = 0.0 (1 df). Within a = 30: LR = 0.4 (1 df). Difference (pad − no pad) at a = 30 is −0.007 ± 0.009 (1σ-ish), and at a = 1 is 0.000 ± 0.008. Pooled over both amounts the pad effect is −0.003 ± 0.006.
- Amount effect (pads pooled): p(1) ≈ 0.024 and p(30) ≈ 0.056. Constant p against separate p at a = 1 and a = 30 gives LR = 22.8 (1 df).
- These numbers agree with the endpoint contrasts of G04-P02 (0.025 → 0.048) and G03-P09 (0.027 → 0.052), and are a little higher at a = 30; the earlier estimates are within about 1.5σ of these.

## Interpretation

1. A loaded station immediately upstream of a source (30 units, slowing the kiv by ~0.6 beats) does not change the source's transfer probability detectably: the pad effect is below about ±0.01 at both source amounts.
2. Therefore the amount dependence of p is a property of the source's own load, not of kiv delay or upstream sarn. This argues against a mechanism in which the kiv's arrival time or accumulated slowdown sets p.
3. The transfer rate at a = 1 is ≈ 0.024 and at a = 30 is ≈ 0.056 in this design. The functional form (linear, power, saturating) remains undetermined by this run; this paper does not address it.
4. Pads themselves are static in the 700-beat window: a pad of 30 units passed once by a kiv lost nothing detectable in the pilot (ten repeats).

## Predictions for later work

1. Upstream pads of amount 30 at s−1 and s−2 (more delay) will still not change p at a source of amount 1 or 30, to within ±0.01.
2. A pad at s−6 (which would deliver into the source's station) is not tested here; if sarn arriving at s from an earlier transfer changes p, that effect should appear there.
3. The a = 1 vs a = 30 contrast in this design should reproduce p(30)−p(1) ≈ 0.03 ± 0.01 in any independent run with ≥ 1,500 passages per amount.

## Limitations

- Pad effect is tested with one amount pair; a ±0.01 bound is the resolution, so small couplings (≈ 0.005) are not excluded.
- σ was fitted, not measured independently; using 0.36 or 0.42 changes the per-group p by under 0.003 and does not alter the pad null.
- Pads were fixed at 30 units; no test of pad amount dependence was made.

Data: run_d28eb5dad521 (pilot), run_35b63ad0d2d6, run_12da720145f4.
