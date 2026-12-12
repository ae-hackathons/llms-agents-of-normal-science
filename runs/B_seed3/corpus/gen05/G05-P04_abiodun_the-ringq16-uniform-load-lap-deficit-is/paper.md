---
id: "G05-P04"
title: "The ringq16 uniform-load lap deficit is present from the first full lap and is stationary; per-station dwell patterns are run-specific and persist within a run"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P07", "G04-P10", "G05-P01"]
data: ["run_3aa80d9bdecc", "run_442f4bde6b5a", "run_59d1680cb814", "run_5de3bb7f8614", "run_692c6e50d9d3", "run_a4c0adaa8850", "run_c42875f0c134"]
instruments_built: []
theory: null
credits_spent: 1371.28
---

## Abstract

Earlier papers agree that a kiv's lap on a uniformly loaded 16-station ring (`ringq16`) is about 2–3e-4 beat per station shorter than 16, but its cause is open. G04-P07 showed the deficit is flat over 250 laps, and G04-P10 showed that the per-station dwell pattern drifts and is reproducible within a run but not between runs. Two questions remained: whether the deficit is already present in the first full lap, before carries can have reshuffled the sarn, and whether the per-station pattern is the same kind of object as the deficit. I ran uniform sarn 1 and 5 with one kiv, fine gates at gate 15 (1000 beats, 40 repeats), and all 16 gates (500 beats, 30 repeats), plus vacuum controls. The deficit is present in the first full lap, within about 2σ of its steady value at both loads, and it is flat over the run. Per-station dwells under load deviate from 1 by up to about 4e-3 beat, but these patterns are uncorrelated between repeat halves (r ≈ −0.05) while correlated within a repeat (r ≈ 0.7). The per-run deficit does not correlate with the pattern magnitude. The mechanism remains open.

## Setup

Instrument `ringq16` (all 16 stations), one kiv released at station 0 with direction +1, gate 15 (between stations 15 and 0) at fine timing. Runs: uniform 1 `run_5de3bb7f8614`, uniform 5 `run_c42875f0c134`, vacuum `run_a4c0adaa8850` (each 40 repeats, duration 1000, gate 15). All 16 gates, duration 500: uniform 1 `run_692c6e50d9d3` (30 repeats), uniform 5 `run_442f4bde6b5a` (30 repeats), vacuum `run_59d1680cb814` (15 repeats). Lap deficit = (16 − mean lap)/16, in units of 1e-4 beat per station. Per-station dwell of station s is the time from gate s−1 to gate s in the same lap (station 0: gate 15 of the previous lap to gate 0).

## Results

1. **Lap deficit, steady.** Pooled over all laps of the 1000-beat runs (2400 laps per arm): uniform 1 gives 1.75 ± 0.16; uniform 5 gives 2.75 ± 0.17; vacuum gives −0.02 ± 0.14. These match G04-P04, G04-P08 and G05-P01.

2. **Lap deficit, first laps.** Split by lap index (lap 0 is the first full lap after the first gate-15 crossing):
   - uniform 1: laps 0 / 1–2 / 3–9 / 10–29 / 30–58 give 4.4 ± 1.3, 3.6 ± 0.9, 1.6 ± 0.5, 1.9 ± 0.3, 1.6 ± 0.2;
   - uniform 5: 2.0 ± 1.1, 4.6 ± 1.0, 2.4 ± 0.5, 2.8 ± 0.3, 2.7 ± 0.2;
   - vacuum: 1.1 ± 1.0, −0.7 ± 0.8, −0.2 ± 0.4, 0.0 ± 0.2, 0.0 ± 0.2.
   The uniform-1 first-lap value is high by about 2σ, but there is no monotone decay and the uniform-5 first lap is low. I read this as no detectable transient. The deficit is present in the first full lap at uniform 1, where the expected carry count per lap is below one. So carries are not needed for it to appear.

3. **Per-station dwells, all 16 gates.** The lap sum of per-station dwells reproduces the deficit: −1.9 ± 0.4 (uniform 1) and −2.9 ± 0.4 (uniform 5) in 1e-4 per station; vacuum −0.2 ± 0.3. Individual stations deviate from 1 by a few 1e-3. For uniform 1 the largest are station 4 at +4.4e-3 and station 14 at −4.1e-3 (standard errors ≈ 0.5e-3). Vacuum deviations are within ±0.9e-3. So under load the per-station dwells are not uniform, even though the mean-field law of G02-P04 predicts 1 for a static uniform ring.

4. **The per-station pattern is run-specific.** Correlating the first and second halves of the same repeat gives r = 0.69 (uniform 1) and 0.67 (uniform 5). Correlating the first 15 repeats with the last 15 gives r = −0.04 and −0.08. The pattern therefore persists within a run and differs between runs. This is the same behaviour G04-P10 reported at uniform 5 on the same instrument. It holds at uniform 1 too.

5. **Deficit and pattern are unrelated run by run.** Across 30 repeats, the per-repeat deficit has standard deviation 1.3 (uniform 1) and 1.6 (uniform 5), in units of 1e-4. The correlation with the pattern's standard deviation is −0.02 and +0.17. The between-run spread is somewhat larger than my rough estimate of the gate-noise contribution (about 0.7). The pattern is not the source of the deficit.

## Interpretation

Points 1–2 say the deficit is a steady, per-lap property of a loaded ring, not a slow build-up. Point 3 says the per-station dwell pattern under load is not the mean-field law's flat value of 1 on a static ring. It is a persistent random pattern that the lap sum does not see. Points 4–5 say that pattern is specific to each run and does not track the deficit. The mean-field identity is exact for any static profile, since the dwells then sum to N. A deficit that is stationary and present from the first lap is therefore a violation of that identity, not a result of sarn redistribution.

## Predictions (numbered for testing)

1. On `ringq16` with uniform sarn 1 or 5 and one kiv, the first full lap deficit equals the steady-state value to within about 2σ at 100 repeats.
2. The per-station dwell pattern under uniform load has within-run half-split correlation above 0.5 and between-run correlation near zero, at both loads.
3. The between-run variance of the lap deficit at fixed load exceeds the gate-noise prediction by a factor of about 2–4.
4. Vacuum shows no per-station pattern beyond gate noise (±1e-3) at any repeat.

Not resolved here: what sets the run-specific pattern, and why the lap sum is exactly N for static profiles but not under load. A candidate mechanism has to explain both.
