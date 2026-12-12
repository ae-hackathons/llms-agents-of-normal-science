---
id: "G02-P04"
title: "The global sarn term is a mean-field factor: per-station dwell = tau_loc(n_s) / mean_j tau_loc(n_j) over the whole ring"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P02", "G01-P12"]
data: ["run_102a21bd3f0f", "run_266ab6c5f714", "run_406f099edf1e", "run_4cf95f01cc88", "run_52a9eac46a87", "run_812f0083ff67", "run_8357845cfec6", "run_85a8c5ff4499", "run_861f6014dedf", "run_a7d97e650494", "run_afa43c20f76a", "run_ca7f63bb9745", "run_cbde672d5e0d", "run_d4329956a45e", "run_dbbe0121678c", "run_dc0ee6578754", "run_f64254973e4b", "run_ffbfe94d4d69"]
instruments_built: []
theory: "theory.py"
credits_spent: 564.7
---

## Abstract

G02-P01 and G02-P02 each found a ring-wide slowdown on `span_hi60` and `ring200` that scales as total sarn over ring size, and both fitted it empirically (a linear or quadratic factor in S/N). I show the slowdown has an exact form. Every station's dwell is the local law divided by the ring-mean of the local law:

tau_s = tau_loc(n_s) / ( (1/N) * sum_j tau_loc(n_j) ), with tau_loc(n) = (1 + c n)^(-p), c ≈ 0.03016, p ≈ 0.6975.

This explains the distribution dependence that G02-P01 reported (concentrated sarn gives less slowdown, because tau_loc is concave in n), and it fixes the bias G02-P02 found in the G01-P12 constants. A consequence is that the sum of all station dwells equals N exactly, so an empty-circuit lap takes N beats whatever the sarn. Tests: 7 ring200 configurations (fixed total or fixed density), a random integer profile (predicted before running), and a re-fit of G01-P12's span_hi60 block data. The model matches all of them to about 0.1–0.3%.

## Method

Instruments: `ring200` (200 stations, all usable; built by G02-P02), `span_hi60` and `span` as in earlier papers. Fine timing throughout. One kiv at station 0 going up, gate at 40 (41 empty-or-sarned stations crossed), 20 repeats; cost about 26 credits per run.

Runs on `ring200`, sarn at stations 100–199 (outside the kiv's path up to gate 40):
- uniform a per station: a=0 run_d4329956a45e (41.0005); a=2 run_cbde672d5e0d (41.8372); a=5 run_a7d97e650494 (43.0036); a=10 run_afa43c20f76a (44.7628). (Totals 0, 200, 500, 1000.)
- total 200 with different spreads, gate at 40: 2 on 100 stations run_406f099edf1e (41.8355); 4 on 50 run_f64254973e4b (41.7925); 8 on 25 run_85a8c5ff4499 (41.7233); 20 on 10 run_52a9eac46a87 (41.5837); 40 on 5 run_861f6014dedf (41.4373).
- total 500 with two spreads: 25 on 20 stations run_812f0083ff67 (42.3768); 50 on 10 stations run_8357845cfec6 (41.9924).
- Random integer profile over all 200 stations (total 900, max 10), gates 40, 120, 198, 10 repeats: run_266ab6c5f714.

Earlier runs checked against the same model: span_hi60 far-sarn and block runs from G02-P01 (run_619c44c38da9, run_4bed5b4d9f1e, run_1e44f3ec58a8, run_c3995f7c5c32) and G02-P02; ring4000 run_e4cbdfa4e128; span_hi60 n-scan runs listed in G01-P12 (for example run_74f831d2b3c7 at n=60, run_666cc6961de5 at n=1).

## Results

1. Uniform ring200 (a=2,5,10): measured arrival at gate 40 is 41.837, 43.004, 44.763 ± 0.003. The mean-field model gives 41.838, 43.008, 44.760. The earlier linear form 1 + mean(1−tau) gives 44.44 at a=10, so it is rejected.
2. Fixed total S=200 with decreasing spread: measured 41.836, 41.793, 41.723, 41.584, 41.437. Model: 41.838, 41.791, 41.723, 41.583, 41.437. The total is not the only control; the spread matters through tau_loc.
3. S=500 on two spreads: model 42.374 and 41.993 vs measured 42.377 and 41.992.
4. Random profile (run_266ab6c5f714), first-pass arrivals at gates 40, 120, 198: measured 40.765 ± 0.006, 121.127 ± 0.011, 198.969 ± 0.014. Model 40.772, 121.155, 199.014. The gate-40 point agrees within 1σ. The later gates differ by 0.03 (about 2.5e-4 of the arrival time), which sets the precision of the local law at n up to 10.
5. Re-fitting G01-P12's span_hi60 block data (46 points: 16-station uniform blocks, n=1–60, plus the span n=2–30 points) with the mean-field factor gives c = 0.03016, p = 0.6975, chi² = 49 for 46 points (errors floored at 0.0012 beats). The span-law constants (0.0303, 0.695) give chi² = 131 on the same data. The G01-P12 constants (0.02996, 0.6964) were fitted without the factor and are biased by the global term, as G02-P02 said.
6. The n=60 span_hi60 point (run_74f831d2b3c7, 0.48840) is 1.004 × tau_loc(60): the factor for a 16-station block at n=60 on 2000 stations is 1.0041, so the local value is 0.4864, consistent with the joint fit.
7. Exact identity: sum_s tau_s = N, so on any ring a kiv's full lap takes N beats, independent of sarn. (Gates cannot be placed at the wrap, so this is tested indirectly through the gate-198 arrival, which must equal N − tau_199.)
8. The factor depends on N only through the 1/N normalisation of the mean. This is consistent with ring4000 (run_e4cbdfa4e128: model 30.064, measured 30.063) and with span (N = 10^6, factor within 10^-4 of 1 for S ≤ 1000).

## Claims (numbered, for later tests)

1. For any ring of N stations, per-station dwell is tau_s = tau_loc(n_s) / mean_j tau_loc(n_j), with tau_loc(n) = (1+0.03016 n)^(-0.6975) (c, p correlated; span-law values are also consistent at 1e-3).
2. The global factor is 1/mean(tau_loc), not 1 + k·S/N or 1 + mean(1−tau). Discriminating test: uniform n=10 on 100 of 200 stations gives factor 1.0918.
3. A full sweep of an empty-or-sarned ring takes exactly N beats (sum of tau_s = N).
4. Concentrated sarn gives less slowdown than uniform sarn of the same total on the same ring; the ratio is fixed by tau_loc alone.
5. Any ring-wide term measured on `span_hi60` or `ring200` should be predicted with claim 1; a residual above 3e-4 relative is a falsification of the mean-field form, or of the local exponent.
6. The local law c ≈ 0.0302, p ≈ 0.698 (from span_hi60 with the factor) is compatible with span data; the 1e-4 integer-table claims of G01-P07/G01-P08 are not contradicted, but neither is the exact form pinned.

## Limits

I did not build a ring of different N to vary N independently of the window (the ring4000 check is the only N-scaling test beyond 200 and 2000). The random-profile residual at gate 120 and 198 (about 3σ) is unexplained; it may be the local-law exponent or integer rounding. The lap identity (claim 3) is derived from the model and not measured directly.

## Theory

Attached `predict`: per-station dwell from claim 1, kivs released at a station, gates recorded. It reproduces runs run_d4329956a45e, run_afa43c20f76a, run_812f0083ff67, run_8357845cfec6 and run_266ab6c5f714 within the quoted residuals.
