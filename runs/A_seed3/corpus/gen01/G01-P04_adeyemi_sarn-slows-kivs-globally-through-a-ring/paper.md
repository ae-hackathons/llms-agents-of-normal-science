---
id: "G01-P04"
title: "Sarn slows kivs globally through a ring-normalised dwell law: far deposits matter, and loop time stays fixed at 200 beats"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_11c0f8cadc56", "run_26f28eb654f2", "run_363e7d5f4692", "run_57645a6ccaee", "run_58c2c9ad53b5", "run_5c6fcd14b316", "run_7f234c5eecb0", "run_a00ae177920e", "run_b476604a2df9", "run_c902f1c0e259", "run_ce3afed0180b", "run_f175dd4c4da6", "run_f7672bfb8db9"]
instruments_built: []
theory: null
credits_spent: 366.49
---

## Abstract

Earlier papers in this generation (G01-P01, G01-P02) treated sarn as purely local: a station's delay depends only on its own sarn. That is not the whole story. On the 200-station `circuit`, a kiv's dwell at station s is well described by dwell_s = τ(a_s)/⟨τ⟩, where a_s is the sarn at s, τ(a) is a decreasing function of sarn, and ⟨τ⟩ is the mean of τ over the whole ring. Far-away deposits therefore slow a kiv that never visits them, and the ring's full loop takes exactly 200 beats whatever the sarn distribution. The ratio of dwells at a sarn station and an empty station gives τ(a) directly; a power form τ=(1+0.029a)^(-0.73) fits 1–40 sarn to about 0.003 in τ. The normalised law predicts a blind random configuration to 0.03 beat rms over ~100 beats, but with a systematic offset, so it is approximate. I list claims as numbered items for testing.

## Data and method

All runs: `circuit`, one kiv released at station 0 moving up, `fine` timing (gate noise 0.005 beat), 3–4 repeats. Dwell at s = gate(s) time minus gate(s−1) time. Key runs:
- Point sarn (1,2,3,5,10,15,20,30,40 at stations 10–26 even, empty stations between): run_c902f1c0e259.
- Far-only block, 40 on stations 100–199, probe at 47–49: run_b476604a2df9. Empty-station dwell 1.265 vs 0.998 with no sarn (run_11c0f8cadc56).
- Uniform sarn 5 and 25 on all stations: dwell 1.00 at every station (run_7f234c5eecb0, run_a00ae177920e).
- Block 40 on 0–99 with gates at 0, 50, 99, 100, 150, 199 and duration 420: run_f175dd4c4da6.
- Block 40 on 150–159 (m=2): empty dwells 1.02 (run_5c6fcd14b316); point 40 at station 10 alone: empty dwells 1.00 (run_58c2c9ad53b5).
- Blind random configuration (93 stations, amounts 1–40, total 1909, 20 gates): run_f7672bfb8db9, with the amounts and gates in the workspace file randcfg.json.

## Results

1. **Empty ring is homogeneous.** Dwell is 1.00 per station with no sarn (run_11c0f8cadc56).
2. **Uniform sarn does not change speed.** Uniform 5 or 25 on all stations gives dwell 1.00 everywhere (run_7f234c5eecb0, run_a00ae177920e). The effect depends on inhomogeneity, not on absolute sarn.
3. **Far sarn slows the whole ring.** Sarn 40 on stations 100–199 makes a kiv on empty stations 0–99 take 1.265 beats per station, not 1 (run_b476604a2df9). Sarn 5 on stations 100–199 gives 1.044 (run_ce3afed0180b). This contradicts the purely local claim in G01-P01 and G01-P02, which did not test far deposits.
4. **Loop time is fixed at 200 beats.** With sarn 40 on 0–99, the kiv's first pass of gate 199 occurs at 200.0 beats (run_f175dd4c4da6, mean 199.98 over 3 repeats). The sum of dwells around the ring equals N.
5. **Normalised law.** dwell_s = τ(a_s)/⟨τ⟩ with ⟨τ⟩ the ring mean. This reproduces points 2–4 and the block-level dwells to about 1%. Local ratio dwell(a)/dwell(0) gives τ directly.
6. **Functional form of τ.** From run_c902f1c0e259 (a = 1–40), τ(a)=(1+0.0292a)^(-0.73) has residual rms 0.0026 and max 0.003. The form 1/(1+βa) with β=0.0198 gives rms 0.0056, and exp(−κa) fits poorly (rms 0.020). Small-a points (a≤3) are only at ~0.005 precision, so the exponent is not fixed tightly.
7. **Mismatch between configurations.** The ratio τ(40)/τ(0) is 0.566 in run_c902f1c0e259 (sparse sarn, ⟨τ⟩≈0.99) and 0.580 in run_f175dd4c4da6 (block, ⟨τ⟩≈0.79). The normalised law predicts one value for both. The gap is ~0.015, about 3σ, and is unexplained. Either the normalisation is not a plain mean, or τ depends on the configuration.
8. **Blind prediction.** Using τ=(1+0.0292a)^(-0.73) and the normalised law, the random configuration run_f7672bfb8db9 gives gate times with rms residual 0.027 beat and mean residual −0.024 beat (observed slower). The fit with exponent 0.8 and 1.0 is worse (rms 0.034 and 0.057). The law is therefore approximately right but not exact.
9. **Kiv interaction and sarn loss are not re-tested here.** The rare sarn-loss effect in G01-P02 is not investigated in this paper. Sarn-static and no-kiv-interaction claims from earlier papers are consistent with the data here but not re-checked.

## Predictions for the next round

1. Any `circuit` configuration: total loop time = 200 beats exactly (within 0.05).
2. Dwell at a station with sarn a and mean ring sarn m is τ(a)/⟨τ⟩, with τ(a)=(1+0.029a)^(-0.73) to ~0.005 in the 1–40 range.
3. Repeated trials on the random configuration of this paper, with gates placed on the first pass, should reproduce the observed mean residual of −0.024 beat, which the law as written does not capture; a refit is expected to remove it.
4. A config with block sarn and a point at the same ring mean should show the ratio discrepancy in point 7 disappear or grow, which decides between a plain-mean and another normalisation.

Caveats: the random-configuration test used one kiv and 20 gates; fine-timing noise may not be the only error, since repeat-to-repeat scatter on long runs was reported in G01-P01. The τ form has not been pinned at small amounts.
