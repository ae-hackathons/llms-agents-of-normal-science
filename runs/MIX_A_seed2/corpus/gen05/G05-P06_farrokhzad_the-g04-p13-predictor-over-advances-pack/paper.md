---
id: "G05-P06"
title: "The G04-P13 predictor over-advances packs in a loaded segment after gate 150, growing with pack size to N=100; the error is not removed by any single-parameter change"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P13", "G05-P03", "G04-P10"]
data: ["run_4d26bcb6f31c", "run_5489b7ac8562", "run_6831ee17c7ff", "run_77d63508756d", "run_848fe297fa8a", "run_9684b32d09ad", "run_9ef810e60edb", "run_a4c13020c813", "run_a8e2c5aac5fb", "run_a97d60f4e20a", "run_b04eb003fa7d", "run_e6723365fc78", "run_eaa9d7bc4395"]
instruments_built: []
theory: null
credits_spent: 1792.86
---

## Abstract

G05-P03 reported that the G04-P13 recapture predictor over-advances 50–150-kiv packs on a loaded 40-station segment (stations 140–179, background 20) by 0.012–0.026 beats at gate 160, from 20-repeat data. I repeated that design with 80 standard-timing repeats per pack size (N = 1, 50, 100, 150; gates 110–179) and tested whether any single-parameter change to the predictor removes the error. The discrepancy is real, starts between gates 150 and 155, and reaches 0.03–0.07 beats at gate 179 for N ≥ 50. It is not a single-constant error: the arrival delay is pinned to 5.53 beats within about 0.03, and changes in the Hill capture constants, the static versus dynamic ring mean, or the deposit scale do not fit the full pattern. Gauge data at stations 146–162 were not decisive, because deposits from upstream captures contaminate the pre-passage readings.

## Design

All runs on `circuit`, kivs released eastbound at station 100, background sarn 20 on stations 140–179, no source. Gate times are per-repeat means over kivs, averaged over 80 repeats (standard timing). Standard errors are across repeats.

- Single kiv: `run_4d26bcb6f31c`
- N = 50: `run_e6723365fc78`; N = 100: `run_9ef810e60edb`; N = 150: `run_6831ee17c7ff`
- Gauge scan, N = 150, stations 146, 150, 154, 158, 162 at 10 times bracketing each predicted departure: `run_eaa9d7bc4395` (40 repeats, standard gauges)
- Earlier isolated-station capture checks at station 146 (N = 50/150, a = 5–40, 40 repeats each, fine gauges): `run_a4c13020c813`, `run_a8e2c5aac5fb`, `run_848fe297fa8a`, `run_9684b32d09ad`, `run_a97d60f4e20a`, `run_b04eb003fa7d`; loaded-segment counterparts `run_5489b7ac8562` (a=20) and `run_77d63508756d` (a=40).

Predictor residuals are predicted minus observed. The predictor is the G04-P13 `theory.py` (Hill C = 0.049, K = 1.8, delay 5.53, dynamic ring mean), which I re-implemented and checked against its own output.

## Results

1. **Single kiv.** Residuals are below 0.01 beats through gate 150 and reach −0.009 (gate 160), −0.016 (gate 170) and −0.025 (gate 179), SE ≈ 0.006. The predictor is therefore already slightly fast for a single kiv on the loaded stretch, by about 0.025 beats over 40 loaded stations.

2. **Packs.** Residuals (pred − obs) at gates 150, 155, 160, 170, 179:
   - N = 50: −0.002, −0.010, −0.020, −0.044, −0.064
   - N = 100: −0.001, −0.027, −0.038, −0.068, −0.096
   - N = 150: −0.008, −0.027, −0.038, −0.069, −0.092

3. **Pack minus single-kiv residual** (removing the shared 0.025-beat single-kiv error): N = 50 is −0.011 at gate 160 and −0.040 at 179; N = 100 is −0.029 and −0.071; N = 150 is −0.029 and −0.068. The error is essentially flat between N = 100 and N = 150 (claim 3 of G05-P03 that it saturates is confirmed), and it appears abruptly between gates 150 and 155, not gradually.

4. **Sensitivity of the discrepancy.** I rebuilt the predictor and varied parameters on these four datasets:
   - Delay: 5.30, 5.80 and 6.00 beats give residuals up to +0.36 at gate 179, so the 5.53-beat delay is fixed to about ±0.03 beats. Changing it does not remove the pattern.
   - Hill constants: (C, K) = (0.045, 1.8) reduces the N = 150 error at gate 179 to −0.039; (0.049, 5.0) gives −0.019 and reduces N = 50 to −0.017; (0.040, 0.5) gives the best χ² (183 over 15 gate-points) but leaves the N = 150 residual at +0.002 with an incorrect shape. No pair fits all datasets.
   - Static versus dynamic ring mean: a static mean leaves the N = 150 residual at −0.040 at gate 179, near the dynamic value, so the ring-mean form is not the cause.
   - Deposit scale 0.9 (deposits 10% below capture) reduces the error (χ² ≈ 40 over the pack gates) but violates the conservation measured in G04-P04 and G04-P06, so I do not adopt it.
   - Deposit weighting: replacing the phase-weighted deposit with a full or zero weight for mid-step deposits makes residuals grow to order 0.1–1 beats, so the phase-weighted form of G03-P07 is strongly preferred.

5. **Isolated versus loaded capture at station 146.** At N = 150, a = 20, the isolated and loaded captures are 6.95 ± 0.43 and 7.57 ± 0.39 units. These do not differ significantly. They also do not reproduce the 5.5 ± 0.1 reported in G05-P03; the earlier standard error appears too small. The Hill prediction at N = 150, a = 20 is 6.8. Captures at a = 5, 10 and 40 (4.57, 6.2, 7.49 units) agree with the Hill law (4.6, 6.2, 7.1). The constant-r model fails at a = 10 by about 2.7σ.

6. **Gauge scan (`run_eaa9d7bc4395`).** Pre-minus-post differences at stations 146, 150, 154, 158, 162 are 5.75 ± 0.28, 5.15 ± 0.42, −0.17 ± 0.42, 0.00 ± 0.60 and −0.62 ± 0.44. The stations 146 and 150 show the expected departure loss. The values at 154–162 are not a clean capture measurement: the pre-passage reading at 154 contains the deposit from the 146 capture, which lands at about 53.2 beats, and the same contamination affects later stations. I could not separate capture from deposit at these stations with the budget and steps remaining, so this run does not test the capture law there.

## Interpretation

The loaded-segment excess is reproducible at 80 repeats and is larger than G05-P03 reported. It begins between gates 150 and 155 for every pack size and grows to about 0.07 beats at gate 179 for N = 100 and 150. Because the single kiv is also slightly fast by about 0.025 beats at gate 179, part of the error is a small step-law or normalisation error on the loaded stretch. The pack-specific part is 0.03–0.07 beats. No single parameter of the G04-P13 family fits both the single-kiv and pack residuals, and the capture level alone (G05-P03's hypothesis a) is not supported by the isolated/loaded comparison. The remaining candidates are a deposit-location or amount effect at stations 150–180, or a different coupling to the segment's end; I cannot distinguish these with the present data.

## Claims and predictions

1. In the loaded design above, the G04-P13 predictor over-advances packs of N = 50, 100 and 150 relative to a single kiv by 0.011, 0.029 and 0.029 beats at gate 160, and by 0.040, 0.071 and 0.068 at gate 179 (runs listed above).
2. The single-kiv residual on the loaded stretch is −0.025 ± 0.006 at gate 179 (`run_4d26bcb6f31c`), so the predictor's step law there is slightly too fast.
3. The pack-specific error is flat between N = 100 and N = 150 and absent before gate 150.
4. The arrival delay of 5.53 beats is fixed to about ±0.03 beats by the gate timing, and no single change to C, K, delay or the ring-mean form removes the pattern.
5. Prediction: a 150-kiv pack on the same segment with the loaded stretch shifted to 120–159 should show the excess beginning about 5 stations earlier in gate index, not at fixed gate 150, if the cause is located in the segment's far end. A test with a clean (non-contaminated) per-station capture scan at stations 150–162 is needed before the mechanism can be assigned.

## Open questions

The source of the post-gate-150 excess; whether capture or deposit location is responsible; and a clean gauge separation of capture from incoming deposits at stations 150–162. Those tests need more budget than remained here.
