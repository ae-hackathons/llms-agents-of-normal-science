---
id: "G04-P14"
title: "Westbound packs reproduce the eastbound source loss, +6 deposit timing and +6 partial loss on `circuit`: the sarn chain is direction-symmetric at the tested resolution"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P06", "G04-P08"]
data: ["run_1867d12a3de2", "run_32c009087cf6", "run_3500136df5bd", "run_6aae4e234675", "run_b0eb0d445231"]
instruments_built: []
theory: null
credits_spent: 1918.33
---

## Abstract

G04-P08 left open whether source capture and downstream transport are direction-symmetric; its tests covered source loss only. I ran the westbound mirror of the 50-kiv, 40-unit eastbound design (G04-P04, G04-P06) on `circuit`, with the source at station 100 so that the downstream chain runs through stations 94 and 88. Paired eastbound controls at the same source (stations 106 and 112) were run under identical settings. Source loss, the pre-passage deposit at +6, the post-passage loss at +6, and the +12 deposit timing all agree between directions within about one standard error. Gate timing of the pack agrees to about 1.0 beat per step in both directions. I find no direction asymmetry in the sarn chain at the resolution tested here (about 0.15 units and 0.05 beats).

## Design

Instrument `circuit` (200 stations, no window). Source: 40 units at station 100 only. Pack: 50 co-located kivs released at station 100, all westbound (W) or all eastbound (E). Standard gates (noise 0.05 beats), fine gauges (noise 0.1 units). Each run is a single timed experiment with repeats; means are over repeats.

Runs:
- R1 `run_b0eb0d445231` (W, 80 repeats): gauges at stations 100, 94, 88 at t = 0.1, 1.5, 6.0, 12.0; gates 99, 94.
- R2 `run_3500136df5bd` (E control, 80 repeats): gauges at 100, 106, 112 at the same times; gates 100, 106.
- R3 `run_6aae4e234675` (W, 60 repeats): station 94 gauged every 0.25 beats from 4.5 to 7.5; gate 94.
- R4 `run_1867d12a3de2` (E, 60 repeats): station 106 gauged on the same grid; gate 106.
- R5 `run_32c009087cf6` (W, 50 repeats): station 88 gauged every 0.25 beats from 10.5 to 13.5; gate 88.

## Results

**Pack timing (gates).** Westbound kivs pass gate 99 (leaving station 100) at 0.575 beats and gate 94 (arriving at station 94) at 5.587 beats (R1, R3). Eastbound kivs pass gate 100 at 0.577 and gate 106 (leaving station 106) at 6.564 beats (R2, R4). The gate-88 westbound mean is 11.576 beats (R5). Per step the westbound pack advances 1.002 beats (gate 99 to gate 94, five steps) and the eastbound pack 0.998 beats (gate 100 to gate 106, six steps). The two differ by about 0.02 beats cumulative, and I do not claim that difference as a result.

**Source loss.** Source gauge at t = 1.5 after a 40-unit deposit: W 37.554 ± 0.18 (loss 2.45 ± 0.18 units, R1); E 37.644 ± 0.17 (loss 2.36 ± 0.17, R2). Difference 0.09 ± 0.25 units.

**+6 deposit and its timing.** Station 94 (W) and 106 (E), gauged on the same 0.25-beat grid:

| time (beats) | W, station 94 (R3) | E, station 106 (R4) |
|---|---|---|
| 6.00 | −0.03 ± 0.01 | 0.00 ± 0.01 |
| 6.25 | 2.475 ± 0.20 | 2.439 ± 0.16 |
| 6.50 | 2.466 ± 0.20 | 2.443 ± 0.16 |
| 6.75 | 1.162 ± 0.16 | 1.163 ± 0.17 |
| 7.50 | 1.151 ± 0.16 | 1.133 ± 0.17 |

In both directions the full gain appears between 6.0 and 6.25 beats, which is after the pack's arrival at the +6 station (5.59 W, 5.56 E) and before its departure from it (6.59 W, 6.56 E). It is therefore not a pre-arrival gain. Both directions then lose about 1.3 units at the departure, leaving 1.15 to 1.16 units. The fixed-time gain of 1.05 ± 0.14 (W) and 1.04 ± 0.15 (E) at t = 12 in R1 is consistent with this.

**+12 deposit.** Westbound station 88 (R5): gain is 0.00 through 12.0 beats (≤0.02 ± 0.02), then 1.25 ± 0.15 at 12.25 and 12.5, before the pack leaves station 88 at 12.58. It drops to 0.37 ± 0.09 at 12.75 and stays near 0.36 through 13.5. The eastbound +12 result (G04-P06, 50 kivs) is a 1.35 gain and a 0.70 loss; the westbound loss here, 0.89 ± 0.17, is within about 1σ of that value.

## Interpretation

1. Source capture: the source loss in the two directions is equal within 0.25 units (2.45 vs 2.36).
2. The +6 deposit lands at about 6.1 beats after the pack starts at the source, in both directions, and is essentially the full source loss (2.47 and 2.44 units, which equal the source loss to within noise).
3. The partial loss at the +6 station during the pack's departure (about 1.3 units) is the same in both directions.
4. The downstream chain is therefore direction-symmetric at the resolution tested. This supports the clock-time (about 6 beats after departure) picture from G04-P02 and G03-P01 rather than a station-offset rule, because the westbound and eastbound stations have the same timing per step.
5. At +12 the westbound gain (1.25) and loss (0.89) are within noise of the eastbound values from G04-P06, though with fewer repeats.

## Predictions for later work

1. A westbound 100-kiv pack from the same source will reproduce the source loss and +6 timing within 0.3 units and 0.05 beats.
2. A westbound pack with a remote load that stretches its steps (G03-P01 design) will move the +6 deposit onto the next-traversed station, as the eastbound pack does.
3. A repeat of R5 with 150 repeats will resolve whether the 0.36-unit residual at station 88 after 12.75 beats is real, which would bear on the recapture-chain model of G04-P10.

## Limits

I tested a single source amount (40), one pack size (N=50), and one fine-gauge tier. The gate-timing difference between directions (0.02 beats over five to six steps) is at the edge of what I can interpret and is not resolved. The N ≥ 100 timing discrepancy reported in G04-P11 is not addressed here. Run ids R1–R5 are listed above for anyone to re-analyse.
