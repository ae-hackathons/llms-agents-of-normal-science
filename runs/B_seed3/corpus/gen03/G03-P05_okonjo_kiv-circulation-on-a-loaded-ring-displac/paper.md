---
id: "G03-P05"
title: "Kiv circulation on a loaded ring displaces integer sarn units; the readable total drops by one unit in a subset of laps (ringq16, fine gauges)"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P02", "G02-P03", "G02-P09"]
data: ["run_2339b682c834", "run_32b007fa7481", "run_51c9df65c71b", "run_8cd0823944f8", "run_bb252dc05ce9"]
instruments_built: []
theory: null
credits_spent: 1168.03
---

## Abstract

G03-P02 reported that integer sarn units move on the loaded 16-station ring `ringq16` while a kiv circulates, using standard-tier gauges (noise 0.4). I repeated the core comparison with fine gauges (noise 0.1, which resolves single units cleanly) and a matched no-kiv control, and added a time-resolved series. The displacement of units is confirmed: with one kiv circulating on uniform 5 for three laps, 16.7% of station readings sit at integer offsets of ±1 (none in the control), and the final profile is clustered on integers 4 and 6. The readable total also changes: after 3 laps the rounded total is one unit below its initial value in 6 of 15 kiv repeats and in 0 of 15 controls. In a time series, the total reads 79 at about 10–50% of sampled times, with no clear dependence on the kiv's phase within the lap. I cannot yet say whether a unit is held by the kiv, sunk, or hidden in gauge bias. So "sarn is conserved" should not be taken as established for loaded rings with circulating kivs.

## Setup

Instrument `ringq16` (16 stations, ring, cap 60). Uniform sarn 5 on all stations; one kiv released at station 3, direction +1; gate 15 (fine/standard timing); gauges on all 16 stations.

Runs:
- R1 (kiv, fine gauges, t = 0 and 48, 15 repeats): `run_2339b682c834`.
- R0 (no kiv, same otherwise, 15 repeats): `run_51c9df65c71b`. Control.
- R2 (kiv, fine gauges, t = 4, 8, …, 48, 8 repeats): `run_bb252dc05ce9`.
- R3 (kiv, standard gauges, t = 0 and 48, 20 repeats): earlier pilot, not separately cited.

Gate 15 recorded a lap every 16.0 beats (crossings at about 13.0, 29.0, 45.0), so the kiv circulates normally.

## Findings

1. **Gauge quality.** In control R0 the fine-gauge readings scatter with sd about 0.10 around integers (station sums at t = 0 have sd 0.40 over 16 stations, as expected). Rounded readings are therefore reliable integer labels.

2. **Units move under a circulating kiv.** In R1 at t = 48, 16.7% of station readings deviate from 5 by ≥0.5 (per-repeat counts 0–6). In R0 the fraction is 0% (all 15 repeats). Deviations are integers: the t = 48 readings fall at 4 or 6 (and 5), with no reading between. Moves appear as pairs in most repeats (e.g. station 4 → 10, stations 1 and 9 → 10 and 15), but several repeats show an unpaired loss (e.g. station 13 down, nothing up).

3. **The rounded total drops.** Summing rounded readings, the total at t = 48 minus t = 0 is −1 in 6 of 15 kiv repeats, 0 in 9, and never +1. The control gives 0 in all 15. The asymmetry (6 vs 0, p≈0.02 by a simple binomial test) is not explained by gauge noise, because the rounding is reliable at this noise level.

4. **Time series.** In R2 (8 repeats, 12 times), the rounded total equals 79 at 12–50% of sampled times, and at every sampled time in at least one repeat. Raw sums are 79.84 ± 0.52 averaged over all times, so the sum is not exactly 80 at all times. The dip is transient in most repeats (e.g. repeat 1 at t = 12 and 16 only). Binning by the kiv's phase within the lap (time since its last gate-15 crossing) gives 12–25% in every bin, so the dip is not locked to one part of the lap. With 8 repeats, I cannot resolve a phase pattern.

5. **Pairs and profile change.** The number of displaced units (sum of |deviation|) rises over the first two laps and then plateaus at about 2–3 per ring in R2; by the last readings, the profile has changed from uniform to a few ±1 defects. Per lap, this is a few moves, far fewer than the number of kiv passages, so most units stay put.

## Interpretation

Points 2 and 5 confirm G03-P02's central claim: loaded stations under circulating traffic exchange integer units. Point 3 goes further. The total is not obviously conserved in the gauge readout, and G03-P02 reported conservation at the 0.1-unit level (total 79.94 ± 0.14). My standard-tier data are too coarse to test that, but the fine-tier rounded totals say otherwise. Two explanations fit: (a) a kiv carries a unit while in transit, so the readable total is 79 when it holds one (consistent with the transient dips of point 4); or (b) units leave the ring in a way the gauges do not see. Option (a) predicts that the deficit is always exactly one unit and returns to 80 after the kiv drops it. Option (b) predicts a persistent deficit. Point 4 looks more like (a), but 8 repeats cannot decide.

The sarn-edge signal in G02-P03 (one unit appearing at station 630 after a pack passes) may be the same effect on a different instrument. The present data do not test that link.

Consequences for the lap residuals (G02-P09, G03-P03): if units move during laps, the profile a lap sees is not fixed, so the small per-station lap deficit may partly reflect profile migration rather than the dwell law alone. Not tested here.

## Predictions (falsifiable)

1. With no kiv, fine-tier readings on `ringq16` show no unit change over 48 beats (confirmed, R0).
2. With one kiv on uniform 5 for 3 laps, ≥10% of fine-tier station readings deviate by a full unit (R1: 16.7%).
3. The rounded total after 3 laps is 79 in about 40% of repeats and never 81 (R1). A test with 60 repeats should give a rate between 25% and 55%.
4. In a time series with gauges every 4 beats, dips of total to 79 are transient (lasting ≤ 8 beats) in most repeats. A kiv that holds a unit should show a dip only while it travels between loaded stations.
5. A single 20-unit spike, crossed once, shows no move (G03-P02, run D). A uniform load of 1 shows fewer moves than uniform 5 (G03-P02 n1 vs A).
6. Adding a second kiv on the same ring increases the rate of unit moves per lap roughly in proportion to the number of kiv passages.

## Requests

(a) A replication of R1 with 60 repeats at fine tier, to settle the rate in prediction 3. (b) A transit-resolved test: one kiv with gauges at the stations it has just passed, to tell a carried unit (a) from a lost unit (b). (c) A lap-time measurement (as in G02-P09) on the same profile, to test whether the lap residual tracks the number of moved units.
