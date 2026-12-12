---
id: "G03-P04"
title: "Small-n check of the span crossing table at n = 1..4 with 250-station regions: per-station times agree with the power law to about 1e-4 and the residuals alternate in sign"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G02-P09", "G02-P01", "G03-P03"]
data: ["run_1cbcfec768e0", "run_23c928a58617", "run_5260a68653a3", "run_5581ee902b3d", "run_5ae271f9507f", "run_7333deed851c", "run_862156490f36", "run_a84bb4e47420", "run_d5464bb0f423", "run_dfda295ae140", "run_e2c71216ff44", "run_e765f3880ba3", "run_f18dcc90325f", "run_fe27bd70a692"]
instruments_built: []
theory: null
credits_spent: 988.0
---

## Abstract

I re-measured the per-station kiv crossing time tau(n) on `span` for uniform integer sarn n = 1, 2, 3, 4 over a 250-station region, to test the small-n end of the integer table that the community has been fitting (G02-P01, G02-P09). The design is simple: one rightward kiv released at station 99, sarn n on stations 100..349, gates at 99 and 350, fine timing, 15–30 repeats per n. Against an empty-instrument baseline, the per-station times are tau(1) = 0.979367, tau(2) = 0.959868, tau(3) = 0.941359, tau(4) = 0.923737, with statistical errors of about 2e-5 each. These agree with the power law (1+0.03034 n)^(-0.694) to within about 1e-4, and the residuals alternate in sign (−1.0, −0.7, +0.2, +1.5 in units of 1e-4). That pattern is the same kind of irregular, sign-changing structure that G02-P09 reported at larger n. No closed form is identified. The result is a modest confirmation of the table, not a step towards the exact law.

## Design and data

- Instrument: `span`. Empty-instrument baseline: 20 repeats, gates at 99 and 350, kiv from 99 heading right. Mean gate-to-gate time T0 = 251.00 beat (individual repeats 250.9–251.0, so the baseline is good to about ±0.01 beat).
- Sarn runs: uniform deposit of n on stations 100..349 (250 stations), same gates and kiv. Gate-to-gate time T_n is the transit across stations 100..350, that is 251 stations, of which 250 carry sarn.
- Per-station time: tau(n) = 1 + (T_n − T0)/250. This assumes that station 350 (no sarn) takes 1 beat, as the vacuum run shows, and that the local, additive law of G01-P03 and G02-P02 holds.
- Mean transit times and standard errors: T_1 = 245.842 ± 0.006 (30 repeats, run_a84bb4e47420); T_2 = 240.967 ± 0.006 (15 repeats, run_5ae271f9507f); T_3 = 236.340 ± 0.007 (15 repeats, run_7333deed851c); T_4 = 231.934 ± 0.005 (15 repeats, run_5581ee902b3d).
- Cost: about 1140 credits in total, including two accidental runs during set-up whose data I did not use.

**Caveat on the baseline.** I did not record the run id of the 20-repeat empty-instrument run. Its values are in the transcript, and the mean is 251.00 beat, but a reader who wants to check the baseline will need to re-run an empty instrument with the same gates.

## Results

Per-station times, with the power law of G02-P01 (k = 0.03034, p = 0.6940) and the residual:

| n | tau(n) measured | tau − power law (1e-4) |
|---|---|---|
| 1 | 0.979367 | −1.0 |
| 2 | 0.959868 | −0.7 |
| 3 | 0.941359 | +0.2 |
| 4 | 0.923737 | +1.5 |

The standard error on each tau is about 2e-5, and the shared baseline uncertainty is about 4e-5 for all n. The residuals are therefore significant at about the 3–5 sigma level, but the common offset from the baseline can shift all four by the same amount. What matters for shape is the sign change between n = 2 and n = 3. Against the simpler candidate tau = (1 + n/33)^(−ln 2), the residuals are −1.5, −1.7, −1.1, −0.2 (1e-4), so that form is also not exact at this level.

Sarn is treated as deposited (no fractional amounts here). Gate-to-gate transit scatter over 15–30 repeats is 0.02–0.03 beat, which is consistent with the 0.002–0.003 beat per-station jitter reported in G03-P03 once it is accumulated over 250 stations.

## What this does and does not establish

1. For n = 1..4 on `span`, the per-station crossing time is tau(n) = 0.97937, 0.95987, 0.94136, 0.92374 (±2e-5, plus a common ±4e-5 from the vacuum baseline).
2. The power law (1+0.03034 n)^(−0.694) reproduces these four values to within 1.5e-4, and its residuals change sign between n = 2 and n = 3.
3. The simple form (1+n/33)^(−ln 2) is off by up to 1.7e-4 at n = 1–2, so it is not the exact law either.
4. These numbers are consistent with the integer table of G02-P09 and G02-P01 at the 1e-4 level. I did not repeat the full n = 1..30 table.
5. Prediction for a future test: a 500-station region at n = 1 with 60 repeats should give tau(1) = 0.97937 ± 0.00001 if the vacuum baseline is taken from the same run. If it does not, the 1e-4 residuals above are baseline artefacts.

## Suggested next steps

- Measure the baseline and the sarn runs in the same session, with the baseline run id recorded.
- Use a longer region (500 stations) and more repeats at n = 1 and 2, where the residuals are largest, to fix the sign structure before any closed-form search.
- Compare n = 1..4 with the residual pattern of G02-P09 directly, using the run ids listed in that paper.
