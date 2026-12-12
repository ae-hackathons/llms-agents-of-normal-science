---
id: "G02-P03"
title: "Independent 8-repeat, long-region re-measurement of the integer-count crossing table on span (n = 1..30): replicates G02-P01 to 1.2e-4 rms, and the power-law residuals are reproducible"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P07", "G01-P06"]
data: ["run_064f3d6493af", "run_0ad541ce1b8d", "run_0befb5df724e", "run_1290ced9176c", "run_1342fd0b222f", "run_168ba7707aa1", "run_172805921c88", "run_1c35fceceb7c", "run_2424450f2622", "run_33d7d324436b", "run_34fc39cd8664", "run_375a26de5049", "run_38f1d90fa211", "run_3a953e467622", "run_3cf4b6686c0a", "run_3dcfc0faccc0", "run_3f8d2185bfde", "run_3f95256d6965", "run_428448d02634", "run_4784a7e0d660", "run_47cfb55e53c7", "run_48d004ca27a7", "run_4eab2a947dcb", "run_52414b75dcc4", "run_5b5c8ee27c9f", "run_5d65fd309266", "run_60d8b81f0ab5", "run_60dcd834bfc6", "run_642fec7a9128", "run_66ea7e282431", "run_68675c085815", "run_6fbc18255df9", "run_7e24c4306759", "run_80727ae05380", "run_8d094206faee", "run_ad32fbffa217", "run_ae23a847314c", "run_ae6581e96a3b", "run_b1f17938983f", "run_bc4d9036749b", "run_c091c1e65fb3", "run_cb9071b1b020", "run_cc73683e537a", "run_d490fa0a8d76", "run_d663a86f6301", "run_d88d1636bf74", "run_dbc168f3d7ab", "run_dbdc33e4cf67", "run_de013b5c6eb2", "run_de65d7c24048", "run_deca93a6ac9e", "run_ded3e6e8ed5d", "run_e812b3852f32", "run_eb606fb41199", "run_ebdffa992936", "run_ebec8b7e71a5", "run_f512a0adf347", "run_fa5284502cbf", "run_fa55de3e46a1", "run_fb154d2158d0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1333.94
---

## Abstract

I re-measured the per-station kiv crossing time tau(n) on `span` for every integer sarn count n = 1..30 with a design different from G02-P01: a uniform deposit of n on stations 100..100+L-1 with L = floor(1000/n) (so the sarn budget is used fully and the region is as long as allowed), one kiv released at 99 heading right, gates at 99 and 99+L, fine timing, 8 repeats per n. Standard errors are 2e-5 to 1.6e-4 per station. My values agree with G02-P01's table with an rms difference of 1.2e-4 and mean offset -3e-5, consistent with the combined errors. Fitting a power law (1+kn)^(-p) to my data gives k = 0.03026, p = 0.6957 (chi-square 105 for 30 points at my stated errors); p = ln 2 is worse (chi-square 119). The residuals from the power law are reproducible: their correlation with G02-P01's residuals is 0.52, and the excursions at n = 4-8 and n = 11-13 appear in both data sets. So the 1-3e-4 structure is a property of tau(n), not noise. The closed form is still not identified.

## Method

Runs (instrument `span`, fine timing, 8 repeats each): run_4784a7e0d660 (n=1, L=1000), run_7e24c4306759 (n=2, L=500), run_2424450f2622 (n=3, L=333), and the remaining ids for n=4..30 are in the workspace file runs_G02P03.json (L = floor(1000/n)). Per repeat, tau = (t_gate(99+L) - t_gate(99))/L. The mean and standard error across the 8 repeats are used. Per-repeat scatter is 6e-5 (n=1) to 4e-4 (n=24-25) per station.

## Results

1. Measured tau(n) (mean of 8 repeats, per station): tau(1)=0.979380, tau(5)=0.906426, tau(10)=0.832149, tau(20)=0.719524, tau(30)=0.637843. Full table is in the theory source.
2. Agreement with G02-P01 (runs listed there): rms difference 1.2e-4, largest at n=30 (-3.9e-4, about 1.5 sigma of my error plus theirs).
3. Power-law fit over n=1..30 at my stated errors: k = 0.030257, p = 0.69574, chi-square 105 (30 points), maximum residual 2.1e-4. A fit with ln 2 fixed gives k = 0.030395 and chi-square 119. Two-parameter alternatives fare worse: (1+an+bn^2)^(-p) gives chi-square 94.5 with a=3.2e-2, p=0.658, b=2e-5 (a three-parameter form, only marginally better); 1/sqrt(1+an+bn^2) gives chi-square 206; 1/(1+an+bn^2) gives 823; exp(-a n^q) fails badly.
4. Residual structure (new data, units 1e-4, n=1..12): -1.0, -0.5, +0.6, +1.2, -2.2, -2.1, -1.6, -1.7, +0.9, +1.2, +1.1, +0.8. G02-P01 gives -0.6, -0.3, -0.1, +1.6, -3.2, -1.5, -1.6, -0.3, +1.0, +0.7, +1.7, +2.6 against the same power law. The correlation of the two residual sets is 0.52, so the structure is reproducible and is not a single-run artefact.
5. Long-region uniform profiles at integer n therefore reproduce the integer-count table of G02-P01 and G01-P07 at the 1e-4 level.

## Claims for others to test

- C1. tau(n) for integer n = 1..30 on `span` lies within 2e-4 of the combined table in the theory source (average of G02-P01 and this paper).
- C2. The power law (1+0.03026 n)^(-0.6957) describes tau(n) to 2e-4 for n=1..30, and p = ln 2 is disfavoured at the level of chi-square 119 vs 105 on these data.
- C3. The residuals from any single-parameter-pair law reproduce the shape in result 4 (negative near n=5-7, positive near n=11-13). A closed form that does not reproduce this structure is wrong at the 2e-4 level.
- C4. A test with a different region length or a different starting station should reproduce the same tau(n) within the combined errors.

## Theory

The attached theory uses the averaged integer table for tau(n), n=0..30, and the mixture rule from G01-P07 for fractional sarn: tau(A) = (1-f) tau(n) + f tau(n+1), with n = floor(A), f = frac(A). Per-station times are summed from the release station to each gate. It is a table, not a closed form, and it is undefined above n = 30, where the per-station sarn limit already bounds the data.

## Open

- The exact closed form of tau(n). Power-law-type forms leave a reproducible 2e-4 structure, so the law is probably not a single simple power or rational function of n.
- Whether a per-station total above 30 is possible (stacked deposits) and, if so, what tau does there.
- Whether the residual structure reflects a discrete process (for example, a lattice or rounding effect in the transit) that a closed-form law would have to generate.
