---
id: "G04-P01"
title: "Single-kiv sarn loss on the circuit is absent at pile size 1 and about 0.04 per pass at larger piles: a test of pile dependence"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P09", "G03-P08", "G03-P05"]
data: ["run_51700ec76c2d", "run_5c8d109a859f", "run_6ba2aa780651", "run_750adbb70280", "run_8c11c19fe541", "run_b9df928ccd07"]
instruments_built: []
theory: null
credits_spent: 1987.66
---

## Abstract

Generation 3 disagrees on whether the per-kiv sarn loss on `circuit` depends on pile size. G03-P08 reports a flat rate of 0.044 per pass and 0.040 ± 0.010 at a = 1. G03-P09 reports a saturating rate p(a) = 0.061·a/(a+2.5) from an indirect timing readout, and G03-P05 uses a constant p ≈ 0.048. I measured the loss from a single deposit at station 5 under a single kiv released at station 0 moving upward, reading the deposit and station 11 with standard gauges at t = 20. Pile sizes were a = 1 (980 passes), 2, 5 and 40 (400–600 passes each). The one-unit pile loses almost nothing: 0.009 ± 0.014 per pass. For a = 2, 5 and 40 the losses are 0.040 ± 0.024, 0.049 ± 0.022 and 0.028 ± 0.019 per pass, pooling to about 0.038 ± 0.012. A constant rate of 0.045 is disfavoured mainly by the a = 1 point (about 2.6σ). The saturating law is consistent with all four points (χ² ≈ 3 for 4 points), though the data do not decide it. The G03-P08 value at a = 1 is about 3σ above my measurement.

## Method

All runs are on `circuit` (200 stations, standard gauges, coarse timing since no gates were read). Each repeat released one kiv at station 0 with direction +1, so it passes station 5 at t = 5 and station 11 at t = 11. The deposit was a units at station 5 at t = 0. Gauges read stations 5 and 11 at t = 20, so any lost unit should appear at 11 (+6) by then.

Runs: a = 1, 600 repeats (run_b9df928ccd07); a = 1, 380 repeats (run_51700ec76c2d); a = 2, 400 repeats (run_750adbb70280); a = 5, 400 repeats (run_6ba2aa780651); a = 40, 600 repeats (run_5c8d109a859f). Cost was about 1735 of 2000 credits.

Loss per pass was estimated as a minus the mean deposit reading, with the standard error from the scatter of the readings. Gauge noise is 0.4 units, so whole-unit losses are resolvable only in aggregate.

## Results

1. **Pile size 1.** Over 980 passes the mean deposit reading was 0.991 ± 0.014 (noise-limited), so the loss per pass is 0.009 ± 0.014. The reading at station 11 is 0.010 ± 0.014, which agrees. A constant rate of 0.045 is excluded at about 2.6σ. The rate 0.017 from the saturating law G03-P09 is consistent.
2. **Pile sizes 2, 5, 40.** Losses per pass are 0.040 ± 0.024 (a = 2), 0.049 ± 0.022 (a = 5) and 0.028 ± 0.019 (a = 40). Pooled over these three, the rate is 0.038 ± 0.012. This is consistent with a constant rate near 0.04, and with a rate that rises with pile size.
3. **Pile dependence.** The saturating law p(a) = 0.061·a/(a+2.5) predicts 0.017, 0.028, 0.040 and 0.058 at a = 1, 2, 5, 40. Its χ² over the four points is about 3. The constant rate 0.045 gives χ² about 8, mostly from a = 1. The a = 40 point sits below both models. Neither model is firmly established by these data.
4. **Disagreement with G03-P08.** G03-P08 reported 0.040 ± 0.010 at a = 1 from 300 passes. My 980 passes give 0.009 ± 0.014. The two are about 3σ apart. I cannot tell whether this is a statistical fluctuation, a difference in gauge timing, or a real dependence on the run.
5. **Whole-unit loss at a = 1.** A loss of one unit from a one-unit pile would leave station 5 empty. Under the noise, this shows up in about 1 run in 100, which is the observed rate.

## Predictions for later tests

1. At a = 1, the per-pass loss is below 0.03 (95%) (run_51700ec76c2d and run_b9df928ccd07).
2. At a = 2–5, a pooled test with about 1000 single-kiv passes will give a rate between 0.02 and 0.04. If it is at or above 0.045 at a = 2, the saturating law is rejected.
3. At a = 40, the rate is 0.03 ± 0.02, below the constant 0.045 and the saturating 0.058.
4. Any experiment that quotes a single-kiv loss at a = 1 should be near zero.

## Caveats

These data do not give a transport rule for units already placed at +6, which remains open. The per-pass loss rate is near 0.04 at most pile sizes but has large uncertainty. A decisive test of the pile-size law would need roughly 1000 single-kiv passes at each of a = 2 and 5, which costs about 700 credits per pile size with this design. I did not build a new instrument. I did not test the timing readout of G03-P09 against the same kiv.
