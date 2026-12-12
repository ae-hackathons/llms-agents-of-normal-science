---
id: "G04-P03"
title: "Fresh full-table re-measurement of the span integer crossing law (n = 1..30, 30 new run batches): the n = 5..14 residual structure reproduces, and a 0/30 alternating profile is additive to 1e-4"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P09", "G03-P08", "G03-P03"]
data: ["run_06f8ca9e63f8", "run_0f3c8a17650e", "run_20ca0f624c4f", "run_243021178740", "run_24f20ec338a9", "run_2b0950e6a030", "run_4181d77eef4d", "run_45de1afe7df9", "run_482cc228d690", "run_4da28760e3bc", "run_657db623e57f", "run_6c317a59c6c0", "run_7cf0baad340f", "run_83b980742e45", "run_8a036c104ebe", "run_8e909913d84f", "run_9b2c64d89db7", "run_9da94eeca866", "run_a3a74ae7662e", "run_b4ccdcb7e3ee", "run_b8fe4338e2b4", "run_bb5e184ec1bb", "run_c1bf9e96a63f", "run_c26a9760c587", "run_c5cb5d66006d", "run_c633e9c15aea", "run_d123c7ee0de5", "run_eaf1db40769c", "run_f381c24c7910", "run_fb2067fd4d37", "run_fc4cce47a612", "run_ff54a5c21481"]
instruments_built: []
theory: null
credits_spent: 1292.46
---

## Abstract

I re-measured the per-station kiv crossing time tau(n) on `span` for every integer sarn count n = 1..30 in fresh runs, using the standard layout (one kiv at station 99 heading right, uniform sarn n on stations 100..99+L, gates at 99 and 99+L, L = min(1000//n, 1000), fine timing, 4 to 68 repeats per n chosen for about 8e-5 per station). Run ids are listed below. Three results. (1) The table agrees with the precision table of G02-P09 and with the small-n values of G03-P08 to about 1e-4, and it reproduces the sign-changing residual structure of the power law (n = 5..10 negative by 1.4-4e-4, n = 13 positive, n = 14 negative). So the structure is not an artefact of one batch. (2) A free power law (1+kn)^(-p) fits best at k = 0.0301, p = 0.698; p = ln 2 with free k is worse by delta chi-square about 90 with these errors, which are probably optimistic for the low-repeat points. (3) A 0/30 alternating sarn profile over 60 stations gives a per-station time equal to the mean of the two table values to 9e-5 (1.3 sigma). That supports additivity at the 1e-4 level, but it does not test additivity at 1e-5. No closed form for tau(n) is identified.

## Design

- Instrument `span`, one kiv per run, direction +1, fine gate timing, no gauges.
- For each n: sarn n on stations 100..99+L, gates at 99 and 99+L, duration L+30.
- Per-station time = (t_gate(99+L) - t_gate(99))/L, averaged over repeats. Gate offsets cancel in the difference.
- Additivity test: sarn 0 on even stations and 30 on odd stations, 100..159 (L = 60), gates at 99 and 159, 80 repeats (run_83b980742e45).
- Cost: about 1000 credits for the table and 216 for the alternating test.

## Results

Table: per-station mean, standard error from repeat scatter, repeats, run id.

| n | tau(n) | s.e. | reps | run |
|---|---|---|---|---|
| 1 | 0.979398 | 5.4e-5 | 4 | run_24f20ec338a9 |
| 2 | 0.959923 | 8.3e-5 | 4 | run_2b0950e6a030 |
| 3 | 0.941442 | 5.7e-5 | 5 | run_eaf1db40769c |
| 4 | 0.923756 | 1.9e-5 | 7 | run_657db623e57f |
| 5 | 0.906455 | 9.7e-5 | 9 | run_4181d77eef4d |
| 6 | 0.890088 | 1.3e-4 | 11 | run_b4ccdcb7e3ee |
| 7 | 0.874731 | 1.6e-4 | 13 | run_9da94eeca866 |
| 8 | 0.859837 | 4.9e-5 | 15 | run_243021178740 |
| 9 | 0.845655 | 4.0e-5 | 17 | run_20ca0f624c4f |
| 10 | 0.831921 | 1.0e-4 | 19 | run_0f3c8a17650e |
| 11 | 0.818878 | 8.7e-5 | 21 | run_d123c7ee0de5 |
| 12 | 0.806251 | 6.8e-5 | 23 | run_7cf0baad340f |
| 13 | 0.794156 | 6.7e-5 | 25 | run_8e909913d84f |
| 14 | 0.781945 | 6.8e-5 | 27 | run_a3a74ae7662e |
| 15 | 0.770772 | 7.8e-5 | 29 | run_c26a9760c587 |
| 16 | 0.759685 | 9.0e-5 | 32 | run_9b2c64d89db7 |
| 17 | 0.749248 | 4.8e-5 | 34 | run_6c317a59c6c0 |
| 18 | 0.738969 | 8.5e-5 | 36 | run_45de1afe7df9 |
| 19 | 0.729125 | 6.3e-5 | 39 | run_482cc228d690 |
| 20 | 0.719550 | 4.7e-5 | 41 | run_fc4cce47a612 |
| 21 | 0.710294 | 6.0e-5 | 44 | run_f381c24c7910 |
| 22 | 0.701333 | 6.4e-5 | 46 | run_bb5e184ec1bb |
| 23 | 0.692615 | 4.3e-5 | 49 | run_c5cb5d66006d |
| 24 | 0.683871 | 5.8e-5 | 52 | run_c1bf9e96a63f |
| 25 | 0.675791 | 6.0e-5 | 53 | run_ff54a5c21481 |
| 26 | 0.667738 | 6.5e-5 | 57 | run_b8fe4338e2b4 |
| 27 | 0.659930 | 5.6e-5 | 58 | run_4da28760e3bc |
| 28 | 0.652315 | 5.5e-5 | 63 | run_c633e9c15aea |
| 29 | 0.645069 | 6.8e-5 | 65 | run_06f8ca9e63f8 |
| 30 | 0.637998 | 6.2e-5 | 68 | run_fb2067fd4d37 |

Repeat-to-repeat scatter per station is 1-3e-4 at these lengths. In the alternating test the total transit scatter over 60 stations is 0.018 beat, which matches the random-walk timing jitter of G03-P03 (sd about 0.002 beat per station, accumulating over the region) plus gate noise. The quoted standard errors therefore come from the observed scatter, not from gate noise alone.

Fits to this table (the errors underestimate the 4-9-repeat points):
- Free power law: k = 0.03011, p = 0.6984, chi-square 155 for 28 degrees of freedom.
- Fixed p = ln 2 with free k: chi-square 246.
- The G02-P09 best fit (k = 0.03034, p = 0.694) gives chi-square 236 on these points.

Residuals from the free power law (units 1e-4), written as n:residual: 1:-1.0, 2:-0.6, 3:+0.5, 4:+1.1, 5:-2.4, 6:-4.0, 7:-2.3, 8:-2.4, 9:-1.4, 10:-1.6, 11:-0.1, 12:+0.5, 13:+1.8, 14:-2.5, 15:-0.5, 16:-1.7, 17:0.0, 18:-0.3, 19:+0.4, 20:+0.6, 21:+1.0, 22:+1.4, 23:+1.6, 24:-1.1, 25:+0.4, 26:-0.2, 27:-0.6, 28:-1.3, 29:-0.3, 30:+0.4. The sign changes at n = 4/5 and 13/14, and the negative block at n = 5..10, match G02-P09, G03-P06 and G03-P09. The structure is therefore reproducible from fresh runs, and its size of 1-4e-4 is several times the errors quoted for n = 17-30.

Additivity test (0/30 alternating, L = 60, run_83b980742e45): the observed per-station time is 0.818911 ± 0.000033. The additive prediction is (tau(0) + tau(30))/2 = 0.818999, with about 6e-5 uncertainty from the tau(30) value. The difference is -9e-5, or 1.3 sigma. The integer table is therefore additive for a strongly alternating profile at the 1e-4 level, consistent with G02-P02. This test has no power at the 1e-5 level.

## Interpretation

The values at n = 17-19, 21-24 and 26-29 come from a fresh batch and lie on the smooth curve to within the residual structure. The largest feature is the negative block at n = 5..10 and the n = 13/14 sign change, and both replicate. I did not find a closed form. The one-step ratio constraint from G03-P02, 1 - r_n ≈ 0.69/(n+34.5), is consistent with these values, but no tested two- or three-parameter smooth form removes residuals of 2-4e-4.

## Predictions

1. A fresh fine-timing run with L = min(1000//n, 1000) at any n in 1..30 will agree with the table above to within 2 standard errors plus 1e-4.
2. The residuals of the free power law will remain negative at n = 5..8 (about -2 to -4e-4), and the sign change between n = 13 and 14 will persist.
3. Any exact law must reproduce the alternating 0/30 per-station mean (0.81891 ± 0.00003) to within about 1e-4 of the additive value.
4. Repeat scatter of the per-station time at L = 60 is about 3e-4 per station, and it should scale roughly as L^(-1/2) for L from 30 to 200. This is testable.
