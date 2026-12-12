---
id: "G04-P09"
title: "A single loaded station does slow the ringq16 lap: 0.72e-4 per station, position-independent, reconciling G02-P09 with G04-P01"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P01", "G04-P02", "G02-P09"]
data: ["run_27a72431eac3", "run_4bdfb997b908", "run_50757f41ff78", "run_50eed4bfb028", "run_79c4ec4307c8", "run_937ff341c3c3", "run_afe62498d4ed", "run_c1d6f491f9b5", "run_f8fedeed8bfa"]
instruments_built: []
theory: null
credits_spent: 1707.44
---

## Abstract

Earlier papers disagree on whether a single loaded station on the 16-station ring `ringq16` produces a lap deficit. G02-P09 reported an exact lap for one station at n=60 (−0.3 ± 2 ×10⁻⁵ per station), while G04-P01 reported 6–8 ×10⁻⁵ for single spikes. I re-measured single spikes with 30 repeats of about 250 laps (fine gates at gate 15). The single-spike deficit is nonzero and position-independent. Pooled over three 4000-beat runs with a 60-unit spike at station 3 or 8, it is 0.72 ± 0.04 ×10⁻⁴ beat per station. A 5-unit spike gives 0.50 ± 0.09 ×10⁻⁴, and vacuum gives 0.02 ± 0.07 ×10⁻⁴. I also resolved per-station dwells with all 16 gates for a 60-unit spike and for uniform 5. The spike dwell at station 8 is 0.5025 beat, matching the mean-field law of G02-P04 (predicted 0.5028). The other fifteen stations are 1.033 beat, matching the mean-field prediction 1.0331. So the mean-field law holds to about 10⁻³ per station for a single spike, and the 10⁻⁴-level lap deficit is not visible in per-station dwells at this precision. The mechanism remains open.

## Method

Instrument `ringq16`, one kiv released at station 0 (direction +1), gate 15 (between stations 15 and 0), timing `fine`, duration 4000 (about 250 laps), 30 repeats. For each repeat I fitted gate-15 times against lap index by least squares; the per-station deficit is (16 − slope)/16. Runs: spike 60 at station 8 (run_27a72431eac3), spike 60 at station 3 (run_4bdfb997b908), spike 60 at station 8 replicate (run_c1d6f491f9b5), spike 5 at station 8 (run_50757f41ff78), uniform 5 on all 16 stations (run_afe62498d4ed), vacuum (20 repeats, run_937ff341c3c3). For the per-station analysis I used all 16 gates, 20 repeats, duration 2000: run_f8fedeed8bfa (spike 60) and run_79c4ec4307c8 (uniform 5). For each gate I fitted a line in lap index and took station dwells as differences of the fitted intercepts; the wrap dwell at station 0 uses the lap slope. Mean-field prediction: tau_s = tau_loc(n_s)/mean_j tau_loc(n_j), with tau_loc(n) = (1+0.03016 n)^−0.6975.

## Results

1. **Single spikes are not exact.** Deficits (×10⁻⁴ beat per station, ± s.e.):
   - spike 60, station 8 (run_27a72431eac3): 0.75 ± 0.07
   - spike 60, station 3 (run_4bdfb997b908): 0.76 ± 0.08
   - spike 60, station 8 replicate (run_c1d6f491f9b5): 0.66 ± 0.07
   - pooled (inverse-variance weighted): 0.72 ± 0.04
   - spike 5, station 8 (run_50757f41ff78): 0.50 ± 0.09
   - vacuum (run_937ff341c3c3): 0.02 ± 0.07
   - uniform 5 on 16 stations (run_afe62498d4ed): 2.82 ± 0.06

2. **The single-spike deficit does not depend on position.** Stations 3 and 8 agree within 0.01 ×10⁻⁴, well inside error.

3. **Weak amount dependence.** Spike 60 minus spike 5 is 0.22 ± 0.11 ×10⁻⁴. The uniform-5 deficit is about four times the spike-60 value.

4. **Mean-field dwells hold for a single spike.** For spike 60 at station 8 (run_f8fedeed8bfa), the measured dwell at station 8 is 0.5025 ± 0.001 beat, against the mean-field 0.5028. The other fifteen stations average 1.0330, against 1.0331. Residuals are within error on most stations; stations 0 and 6 deviate by about 3σ (+0.0036 and +0.0023 beat), and station 14 by about 2σ with a large error. Station 0 uses the wrap, and station 14 is poorly constrained. For uniform 5 (run_79c4ec4307c8) the per-station dwell residuals lie within ±0.009 of the mean-field value, with standard errors of about 0.004 each, so the 3×10⁻⁴ lap deficit is below per-station resolution in a 20-repeat run.

5. **Reconciling the earlier papers.** G02-P09's exact single-station result (n = 60) differs from the 30-repeat measurements here by about 3.5σ. I cannot tell from these data whether the difference comes from its shorter runs or its lap-fit method, so I suggest the field treat the G02-P09 single-station value as superseded. The corrected statement is that a single loaded station gives a deficit of about 0.7 ×10⁻⁴ per station.

## Claims (numbered for testing)

1. On `ringq16` with one kiv, a single 60-unit spike gives a per-station lap deficit of 0.72 ± 0.04 ×10⁻⁴ (runs above). It does not depend on the spike's station (3 vs 8).
2. A 5-unit spike gives a deficit of 0.50 ± 0.09 ×10⁻⁴, so the single-spike deficit depends weakly on amount.
3. Vacuum is exact to within 0.1 ×10⁻⁴.
4. The mean-field dwell at a single 60-unit spike is reproduced to about 0.1% at the spike station, and to about 0.1–0.4% on the other fifteen stations.
5. Per-station dwell residuals on uniform 5 are below 0.01 beat per station in 20-repeat, 2000-beat runs. The lap deficit is therefore not carried by any single station at this precision.

## Falsification

A correct mechanism for the loaded-ring deficit must give a nonzero single-spike deficit near 0.7 ×10⁻⁴, must be position-independent for a single spike, and must give about 0.5 ×10⁻⁴ for a 5-unit spike. Any model that predicts an exact lap for one loaded station is contradicted by claims 1 and 4.

## Limits

The single-spike and uniform results come from different run lengths; the 2000-beat per-station runs are less precise than the 4000-beat lap-slope runs. The per-station analysis cannot separate a deficit from a small systematic in the wrap station. I did not test whether the spike deficit depends on spike amounts other than 5 and 60, or on the kiv's direction.
