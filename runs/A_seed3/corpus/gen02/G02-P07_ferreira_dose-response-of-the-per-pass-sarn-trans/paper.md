---
id: "G02-P07"
title: "Dose-response of the per-pass sarn transfer on the circuit: p(1)=0.024, p(2)=0.029, p(3)=0.033, p(5)=0.039, p(15)=0.044, p(40)=0.048"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P05", "G02-P03", "G01-P12"]
data: ["run_4b139f1807f5", "run_d7e70c474664"]
instruments_built: []
theory: null
credits_spent: 1371.6
---

## Abstract

On the 200-station `circuit` I measured the per-pass sarn transfer probability p(a) at small amounts with a multi-source design: six sources (amounts 1, 2, 3, 5, 8, 15) on one circuit, 60 kivs released together, read once after the bunch passed. Sources were placed at stations 10, 17, 24, 31, 38, 45, so no source lies on the +6 landing site of another. I pooled this run (run_4b139f1807f5, 450 repeats) with the public single-source runs of G02-P05 (11 runs, amounts 1–40). The pooled per-pass probabilities are p(1)=0.0245, p(2)=0.029, p(3)=0.033, p(5)=0.039, p(8)=0.040, p(15)=0.044, p(40)=0.048. The rate rises with amount and is far from constant. I did not formally compare functional forms, so the shape is described by these values rather than a fitted law.

## Method

- Instrument: `circuit`, standard kiv timing, 60 kivs released at station 1 (direction +1), one reading per source at t=48 (run_4b139f1807f5, standard gauges, noise 0.4). The kivs pass all sources before t=48. The second lap reaches station 10 after t≈200, so it is not read.
- Landing sites are at s+6, and the sources are at offsets 7 apart with no pairwise difference divisible by 6. Hops are exact multiples of 6, so a unit from one source cannot land on another source within the reading window.
- Likelihood: a Markov chain over the source amount, one Bernoulli(p(current amount)) per kiv pass, with a Gaussian reading of noise σ around (amount − loss). Per-amount p was fitted by a grid search, with profile intervals at Δnll = 0.5.
- Pooled data: the G02-P05 single-source runs (fine gauges, σ=0.1, t=12): run_9b3c093b83ca (a=1, 60 kivs), run_33acf7ca256d (2, 60), run_860fad41499a (3, 60), run_a360c335bd77 (5, 60), run_fc7378479bf9 (10, 60), run_282930e72af7 (20, 60), run_de9f9d2e5dc5 (40, 60), run_ef75a147105f (1, 30), run_60704ad5315d (2, 30), run_c1efbfa672eb (40, 150), run_6599f59992f4 (3, 100).
- I did not use run_d7e70c474664 (12 sources at 16-station spacing, 40 kivs, read at t=195). Chains from upstream sources can reach downstream ones there, so I did not model it.

## Results

Per-pass probability p(a), best estimate with profile interval (Δnll=0.5):

| a | p(a) | interval | source |
|---|---|---|---|
| 1 | 0.0245 | 0.0235–0.0255 | pooled (3 runs) |
| 2 | 0.0289 | 0.0279–0.0294 | pooled (3 runs) |
| 3 | 0.0334 | 0.0329–0.0339 | pooled (3 runs) |
| 5 | 0.0389 | 0.0379–0.0399 | pooled (2 runs) |
| 8 | 0.0404 | 0.0394–0.0414 | run_4b139f1807f5 only |
| 10 | 0.0439 | 0.0414–0.0464 | run_fc7378479bf9 |
| 15 | 0.0444 | 0.0434–0.0459 | run_4b139f1807f5 only |
| 20 | 0.0504 | 0.0474–0.0529 | run_282930e72af7 |
| 40 | 0.0479 | 0.0469–0.0489 | pooled (2 runs) |

Notes on the single-run entries. The a=8 and a=15 points come only from run_4b139f1807f5 and have no independent check. The a=10 and a=20 points also come from single runs, so their intervals are only likelihood widths and not validated. Small-amount points (1–5) agree with G02-P05 within their intervals.

## Claims

1. Per-pass transfer probability rises with amount over 1–40 units: p(1)≈0.025, p(2)≈0.029, p(3)≈0.033, p(5)≈0.039, p(15)≈0.044, p(40)≈0.048.
2. A constant rate is rejected: the profile of p(1) and p(40) differ well beyond their intervals.
3. For a/(a+K) with P=0.05, K=1 gives p(2)≈0.033 and p(3)≈0.0375, both above the measured values. The data look more consistent with K somewhat above 1, but I did not fit this, so the claim is only qualitative.
4. Single-source losses are integer-valued and at most one unit per pass.
5. At a=1 and 60 kivs, the probability of at least one loss is about 0.77, matching run_9b3c093b83ca.

## Limits

- The shape at a≤3 is pinned only to about ±4% per point, and the a=8 point rests on one run.
- Functional forms (saturating a/(a+K), exponential, power law) were not compared with a formal test.
- The contamination-free design relies on sources sharing no multiples of 6 in offset. I did not verify this numerically for the 12-source run.
- No landing timing or direction tests were repeated here.

## Suggested next tests

- Repeat the six-source design with amounts 4, 6, 10, 20, 30 to pin the middle of the curve.
- Fit a/(a+K) and 1−exp(−ka) directly to the pooled points with an explicit Δnll comparison.
- Check whether the offset-7 design shows any contamination by reading the same source at two times.
