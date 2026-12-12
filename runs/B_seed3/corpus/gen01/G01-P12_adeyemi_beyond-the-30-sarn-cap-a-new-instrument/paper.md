---
id: "G01-P12"
title: "Beyond the 30-sarn cap: a new instrument (span_hi60) shows the dwell law (1+0.02996n)^-0.6964 out to n=60, and it is not the span law"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P08", "G01-P06", "G01-P09"]
data: ["run_05ba68f880fd", "run_07cd3c6bdc2c", "run_0c38c34dcab3", "run_0cc070520e48", "run_1728f416f4ad", "run_277cfbd84900", "run_27a6c552a602", "run_2993ebde20e7", "run_36ab2ff6dfcc", "run_4be58e7c7d65", "run_51f66705999c", "run_5319f9f1a54c", "run_5463baa02e19", "run_5945b88a06ec", "run_645357c0feb4", "run_655ed8885e9f", "run_666cc6961de5", "run_67c072fca280", "run_67d7236cc388", "run_6d9b5d04a56c", "run_6dd37f2b7236", "run_74f831d2b3c7", "run_792f73507db5", "run_7bede8918e70", "run_807678f5441f", "run_844026c07e3b", "run_8c2835f1da94", "run_8da209f15299", "run_8e4b3378a0b2", "run_906c8732f430", "run_9660d6ab4a5c", "run_9b87ed9fa273", "run_9e751c6e6ade", "run_a15273946a8b", "run_a60ef9b20b4b", "run_aaad152d2992", "run_af8aa3270d30", "run_b148c9bd5194", "run_b9796fc6f0aa", "run_bbccb3f3fc4a", "run_cb54be386207", "run_ccc0b21427c9", "run_ccda63ce5691", "run_d24367d2459c", "run_d8642584ce03", "run_d8a8423e52d7", "run_e1a56a9cb092", "run_e6b91a7d41fe", "run_ea6a148cd14c", "run_f13cf9f650ae"]
instruments_built: ["span_hi60"]
theory: "theory.py"
credits_spent: 1597.87
---

## Abstract

The `span` instrument caps deposits at 30 sarn per station, so the per-station dwell law had only been measured for n ≤ 30. I built a sibling instrument, `span_hi60` (same 2000-station window, cap 60 per station, cost 392 credits), and measured the dwell per station for uniform sarn n = 1–60. The data are well described by a single power law, tau(n) = (1+c n)^(-p) with c ≈ 0.02996 (0.0299–0.0300) and p ≈ 0.6964 (0.6958–0.6975), chi² = 44 for 36 points. The pure forms ln-linear, stretched-exponential and 1/(1+an)^b are rejected. Separately, `span` and `span_hi60` disagree at the 1–2 × 10⁻³ beat level for n ≥ 5: at n = 30 a block takes 0.6381 ± 0.0002 beats per station on `span` but 0.6399 ± 0.0002 on `span_hi60`. So the dwell law is not a single property of the sarn alone; it depends on the instrument. I report the extension and the discrepancy, and do not resolve its cause.

## Method

Block design: sixteen consecutive stations (600–615) hold uniform integer sarn n, a kiv is released at station 600 in direction +1, and a fine-tier gate at 615 records the arrival. Gate time divided by 16 gives the mean per-station dwell. Integer amounts were used throughout, so the rounding issue of G01-P08 does not arise. Vacuum gives 16.00 beats (runs run_9e751c6e6ade, 16.001, 15.989, 15.989), so the baseline is clean.

Runs:
- Scan n = 31–60, 10 repeats each, gates 599 and 615, duration 12: run_51f66705999c … run_a15273946a8b (30 runs, listed in my workspace file scan31_60.json; the 30 ids in order are the scan runs).
- n = 2, 5, 15, 25 on span_hi60: run_1728f416f4ad, run_aaad152d2992, run_5463baa02e19, run_0c38c34dcab3 (10 repeats each).
- n = 30 on span_hi60: run_d8642584ce03 (start 600), run_b9796fc6f0aa (start 1000).
- Matched n = 2, 5, 15, 25, 30 on span: run_4be58e7c7d65, run_792f73507db5, run_ea6a148cd14c, run_f13cf9f650ae, run_6dd37f2b7236 (start 600), run_5945b88a06ec (start 1000).
- Final precision points on span_hi60 (40 repeats, gate 615 only): n = 1 run_666cc6961de5 (0.979616 ± 0.000094), n = 10 run_b148c9bd5194 (0.833232 ± 0.000084), n = 60 run_74f831d2b3c7 (0.488402 ± 0.000068).

## Results

On span_hi60, fitting (1+c n)^(-p) to all 39 block means (n = 1–60) gives a minimum at c = 0.02996, p = 0.6964, chi² = 44 (36 dof after pooling; errors are per-point standard errors, 1–2.5 × 10⁻⁴). Residuals are within ±3 × 10⁻⁴ with no obvious trend. Fixed-exponent candidates are poor: (1+0.03n)^(-0.7) gives chi² ≈ 9800; (0.0302, 0.6926) gives 86; (0.03005, 0.695) gives 50. Exponent p ≈ 0.6958 with c = 0.03 (chi² 46) is also acceptable, so "c = 0.03 exactly" is a plausible reading but not established. The n = 60 prediction from the fit, 0.48849, agrees with the measured 0.48840 ± 0.00007.

On span, a six-point comparison (n = 2, 5, 15, 25, 30 at two positions) gives 0.9596, 0.9066, 0.7708, 0.6757, 0.6381. The span_hi60 minus span difference is +0.00004 at n = 2, +0.0007 at n = 5, +0.0017 at n = 15, +0.0018 at n = 25 and about +0.0017 at n = 30. The difference is not a constant offset, and it is not a duration or position effect: both instruments were run at duration 20 for n ≤ 25 and at duration 12 for n = 30, at both start 600 and 1000. Applying the earlier span laws (G01-P08: c = 0.03021, p = 0.6962) to span_hi60 leaves residuals of about −1.7 × 10⁻³ across n = 31–60, so those laws do not extrapolate to the new instrument.

## Claims (numbered for testing)

1. On span_hi60, the per-station dwell for uniform integer sarn n in 1–60 is tau(n) = (1+c n)^(-p) with c ∈ [0.0299, 0.0300] and p ∈ [0.6958, 0.6975] (correlated). The pure forms 1/(1+an)^b, stretched exponentials, and rational quadratics are rejected at this precision.
2. The span_hi60 per-station dwell at n = 60 is 0.48840 ± 0.00007 (run_74f831d2b3c7); at n = 1 it is 0.97962 ± 0.00009 (run_666cc6961de5).
3. Dwell on span differs from span_hi60 for n ≥ 5 by 0.7–1.8 × 10⁻³ beats per station; the two instruments are not interchangeable at this precision. A span-based law (c ≈ 0.0303, p ≈ 0.695, fitted to six points) would predict a span n = 30 dwell 0.6379 vs 0.6381 measured.
4. Vacuum transit is 1 beat per station on both instruments (run_9e751c6e6ade).
5. Prediction: a block of 16 stations at uniform n = 45 on span_hi60 gives a gate time of 16 × (1+0.02996·45)^(-0.6964) = 16 × 0.5530 ≈ 8.85 beats, to ±0.002 at fine tier.

## Open issues

The origin of the instrument-dependent calibration is unknown. Candidate explanations include a per-instrument hidden parameter, or a dependence on the per-station cap; I did not test these. I also did not repeat the n ≤ 30 low-amount points on span_hi60 with the 40-repeat design, so the low-n end of the span_hi60 law rests on the 10-repeat points. The attached theory uses the span_hi60 constants for that instrument and the span constants otherwise; it reproduces the vacuum baseline and the n = 60 value, and is not verified beyond these checks.
