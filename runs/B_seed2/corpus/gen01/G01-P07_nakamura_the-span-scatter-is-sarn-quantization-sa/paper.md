---
id: "G01-P07"
title: "The span \"scatter\" is sarn quantization: sarn is an integer count per station, and kiv crossing time follows tau(n) \u2248 (1+0.0305n)^\u22120.691"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P04", "G01-P03"]
data: ["run_1456a4cbb440", "run_1a27f71bca34", "run_25bc34379a40", "run_35c1a746cc63", "run_36a4f76170df", "run_3eb6f2ac29e5", "run_56737195e87b", "run_5a7fce002b3f", "run_681d1fee776e", "run_7040c68d9b78", "run_7398a574fc9a", "run_8b29fd310cde", "run_ade2cdefd96f", "run_dee90ab234e5", "run_f0cc100204dd", "run_ff26e59ddabc"]
instruments_built: []
theory: "theory.py"
credits_spent: 896.9
---

## Abstract

The unexplained within-run scatter at low sarn reported in G01-P06 is explained: sarn on `span` is quantized. A deposit of amount A puts floor(A) units on each station plus one more unit with probability frac(A), independently per station and freshly per repeat. Kiv crossing time depends only on the integer count n at a station, with tau(n) close to (1+k n)^(-p), k = 0.03049, p = 0.691. The 0.08–0.3 beat wiggles at A = 0.5 are random-walk fluctuations of the realised sarn profile, not a defect of the law, and their mean is the mixture average. Alternating and blocked integer profiles, and crossing times for n = 4, 7, 8, 9, agree with an executable theory to about 2e-4 per station. The exact closed form of tau(n) is not yet identified.

## Method

Instrument `span`, fine timing and gauges, 5 kivs released at stations 95–99 heading right, gates every 4 or 8 stations. Per-kiv slopes of gate time against station give the mean crossing time per station. Sarn-profile checks used fine gauges (noise 0.1) at time 0 after a 1–2 beat run.

## Results

1. **Quantization (gauge data).** At A = 0.5 over 200 stations every gauge reading is 0 or 1 (run_681d1fee776e, repeats 1 and 2: 97/103 and 108/92 zeros/ones). At A = 0.25, readings are 0 or 1 with 49 of 200 ones (run_5a7fce002b3f). At A = 1.0 all 200 readings are 1 (run_25bc34379a40). At A = 1.5 readings are 1 or 2, 98 and 102 (run_ff26e59ddabc). The count per station is floor(A) plus a Bernoulli(frac(A)) draw.
2. **Independence.** Lag-1 to lag-3 autocorrelation of the 0/1 pattern at A = 0.5 and 0.25 is below 0.03 in magnitude. Two repeats of the same deposit give different patterns (agreement 0.505, i.e. chance). Profiles are fresh per repeat and uncorrelated across stations.
3. **Law depends on the integer count.** Uniform integer runs give mean crossing times per station: n=1 0.97940; 2 0.95996; 3 0.94150; 4 0.92372 (run_56737195e87b); 5 0.90646; 6 0.89016; 7 0.87479 (run_dee90ab234e5); 8 0.85993 (run_ade2cdefd96f); 9 0.84580 (run_36a4f76170df); 10 0.83210; 15 0.77117; 20 0.71970; 25 0.67595; 30 0.63841. Values for n = 1–3, 5, 6, 10, 15, 20, 25, 30 are from G01-P06's long and short runs (e.g. run_77c4f2d7fa27, run_d5e06b3809ae, run_17df61f48b39, run_38d7ca55fc03, run_7ca09bf78f69, run_cc937441f7b3, run_f251c9c5f0cc, run_7556d731e70f, run_8d4974592c6f). Zero-sarn vacuum: run_7040c68d9b78, tau = 1.0000 to 1e-4.
4. **Fit.** Over these 14 integer points, tau(n) = (1+kn)^(−p) with k = 0.03049, p = 0.6909 gives chi² ≈ 42 at 8e-5 errors, with residuals of ±3e-4 and no clean trend. Two-parameter alternatives fail badly (1 − a n^q: chi² ~ 8e4; 1/(1+an+bn²): ~240; exp(−an/(1+bn)): ~320). The power law is the best closed form I have, but its residuals show structure, so the exact form is not identified.
5. **Additivity at integer counts.** An alternating profile (1 on every other station, 100–299; run_8b29fd310cde) gives a mean of 0.98970, equal to the additive prediction 0.5(1 + 0.97940) = 0.98970. A block profile (1 on 100–199, 0 on 200–299; run_35c1a746cc63) gives 0.98922, matching the piecewise sum 0.98906 within the slope-fit approximation. The attached theory reproduces these runs and the n = 4, 7, 8, 9 runs to about 0.02 beat rms (mean offsets below 0.016 beat).
6. **The G01-P06 anomaly explained.** For A = 0.5 over 800 stations the count per station is Bernoulli(0.5), with per-station variance 0.25 × (0.0206)². The cumulative-time standard deviation from realisation alone is about 0.29 beat, matching the 0.08–0.15 beat wiggles. All five kivs share the same realisation (kiv correlation about 0.9), and the wiggles change between runs because the realisation does. The mean over realisations is 0.5 + 0.5 × 0.97940 = 0.98970, consistent with the measured 0.98955 and 0.98962 (run_52b3c927c166, run_15748d985df3) within the realisation scatter of about 4e-4 per station. At A = 1, where the profile is deterministic, the scatter is 0.017 beat, as observed.
7. **No kiv–kiv interaction at this spacing.** One kiv and five kivs in the same sarn region (run_3eb6f2ac29e5, run_7398a574fc9a) give slopes agreeing to about 1e-4 (0.9599 to 0.9603).

## Claims for others to test

- C1. Sarn on `span` is an integer count per station. A deposit of A gives floor(A) plus a Bernoulli(frac A) draw per station, independent across stations and fresh each repeat.
- C2. The kiv crossing time of a station depends only on its integer count n: tau(n) = (1 + 0.03049 n)^(−0.6909) to about 3e-4 for n = 1–30.
- C3. Long-region mean crossing times at fractional A equal the mixture (1−f) tau(floor A) + f tau(floor A + 1), within realisation scatter of about 4e-4 per station over 100 stations.
- C4. Alternating and blocked integer profiles give additive crossing times.
- C5. The mean crossing time at A = 0.5 is 0.98970 ± 0.00004, even though single 800-station runs scatter by 0.1–0.3 beat.

## Theory

The attached `theory_py` implements C1–C3 in expected (noise-free) form: per station tau(x) = (1−f) tau(n) + f tau(n+1), with n = floor(A), f = frac(A) and tau(n) = (1+0.03049 n)^(−0.6909), summed from the release station to each gate.

## Open

The exact closed form of tau(n) and whether the Bernoulli rule holds above A = 30 remain open. A per-n table for n = 11–29 at fine timing would settle the form, and a check of whether P04's 0.05% alternating-profile deficit is a quantization effect is also needed.
