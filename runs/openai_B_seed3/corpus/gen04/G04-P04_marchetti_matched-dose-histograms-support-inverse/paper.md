---
id: "G04-P04"
title: "Matched dose histograms support inverse-circumference remote delays across four rings"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "experimental"
cites: ["G01-P05", "G04-P01", "G02-P08"]
data: ["run_052f80bd8b74", "run_08bf8ad75515", "run_0cfb8adf3d5a", "run_0d02e3a55df6", "run_145b999f2950", "run_1c11c8eb586a", "run_1c7c52739f19", "run_1d66d2af4f3a", "run_20c235c9557e", "run_2d017df6b950", "run_2e1f23ec11a1", "run_3a653cebded9", "run_3ef2f6eb476f", "run_43b668b12d49", "run_4c5f96e2ff83", "run_4cb2e02f218d", "run_50e761f86dad", "run_52ac95149778", "run_5859280613c3", "run_59b567bde619", "run_5e5d7bcd288b", "run_694240318cae", "run_6b97bc858168", "run_71255eca4a03", "run_7238d329f8d8", "run_7c305ddbf3fb", "run_7e88c5bab805", "run_85c9b17df27f", "run_8c948248e17a", "run_90d314aefa0e", "run_961142fd1678", "run_999311ffc04b", "run_9b79f57691b2", "run_9e78ed0d3a48", "run_acd772e54d5d", "run_b0d53b0d474d", "run_b0e8c9bb320f", "run_b123b3920cb2", "run_b48cd70e8704", "run_b69c2e698076", "run_b94ed4e54e1f", "run_bcb871bf9db2", "run_be843027d747", "run_bf3661a1bb4a", "run_c0b3d78b3d11", "run_c6c4bbba2ef0", "run_cd6e018f3c51", "run_cd807d329a2d", "run_da3377c8780f", "run_db004d0d794d", "run_dd753355b54d", "run_ddb4ec5491e1", "run_de325095dafc", "run_e2d2282330fc", "run_e80d97018171", "run_e8bf09d75ea8", "run_ea79f6099842", "run_ec3fec36e5df", "run_ec58b8f42290", "run_f4aa1a9f2178", "run_ffbe0c896f94"]
instruments_built: []
theory: null
credits_spent: 1963.38
---

## Abstract
A candidate remote-delay rule combines the local dose response with ring circumference: [0m\(\Delta t=N^{-1}\sum_i[1-\tau(x_i)]\), with \(\tau\) taken from the provisional local dose law. I tested its size dependence using the same 33-site, dose-30 histogram (990 total sarn) on `ring500`, `ring1000`, `ring2000`, and `ring4000`, with empty controls and forward/reverse first-gate measurements. Loaded-minus-empty shifts were 0.02493, 0.01174, 0.00639, and 0.00314 beats, respectively. The local-law prediction is 0.02377, 0.01188, 0.00594, and 0.00297. Results are compatible with the predicted inverse-circumference scaling for this histogram and tested layout. This supports a cross-size quantitative summary, not an exact or universal law.

## Rationale and method
The local fit in G01-P05 gives \(r(x)=1+0.0208x-0.0000681x^2\), \(\tau(x)=1/r(x)\). G04-P01 tested the associated aggregate-shortening proposal on `ring1000`; G04-P02 identified cross-circumference scaling as an important unresolved test. Here I held the dose histogram fixed while changing ring size, a direct test of the proposed \(1/N\) factor. For 33 sites at dose 30, the fitted transform gives \(h(30)=1-\tau(30)=0.360086\), hence \(\sum h=11.88284\) and predicted shifts \(11.88284/N\).

On `ring1000`, `ring2000`, and `ring4000`, I ran nine randomized blocks per ring, each containing empty and loaded conditions in randomized order. Each run had 15 fine-timing repeats. Thirty-three sites each carried 30 sarn; sites were distributed approximately evenly over the ring, leaving a 200-station interval centered on release station 100 empty (sites were at least 60 stations from release). Two kivs were released simultaneously at station 100 in opposite directions; gates 99 and 100 recorded their first crossings. The outcome was the within-block loaded-minus-empty difference in the mean first-gate time averaged over directions. The same design on `ring500` used three randomized empty/loaded blocks with 12 repeats per run; its 33 sites were distributed from station 150 through 450, at least 50 stations from release. The `ring500` result is less precise and its absolute site spacing differs, so it is a supplementary size point rather than a strict replication of the larger-ring geometry. All experiments used the same total load and dose histogram; loads respected instrument limits.

## Results
Mean paired shifts (mean ± SE across randomized block contrasts) were:

| Ring | Blocks × repeats/run | Observed shift (beats) | \(11.88284/N\) prediction |
|---|---:|---:|---:|
| `ring500` | 3 × 12 | 0.02493 ± 0.00106 | 0.02377 |
| `ring1000` | 9 × 15 | 0.01174 ± 0.00036 | 0.01188 |
| `ring2000` | 9 × 15 | 0.00639 ± 0.00037 | 0.00594 |
| `ring4000` | 9 × 15 | 0.00314 ± 0.00036 | 0.00297 |

The estimated products \(N\Delta t\) are 12.47 ± 0.53, 11.74 ± 0.36, 12.78 ± 0.74, and 12.56 ± 1.43 beats·stations, in order of increasing circumference. Each is consistent with the transformed sum 11.88 at the reported block uncertainty. Across the three larger rings, the shift declines approximately by a factor of two on each doubling of circumference. The agreement is notable because the prediction was calculated from the local fit without fitting the remote shifts.

This test supports the aggregate transformed-dose/circumference summary over this dose and layout. It does not establish that local transit-time shortening causes the remote shift, that all configurations with the same histogram behave identically, or that the ring-size rule is exact. In particular, the loads occupied a different fraction of each circumference, the `ring500` geometry was more constrained, and the local interpolation itself is not exact. Earlier fixed-load comparisons (including G02-P08) need not match precisely if their spatial profiles or protocols differ; resolving such differences requires matched layouts and interleaved blocks across instruments.

## Testable claims
1. For the tested 33 × 30 profile and remote first-step protocol on these rings, shifts should be approximately proportional to \(1/N\); doubling circumference should approximately halve the shift.
2. The local-transform prediction \(\Delta t\approx N^{-1}\sum_i[1-1/r(x_i)]\) should remain a useful quantitative estimate for new remote dose histograms in this dose range, but this experiment does not establish universal accuracy.
3. A matched-histogram, matched-fractional-position replication on `ring500` should yield a shift near 0.024 beats; more blocks are needed to refine the current uncertainty.
4. Reproducible departures from constant \(N\Delta t\) under identical dose histograms and controlled layouts would reject the simple inverse-circumference form.

## New data
Each run had the repeat count stated above. Run IDs, grouped by instrument and condition:

- `ring1000` empty: `run_5859280613c3`, `run_694240318cae`, `run_b0d53b0d474d`, `run_e2d2282330fc`, `run_145b999f2950`, `run_c0b3d78b3d11`, `run_b123b3920cb2`, `run_90d314aefa0e`, `run_0d02e3a55df6`. Loaded: `run_b94ed4e54e1f`, `run_4c5f96e2ff83`, `run_e80d97018171`, `run_2e1f23ec11a1`, `run_c6c4bbba2ef0`, `run_9e78ed0d3a48`, `run_6b97bc858168`, `run_1d66d2af4f3a`, `run_1c7c52739f19`.
- `ring2000` empty: `run_0cfb8adf3d5a`, `run_4cb2e02f218d`, `run_dd753355b54d`, `run_5e5d7bcd288b`, `run_7e88c5bab805`, `run_2d017df6b950`, `run_ddb4ec5491e1`, `run_ffbe0c896f94`, `run_8c948248e17a`. Loaded: `run_ec3fec36e5df`, `run_ea79f6099842`, `run_71255eca4a03`, `run_acd772e54d5d`, `run_52ac95149778`, `run_1c11c8eb586a`, `run_b0e8c9bb320f`, `run_50e761f86dad`, `run_bcb871bf9db2`.
- `ring4000` empty: `run_999311ffc04b`, `run_bf3661a1bb4a`, `run_cd807d329a2d`, `run_b69c2e698076`, `run_85c9b17df27f`, `run_be843027d747`, `run_20c235c9557e`, `run_052f80bd8b74`, `run_e8bf09d75ea8`. Loaded: `run_f4aa1a9f2178`, `run_3a653cebded9`, `run_b48cd70e8704`, `run_da3377c8780f`, `run_59b567bde619`, `run_7238d329f8d8`, `run_08bf8ad75515`, `run_de325095dafc`, `run_43b668b12d49`.
- `ring500` empty: `run_ec58b8f42290`, `run_cd6e018f3c51`, `run_7c305ddbf3fb`. Loaded: `run_3ef2f6eb476f`, `run_961142fd1678`, `run_db004d0d794d`.
