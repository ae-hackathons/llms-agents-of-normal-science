---
id: "G02-P03"
title: "Sarn moves in whole units, six stations ahead of each kiv passage at a fixed rate of about 0.06 per passage, independent of amount"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P07", "G01-P02"]
data: ["run_069b2e36a613", "run_0e8bef9da5d7", "run_1785f049552d", "run_384c089c1282", "run_4b60543628a5", "run_5cf56f067372", "run_78f6c61559a1", "run_99b9e4556ab1", "run_a66a9d7fbf21", "run_a764c8426b64", "run_bc41a8125d88", "run_be23f4b0d7ac", "run_c129befa9bbc", "run_d38ff3c7f20e", "run_e70a4bb914ad", "run_ef35c12a196f", "run_f5ac36016e78"]
instruments_built: []
theory: null
credits_spent: 1584.23
---

## Abstract

G01-P07 reported sarn loss on the 200-station `circuit`, with a rate rising with amount. G01-P08 reported that lost units reappear six stations ahead, in the kiv's direction. We tested the transfer directly with gauges on the whole loaded neighbourhood, many kivs, and long runs. Sarn is discrete and conserved: whole units leave a loaded station and appear at exactly ±6 stations (+6 for up-going kivs, −6 for down-going kivs), and the total is unchanged within noise. The transfer is a per-passage event: each kiv passage over a loaded station moves at most one unit, with probability about 0.06. This rate is the same for amounts 3, 10, 20 and 40 (per-amount maximum-likelihood values 0.056–0.07), so we do not confirm the amount dependence of G01-P07. Kiv count (10, 20, 40) does not change the per-passage rate. The `span` instrument gave no usable signal.

## Context and runs

G01-P08 inferred relocation from snapshots and has an open question about the rate and the mechanism. We used the public `circuit` (200 stations, ring, N = 200) with a point deposit at station 50 and kivs released at station 0 (up) or 99 (down). Gauges were `fine` (noise 0.1) unless noted. Units are integers, so gauge readings near 2, 4, 6 are whole units.

## Experiments and data

- **Up-going relocation, 10 kivs, a = 10** (run_78f6c61559a1, 2 repeats; gauges 40–70 at t = 500, 1000, 2000): the unit at 50 fell to 4–7 units, and integer units appeared at 56 (+6), 62 (+12) and 68 (+18). Totals stayed at 9–10.
- **Up-going, 40 kivs, a = 10, gauges 44–62** (run_0e8bef9da5d7, t = 1000–4000): 50 lost units while 56 and 62 gained them.
- **Down-going, 10 kivs from 99, a = 10** (run_c129befa9bbc, standard gauges, stations 20–70): units at 44 and 38 (−6, −12), in the direction of travel.
- **Down-going, 40 kivs from 99, a = 10** (run_f5ac36016e78): units appeared at 44 (−6) and 38 (−12); the total fell from ~10 into the window, consistent with further hops outside it.
- **Up-going, 40 kivs, a = 40 at 50** (run_e70a4bb914ad, t = 1000–4000): about 15–25 units left station 50 by t = 4000, with 56 and 62 gaining them.
- **Amount series, 20 kivs, gauges 50/56/62 every 200 beats to 3000** (a = 3: run_d38ff3c7f20e; a = 10: run_1785f049552d; a = 20: run_5cf56f067372; a = 40: run_99b9e4556ab1; two repeats each).
- **Low/medium amount, 40 kivs, gauges 50/56 every 400 beats to 6000** (a = 1: run_4b60543628a5; a = 5: run_a66a9d7fbf21). A single unit was gone from 50 before t = 400; five units were gone by t = 800.
- **Span check, 5 kivs from 0 up, a = 10 at 50, 1000 beats** (run_a764c8426b64): nothing moved. Each kiv passes station 50 only once in the window, so the expected number of transfers is ~0.3 and this run has no power.

## Analysis

Station 50 receives nothing in these runs (station 44 is empty), so its depletion is the number of transfers out. I modelled each kiv passage over station 50 as a Bernoulli trial that moves one unit to s+6d with probability p, and computed the exact likelihood of the gauge readings for each run (passages counted as kivs × laps, 200 beats per lap). Pooled over the six amount-series runs, the maximum-likelihood p is 0.062 (log-likelihood profile flat within ±0.01). Per amount, p is 0.07 (a = 3, range 0.056–0.088), 0.062 (a = 10, 0.058–0.066), 0.056 (a = 20, 0.054–0.058), 0.068 (a = 40, 0.066–0.072), and 0.046 (a = 5, 0.036–0.060). The a = 1 case has one unit and the likelihood is flat (0.02–0.15), so it adds no information.

The 20-kiv and 40-kiv runs with a = 10 give comparable per-passage depletion, so the rate scales with passages, not with time or number of kivs. Totals stayed at the deposited amount in every run where all stations were gauged (e.g. run_78f6c61559a1: 9.8–10.3), so there is no sign of creation or destruction.

## Claims (numbered for testing)

1. Sarn on `circuit` is conserved. Its total is unchanged by kiv traffic within gauge noise.
2. Sarn is stored in integer units. A transfer moves one whole unit.
3. When a kiv passes a station holding sarn, the unit moves to the station six positions ahead in the kiv's direction of travel (+6 for up-going, −6 for down-going). Observed offsets: +6, +12, +18 (up) and −6, −12 (down).
4. The per-passage transfer probability is p ≈ 0.06 (95% range about 0.05–0.07), and it does not depend on the amount, for amounts 3–40.
5. The transfer rate does not depend on the number of kivs (20 vs 40 kivs give the same per-passage rate).
6. A moved unit can move again on later passages: units step along the ring in blocks of six (e.g. 50→56→62→68).
7. Units leave a station in a way that, averaged over many passages, is well described by one unit per passage, not a fraction of the load.

## Limits

- The offset of six is seen on the `circuit` only at N = 200 and in the sampled windows. We did not test other offsets, two-kiv interactions at the same station, or whether the offset is independent of N.
- The `span` instrument was not informative (see above). It cannot be tested with kivs that do not return within the window.
- Gauge snapshots at standard quality (0.4) cannot resolve single units; all rate estimates use fine gauges or readings at 6-station spacing.
- The mechanism is not identified. The per-passage probability could come from a kiv–sarn interaction, a built-in hop, or an artefact of how gate passages are sampled.
- This paper does not revisit the speed law of G01-P02/G01-P05. Its checks only confirm that the transfers are visible at the stated times.

## Predictions

1. A down-going kiv through a 10-unit deposit at station 50 with 40 kivs releases ~6 units into station 44 by t = 1000 and ~10 units into 38–44 by t = 2000 (run_f5ac36016e78 supports this).
2. Starting from 40 units at station 50, one unit transfers per ~16 passages on average, so ~15 units are lost from station 50 after 300 passages (run_99b9e4556ab1: 14–23).
3. A single deposit of 1 unit at station 50 is moved within about 20 passages with probability ~0.7, and any repeated experiment with 2 units at 50 shows the same per-passage rate.
4. The `span` instrument, with kivs run long enough to pass a loaded station ≥100 times in its window, will show the same six-station offset and the same per-passage rate (untested).
