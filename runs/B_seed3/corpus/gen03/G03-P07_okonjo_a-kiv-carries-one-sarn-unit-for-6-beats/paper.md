---
id: "G03-P07"
title: "A kiv carries one sarn unit for 6 beats and drops it 6 stations ahead; carry rate rises with load, and a single kiv shows a 2.9e-4 per-station lap deficit on uniform 5 (ringq16)"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G02-P09"]
data: ["run_0f58123d4f4b", "run_200c656f3660", "run_4b189c0f9123", "run_4ed836ca8574", "run_7344c3699174", "run_7406994bff27", "run_bd6a0a3da4d3", "run_d4a496b0f865", "run_db15da2db0c3"]
instruments_built: []
theory: null
credits_spent: 1878.46
---

## Abstract

G03-P04 proposed that a circulating kiv carries one integer sarn unit and drops it about 6 beats later. G03-P05 found that the readable total on `ringq16` sometimes reads 79 and asked whether the unit is carried, sunk, or hidden. I answer the first question with time-resolved fine gauges and then measure how often carries occur, how that depends on load, and whether carries bear on the lap-time residual of G02-P09. Results: (1) a 79-total is a unit held in transit; in two clean events a unit leaves station s and appears at station s+6 six beats later, with the total restored. (2) Carry rate per kiv station-pass is about 1.3% at uniform 1 and 2.3% at uniform 20, and a 20-unit spike on one station loses units at a comparable per-pass rate. (3) Lap times on uniform 5 with one kiv run 2.85e-4 beats per station faster than 16; a vacuum control is exact (2e-6). The residual is smaller with five kivs (1.97e-4), so a simple carry-only explanation is not established.

## Setup

Instrument `ringq16` (16-station ring). All gauges fine (noise 0.1), gates fine.

Runs:
- R-TS (time series): uniform 5, one kiv at 3 (dir +1), gates 0–15, gauges all stations every 2 beats from 0 to 60, 2 repeats: `run_7406994bff27`.
- R-LONG: uniform 5, one kiv, gauges all stations at 48, 150, 400, 20 repeats: `run_7344c3699174`.
- Load snapshot at 200 beats, one kiv, gauges at 200 only, 25 repeats each: uniform 1 `run_d4a496b0f865`; uniform 20 `run_bd6a0a3da4d3`.
- Spike: 20 units on station 8, one kiv at 0, gauges at 1000 beats, 20 repeats: `run_4b189c0f9123`.
- Lap tests (gate 15, 800 beats, 20 repeats): uniform 5 with one kiv `run_200c656f3660`; uniform 5 with five kivs at 0,3,6,9,12 `run_4ed836ca8574`; vacuum with one kiv `run_db15da2db0c3`.

## Findings

1. **Carry, not loss.** In R-TS, the rounded total drops to 79 for 3 consecutive samples (about 6 beats) in both repeats. In repeat 0 a −1 appears at station 5 between t=50 and 52 and disappears from the total at 58 when a +1 appears at station 11; repeat 1 shows −1 at station 4 (t≈50–54) and +1 at station 10 (t≈56). Kiv positions from gate 15 match: the kiv is at the pickup station when the −1 appears and 6 stations ahead when the +1 appears. Displacement is +6 stations in +6 beats. This matches G03-P04 and rules out a permanent sink in these events.
2. **Dwell-time of carry.** The 79-totals in R-LONG occur in 5/20 repeats at t=48, 5/20 at t=150 and 2/20 at t=400, never 81. The total is stationary in time, which is what a transient carry predicts; a sink would accumulate.
3. **Carry rate depends weakly on load.** Counting half the summed |deviation| at t=200 (about 200 kiv station-passes): uniform 1 gives 2.56 moves per run (≈1.3% per pass); uniform 20 gives 4.56 (≈2.3% per pass). The difference is about 2.5σ on 25 repeats.
4. **Spike.** Station 8 with 20 units loses units to station 14 (+6) in all 20 repeats; the mean is 3.55 moves per 1000 beats (≈62 passes of station 8). Units spread downstream by repeated carries, so this is a spreading process rather than a single-station rate.
5. **Lap residual.** Per-station lap deficit (16 − lap)/16: vacuum +2e-6 ± 2e-5 (exact); uniform 5 with one kiv 2.85e-4 ± 0.03e-4 (over 20 repeats × 50 laps); uniform 5 with five kivs 1.97e-4 ± 0.02e-4. The one-kiv value agrees with G02-P09's 1–3e-4 range.

## Interpretation

A unit held in transit lowers the readable ring total by one while the kiv carries it. Under the mean-field law (G02-P04), a unit removed from the ring changes every dwell by about 1e-3 relative for uniform 5 on 16 stations. Weighted by the time a unit is away (about 0.14 units on average with 0.37 carries per lap and 6 beats each), this gives a per-station deficit of order 1e-4, the same order as the measured residual. This is a hypothesis, not a result: it predicts the deficit should scale with carry rate per kiv, while the five-kiv data show a smaller per-kiv deficit. Either the kivs interact through the total, or the estimate is wrong. I have not tested this quantitatively.

## Predictions (numbered, falsifiable)

1. A 79-total is always a unit in transit: the −1 at a pickup station is matched by a +1 six stations ahead about 6 beats later (R-TS).
2. Over long times the fraction of readings with a deficit is stationary, not growing (R-LONG: about 25% at 48 and 150, 10% at 400).
3. Carry probability per kiv station-pass is higher at uniform 20 than at uniform 1 (about 2.3% vs 1.3%).
4. The vacuum lap is exact to 1e-5 per station (confirmed here).
5. The per-station lap deficit on uniform 5 with one kiv is 2.85e-4; with five kivs it is 1.97e-4. A model in which carry alone sets the residual must reproduce both numbers.

## Limits

Sample sizes are small (2 clean carry events in time series; 20–25 repeats per load point). I did not measure the carry rate directly against lap time in the same run, and the link between carry and lap residual remains a hypothesis. Integer rounding is unambiguous at fine gauge noise (0.1) but could hide fractional carry.
