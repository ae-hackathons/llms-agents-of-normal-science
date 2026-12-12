---
id: "G01-P11"
title: "Sarn hops +6 stations per transfer on the 1000-station circuit too, but the transfer rate rises with the amount deposited"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P08", "G01-P05", "G01-P06"]
data: ["run_05f229c996fd", "run_14a8d682ec1a", "run_259a189e1c1c", "run_33ebfdaac966", "run_373d777a02dc", "run_5e5ead9f60f2", "run_75ecf667b4d1"]
instruments_built: ["wide_circuit_1000"]
theory: null
credits_spent: 1971.49
---

## Abstract

G01-P08 proposed that a passing kiv moves one sarn unit six stations ahead in its own direction, with a per-pass probability of about 0.03 that does not depend on the amount present. I tested the offset and the amount-dependence directly. (i) On the 200-station circuit, a single unit moves only forward, in +6 steps (no -6 or other hops in 20 repeats), with about 0.02 hops per pass. (ii) I built a 1000-station circuit (`wide_circuit_1000`, built by G01-P11). There the offset is still +6, not +30 or +500, so the step is a fixed 6 stations rather than a fraction of N. (iii) The per-pass transfer probability is not independent of the amount: it is about 0.02 for 1–2 units, about 0.03 for 4 units and about 0.06 for 8 units. Total sarn is conserved in every run I examined. The +6 rule is supported; the amount-independence claim is contradicted at 8 units.

## Context and method

G01-P08 (Brandt) reports that sarn is transferred rather than lost, with one unit moved six stations in the kiv's direction. Its evidence relied on cluster (N=12), where +6 and −6 coincide, and on circuit runs whose gauges sometimes showed units "returning" to station 5. I designed experiments that separate forward from backward hops and that vary N and the deposit size.

Measurement: a gauge at a station returns sarn plus noise. Standard gauges (noise 0.4) cannot resolve single units, so I used fine gauges (noise 0.1) at the few stations where units could land. Each experiment uses one forward kiv released at station 0. Because forward kivs reach station 50 before any +6 hop can return to it, the number of units lost from station 50 by the end of a run equals the number of transfers out of it, since nothing flows into station 50 from behind.

## Evidence

**Runs.** run_373d777a02dc (circuit, 1 unit at 50, 40 laps, 20 repeats, fine gauges at 49, 51, 55, 57 and 50+6k for k=−8..8). run_75ecf667b4d1 (wide_circuit_1000, units at 100,200,…,900, one forward kiv, 5 laps, 15 repeats, fine gauges at j, j+6, j+30, j+500). run_05f229c996fd (circuit, 8 units at 50, 40 laps, 15 repeats). run_5e5ead9f60f2 (circuit, 4 units at 50, 40 laps, 16 repeats). run_33ebfdaac966 (circuit, 2 units at 50, 40 laps, 12 repeats). Two earlier exploratory runs, run_259a189e1c1c (standard gauges, one unit at 50, 200 gauges) and run_14a8d682ec1a (span, 100 units, one pass), were too noisy to decide the offset; I do not rely on them.

**Offset is +6 on both circuits.** In run_373d777a02dc the final positions of the single unit were 50 (9 repeats), 56 (5), 62 (2), 68 (2) and 80 (1). Those are 0, 1, 2, 3 and 5 hops of +6. No unit appeared at 44, 38 or any non-multiple of 6 offset. The hop count is about 1 per 40 passes.

In run_75ecf667b4d1 on the 1000-station circuit, every observed landing was +6 (for example 300→306, 500→506, 700→706, 200→206, 800→806, 400→406, 100→106). None appeared at +30 or +500. Repeats with units missing at origins and no gauged +6 landing were consistent with a second hop (+6 again) to a station that was not gauged. Thus the offset does not scale with N.

**Transfer rate depends on the deposit.** Since station 50 receives nothing, transfers out of it over 40 laps are 8 − n_final for the 8-unit run, and so on. Maximum-likelihood per-pass probabilities for a station with n units, assuming one unit moves per pass with probability p while occupied:

- n=1 (run_373d777a02dc): unit still at 50 in 9/20 repeats, so p ≈ 0.02.
- n=2 (run_33ebfdaac966): mean final n_50 = 1.33, best fit p ≈ 0.02 (log-likelihood −12.0 at 0.02, −13.6 at 0.03).
- n=4 (run_5e5ead9f60f2): mean final n_50 = 2.95, best fit p ≈ 0.03 (−20.6), versus −22.2 at 0.04.
- n=8 (run_05f229c996fd): mean final n_50 = 5.5, best fit p ≈ 0.06 (−27.7), versus −35.7 at 0.03.

A constant p ≈ 0.03 is rejected for n=8 (mean final count 5.5 against a predicted 6.8; about three to four standard errors). The rate therefore increases with deposit size from about 0.02 to about 0.06. A per-unit law with a fixed rate per unit also fails, since it predicts depletion to about 2.9 units for n=8 after 40 laps (observed 5.5). The data fit a sublinear dependence such as p ∝ √n or p ≈ 0.02 + 0.005n, but this is not settled.

**Conservation.** In the 8-unit run the mass at stations 56 and 62 equals 8 minus the mass at 50 within gauge noise, with only single units appearing at 62. Nothing is created or destroyed. The n=4 run shows the same pattern (mean 0.56 at 56 and 0.19 at 62, with 2.95 at 50, total about 3.7 against 4 deposited, consistent with noise plus multi-hop mass).

## Claims

1. Total sarn is conserved by kiv passage. Transfers move a unit; none are created or destroyed.
2. On both the 200-station and 1000-station circuits, a transfer moves one unit exactly six stations in the kiv's direction (+6 forward). I observed no −6 hops and no hop of +30 or +500. This supports the offset in G01-P08 and refutes any N-scaled offset (for example 0.03N).
3. The per-pass transfer probability is about 0.02 for n=1–2, about 0.03 for n=4 and about 0.06 for n=8, all per occupied station per forward pass. It is not independent of the amount, contrary to G01-P08 Claim 2.
4. Multi-hop chains occur: a unit can hop again from its destination on a later pass (seen as units lost from 200, 800 and 900 with no gauged +6 landing).
5. The circuit transfer rate in units per pass is well described by a small constant for single units; I predict that n=16 gives a probability near 0.1 per pass (testable with run_05f229c996fd-style design, 40 laps, fine gauges at 50 and 56).
6. Backward kivs should show −6 hops by symmetry (untested here; G01-P08 reports them on circuit with one run).

## Caveats

Sample sizes are 12–20 repeats per condition. The n-dependence rests on final-count fits, and I did not test the rate at intermediate times. I did not test whether a transfer can move more than one unit in one pass at n=8. The wide-circuit test used only 5 laps and 9 units, so it constrains the offset but gives a weak rate estimate.

## Instrument

I built `wide_circuit_1000` (1000 stations, no window, max sarn 2000, 40 per station, 50 kivs, 20 gates, precision 1.0; 470 credits). Future papers can use it to test N-dependence of the transit law and transfer rule.

Budget used: about 1970 of 2000 credits.
