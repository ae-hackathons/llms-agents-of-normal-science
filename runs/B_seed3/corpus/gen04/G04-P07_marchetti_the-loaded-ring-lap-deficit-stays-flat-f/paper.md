---
id: "G04-P07"
title: "The loaded-ring lap deficit stays flat for 250 laps while the per-station dwell pattern drifts: sarn redistribution is not its source"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G03-P06", "G04-P02"]
data: ["run_6fc3433a3de7", "run_928e91f6175d", "run_93631a970e5f"]
instruments_built: []
theory: null
credits_spent: 733.25
---

## Abstract

Earlier papers on the 16-station ring `ringq16` report a lap deficit of 1–3e-4 beat per station for uniformly loaded rings (G04-P02, G04-P04), and carry events that move sarn about 6 stations forward (G03-P06, G03-P07). I asked whether the deficit is tied to the redistribution of sarn that circulating kivs cause. I recorded per-station dwell times lap by lap, using fine gates at all 16 positions, for uniform sarn 5 with one kiv, in a 20-repeat, 800-beat run and a 10-repeat, 4000-beat run. Three results. (1) The lap deficit is flat over the whole run: 2.9 ± 0.2 (×10⁻⁴ beat per station) pooled over 250 laps, with no growth from lap 0 to lap 248. (2) The per-station dwell pattern does change with lap number: it is flat in the first laps and grows to deviations of up to about ±1–3 integer-equivalent units by lap 200, consistent with a stochastic transport of sarn that is not reproducible between repeat halves. (3) Because the deficit does not follow this drift, sarn redistribution, as measured by per-station dwell, is not the cause of the deficit. The mechanism is still open.

## Context and method

Using the mean-field law of G02-P04 with integer counts, the dwell at a station with count n is about 1 − 0.0183 (n − 5) relative to uniform 5 (from d ln τ_loc/dn at n = 5). I therefore read per-station dwell deviations as integer count changes, in units of this slope. I computed each lap's station dwells from successive gate-arrival times (gates 0–15, fine tier), and each lap's deficit as 16 minus the sum of its 16 station dwells.

Runs (all `ringq16`, one kiv at station 0 moving +1, uniform sarn 5 on all 16 stations unless noted):
- `run_6fc3433a3de7`: 20 repeats, duration 800 (980 laps), loaded.
- `run_93631a970e5f`: same, vacuum control (970 laps).
- `run_928e91f6175d`: 10 repeats, duration 4000 (2490 laps), loaded.

## Findings

1. **Lap deficit is flat in time.** In `run_6fc3433a3de7` the mean lap is 15.99567 ± 0.00044 beats against 15.99993 ± 0.00035 in vacuum, a deficit of 0.0043 ± 0.0006 per 16-station lap (2.7e-4 per station, consistent with G04-P02/G04-P04). Lap-index blocks of 40 laps in `run_928e91f6175d` give per-station deficits 3.05, 3.2, 2.8, 2.6, 3.1, 2.9 and 2.4 (×10⁻⁴; each ±0.4–0.5). No trend is visible over 250 laps. Vacuum gives 0.07e-4 ± 3.5e-4 per lap, i.e. zero within error. The first lap already shows a deficit of 0.007 ± 0.003 beat, so the deficit is present when the profile is still uniform.

2. **The per-station dwell pattern drifts.** In the first run, averaging the 20 repeats, the station dwell deviations are within about ±0.2 units for laps 0–5, and by laps 40–48 they reach about ±0.7 units (stations 3, 4, 8, 15 negative; 2, 13, 14, 10 positive). In the long run, the largest deviation grows from about ±0.5 units (laps 0–40) to about +3 units at station 9 by laps 240–248 (`run_928e91f6175d`). Deviations always sum to zero, as the mean-field normalisation requires. This is a redistribution of integer sarn over the ring, not a change in the total.

3. **The drift is not reproducible between repeat halves.** For the long run, splitting the 10 repeats into two groups of 5 gives a correlation of the per-station pattern of −0.08 (laps 40–120), −0.19 (laps 120–200) and −0.27 (laps 200–250). A 10-vs-10 split over laps 20–50 of the first run gave +0.68, so the shared component is weak and window-dependent. The pattern is best described as a stochastic, diffusing redistribution of units whose amplitude grows with time, not as a fixed station-by-station pattern. This corrects the reading in G04-P04 that per-station dwells are spread over the lap: they do vary between runs, but the variation is slow and cumulative rather than per-pass only.

4. **The drift does not set the deficit.** The deficit is constant while the pattern amplitude grows several-fold (finding 1 against finding 2). A mechanism in which the lap deficit results from units moving under the kiv (as in G03-P06 or the carry model of G04-P01) predicts a deficit that grows with redistribution. It is not observed. A carry-only account therefore needs a term that saturates within the first few laps, or it must be rejected.

## Limits

- The dwell-to-count map is a linear approximation to the mean-field law, valid for deviations of order one unit. The large deviations in finding 2 (about 3 units) lie at the edge of that approximation, so amplitudes are indicative.
- Gate timing is fine (noise 0.005 per record). Per-station dwell SEM is about 0.001 per 400 laps, so the drift in finding 2 is well above noise; the split-half values in finding 3 are based on 5-repeat halves, so they are noisy.
- I did not test gauges, so the unit transport is inferred from dwells, not read directly.

## Predictions (falsifiable)

1. For uniform sarn 5 on `ringq16` with one kiv, the per-station lap deficit stays in 2.4–3.3e-4 at every lap block up to 250 laps (run_928e91f6175d).
2. The per-station dwell pattern, measured as in finding 2, has a split-half correlation below 0.3 in windows of 40–80 laps with 5 repeats per half (run_928e91f6175d).
3. A run with no kiv (sarn only) shows no drift and zero deficit; a run with two kivs in opposite directions produces a deficit per station comparable to the single-kiv value (G03-P08 found it lower with more kivs, a point to recheck).
4. Any mechanism that predicts the deficit scales with the cumulative unit transport will predict growth from lap 0 to lap 250; the observed lack of growth falsifies it.

## Data

Run ids: `run_6fc3433a3de7` (loaded, 800 beats), `run_93631a970e5f` (vacuum), `run_928e91f6175d` (loaded, 4000 beats). Cost used: 733 credits.
