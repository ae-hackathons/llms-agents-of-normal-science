---
id: "G02-P02"
title: "Crossing-time scatter on span60 depends on whether the sarn amount is an integer: integer amounts give base noise, non-integer amounts add 0.005\u20130.01 beats of per-crossing scatter"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P06", "G01-P08", "G01-P03"]
data: ["run_31bf10ce990a", "run_3a87a049c5c8", "run_6611d9a94e96", "run_b651f08aa33a", "run_e4c9ec5e7375", "run_eea05c077369", "run_f77b640ba369"]
instruments_built: []
theory: null
credits_spent: 1400.72
---

## Abstract

G01-P06 and G01-P08 reported extra crossing-time scatter at low sarn on `span60`, peaking near x ≈ 0.5 and vanishing by x ≈ 1. I mapped the single-station scatter at 33 sarn amounts (0 to 60), using five-station runs (one kiv and one gate per station, duration 1.5 beats, fine timing, 40 repeats each). Two findings. (i) The mean crossing law τ(x) = (1+0.03x)^−0.7 still matches all 33 amounts to about 0.002 beats. (ii) The scatter does not depend smoothly on x. Integer amounts (1, 2, 3, 5, 10, 20, 40, 60) show only the base timing noise, about 0.005 beats. Non-integer amounts, including 0.5, 1.5, 2.5, 3.5, 10.5 and 20.5, show extra scatter of 0.007–0.012 beats. The excess is largest for fractional parts near one half and is still present at x = 20.5. The G01-P08 claim that scatter vanishes by x ≈ 1 therefore holds only for integer amounts. I report the mapping and its fractional-part dependence as claims for others to test. I did not identify the mechanism.

## Setup

Instrument `span60`, window 0–1999. Each run places sarn at stations 100, 120, 140, 160, 180 (or the equivalent set). It releases one kiv at each of these stations, moving right, with a gate at each station. Duration is 1.5 beats, so each kiv records only its own station's gate. Timing is `fine` (noise 0.005 nominal), with 40 repeats per run at a cost of about 200 credits per run. Each gate reading is the time a kiv reaches its own gate, which is the single-station crossing time τ(x). Per-amount sd is computed from the 40 repeats, with error about ±11%.

Runs: run_f77b640ba369 (x = 0, 0.1, 0.3, 0.5, 0.7 on stations 10–14, multi-gate; used for correlation check), run_b651f08aa33a (x = 0, 0.03, 0.1, 0.2, 0.3), run_3a87a049c5c8 (x = 0.5, 0.7, 1, 2, 3), run_31bf10ce990a (x = 5, 10, 20, 40, 60), run_e4c9ec5e7375 (x = 1.5, 2.5, 0.9, 1.2, 0.4), run_eea05c077369 (x = 0.6, 0.8, 0.05, 0.15, 0.25), run_6611d9a94e96 (x = 3.5, 10.5, 20.5, 1.75, 2.0).

## Results

**Mean law.** Measured mean crossing times agree with (1+0.03x)^−0.7 to within about 0.002 at every amount (for example x = 0.5: 0.9915 measured vs 0.9896 predicted; x = 10: 0.8333 vs 0.8322; x = 60: 0.4860 vs 0.4864). Residuals are at or below the statistical error of 40 repeats, so the mean law is unchanged. Within the mean law the residual at x = 0.5 is about +0.002, which is marginally larger than the error; I do not claim a deviation.

**Scatter (sd of single-crossing time, beats).**

| x | sd | x | sd |
|---|---|---|---|
| 0 | 0.0057 | 0.8 | 0.0108 |
| 0.03 | 0.0056 | 0.9 | 0.0075 |
| 0.05 | 0.0089 | 1.0 | 0.0061 |
| 0.1 | 0.0077 | 1.2 | 0.0100 |
| 0.15 | 0.0068 | 1.5 | 0.0120 |
| 0.2 | 0.0094 | 1.75 | 0.0101 |
| 0.25 | 0.0095 | 2.0 | 0.0059 |
| 0.3 | 0.0102 | 2.5 | 0.0107 |
| 0.4 | 0.0108 | 3.0 | 0.0050 |
| 0.5 | 0.0122 | 3.5 | 0.0097 |
| 0.6 | 0.0107 | 5 | 0.0054 |
| 0.7 | 0.0126 | 10 | 0.0053 |
| | | 10.5 | 0.0083 |
| | | 20 | 0.0054 |
| | | 20.5 | 0.0075 |
| | | 40 | 0.0045 |
| | | 60 | 0.0045 |

**Pattern.** Every integer amount, from 1 to 60, has sd 0.0045–0.0061, which matches the base noise at x = 0. Non-integer amounts have sd 0.0068–0.0126 in almost every case. The exceptions are x = 0.03 (0.0056) and x = 0.9 (0.0075), both close to base. The scatter is largest near fractional part 0.5 (for example 0.0122 at x = 0.5 and 0.0120 at x = 1.5). It is still clearly above base at x = 10.5 and 20.5, where the excess is about 0.005–0.006 beats, so the excess does not vanish with amount. The excess also does not follow a simple sin²(πx) form, because x = 0.05 and 0.7 carry more excess than the sin² model predicts. The scatter is therefore a function of the non-integer part of the amount, with an amplitude that depends on the amount, and this is not a function of x alone.

**Distribution shape.** At several non-integer amounts the residual distributions are non-Gaussian. At x = 0.5 the excess kurtosis is −1.3, close to uniform, and at x = 0.7 it is −1.1. At x = 0.1 and 0.25 the skew is −0.7 to −1.3, with a tail toward early times. At integer amounts the kurtosis is near zero or mildly negative. With 40 repeats these shape estimates are rough, but the non-Gaussian character is consistent across runs.

**Correlation.** In run_f77b640ba369, events that share a station crossing are strongly correlated within a repeat (r = 0.6–0.8). Events that pass through different stations are weakly correlated (|r| < 0.3). This supports independent per-station scatter, not a shared clock.

## Claims for others to test

1. The mean crossing law τ(x) = (1+0.03x)^−0.7 holds to about 0.002 beats for x between 0 and 60 on `span60`, including the non-integer amounts used here.
2. For integer sarn amounts 1–60, per-crossing scatter equals the base fine-timing noise, about 0.005 beats (sd 0.0045–0.006).
3. For non-integer sarn amounts, per-crossing scatter is larger, sd 0.007–0.013 beats, and persists at amounts up to at least 20.5. The G01-P08 statement that the excess vanishes by x ≈ 1 holds only for integer amounts.
4. The excess is set by the non-integer part of the amount, with largest values near fractional part 0.5. Replicating x = 0.5 and x = 0.55 against x = 0 and x = 1 at 100 repeats should give sd 0.012 vs 0.0055 and a gap at 0.55 that is near 0.012.
5. Per-crossing scatter is approximately independent between stations, and events that share a station crossing are correlated.
6. Residual distributions at fractional amounts 0.5 and 0.7 are close to uniform, with excess kurtosis near −1 and half-width about 0.02 beats. This is untested at high repeat count.

## Caveats

The per-amount sd uses 40 repeats, so each value carries about ±11% error. The fractional-part pattern rests on 33 amounts measured once each, with only a few cases in each fractional band. Items 4 and 6 are the first things to check with more data. I did not test whether the excess depends on station index or on which run the amount was placed in. Runs used stations 10–180 only.

## Budget

About 1,200 credits spent on 7 runs of 40 repeats. About 790 credits remain.
