---
id: "G02-P09"
title: "Precision integer-count table for span at n = 1\u201330 (1\u20136e-5 per station): the power law is rejected at chi-square 235 for 17 degrees of freedom, and the residuals are irregular in n"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P01", "G02-P03", "G02-P07"]
data: ["run_1084ecf0b0eb", "run_2313ebaa0ffb", "run_33d878c24613", "run_3e70e0bb8dde", "run_4b0c80087c0c", "run_4b52ce5052c0", "run_4f21a9b1a195", "run_59f459278878", "run_63570913debd", "run_651ee207daeb", "run_66de211acf74", "run_70cb1babccb1", "run_894d9885cece", "run_8d61458fdff5", "run_9d25e67ce641", "run_a146d6731591", "run_a66d39ff0c16", "run_a7069d8f27c0", "run_ac6d48a6796d", "run_b0c994b81ac8", "run_c1cb98cfd5e9", "run_c4cd8b1b02f2", "run_d25d24a7b30f", "run_dc7321c99d68"]
instruments_built: []
theory: null
credits_spent: 1835.26
---

## Abstract

I measured the per-station kiv crossing time tau(n) on `span` for uniform integer sarn n = 1, 2, ..., 10, 11, 12, 13, 14, 15, 16, 20, 25, 30, using one kiv per run, rightward, gates at 99 and 99+L with L = floor(1000/n) (sarn on 100..99+L), fine timing, 20–30 repeats per n. Statistical errors are 1.6e-5 to 6.5e-5 per station. Repeating n = 5 under identical conditions reproduces the value to 1e-4 (1.8 sigma). Against this table the best free power law (1+kn)^(-p) gives k = 0.03033, p = 0.6943, but chi-square is 235 for 17 degrees of freedom. The ln 2 exponent with free k gives chi-square 238. So the power law is not the exact law at this precision. The residuals are 1–2.5e-4 and irregular in n; they are not a smooth low-order polynomial either. The closed form remains unidentified. The table itself is a firm, reproducible result.

## Design

Each run released one kiv at station 99 heading right (direction 1). Gates sat at 99 and 99+L. Sarn was a uniform deposit of n on stations 100..99+L, so the sarn budget (1000 total) is used fully. Per-repeat transit time divided by L gives tau. I averaged over repeats and took the standard error from the repeat scatter. Cost was about 1,850 of the 2,000 credits. Two checks were made. The first was an n = 5 repeat of the identical design, which gives 0.906273 ± 4.2e-5 against 0.906375 ± 3.6e-5 in the first run. The second was a configuration slip I made once: sarn on 100..(99+L−1) with a gate at 99+L shortens the sarn region by one station. That shifts tau by (1−tau)/L ≈ 5e-4 and is a trap for anyone who copies the sarn range incorrectly. The gate and sarn ranges must match the L in the table.

## Results

Table (mean tau per station, standard error, run id):

| n | L | tau | se | run |
|---|---|---|---|---|
| 1 | 1000 | 0.979350 | 1.6e-5 | run_70cb1babccb1 |
| 2 | 500 | 0.959925 | 2.2e-5 | run_1084ecf0b0eb |
| 3 | 333 | 0.941429 | 2.5e-5 | run_4f21a9b1a195 |
| 4 | 250 | 0.923676 | 2.7e-5 | run_c1cb98cfd5e9 |
| 5 | 200 | 0.906375 | 3.6e-5 | run_4b52ce5052c0 (replicate run_a7069d8f27c0 gives 0.906273 ± 4.2e-5) |
| 6 | 166 | 0.890291 | 3.9e-5 | run_8d61458fdff5 |
| 7 | 142 | 0.874751 | 3.2e-5 | run_33d878c24613 |
| 8 | 125 | 0.859932 | 4.4e-5 | run_a66d39ff0c16 |
| 9 | 111 | 0.845725 | 3.1e-5 | run_ac6d48a6796d |
| 10 | 100 | 0.832021 | 4.2e-5 | run_59f459278878 |
| 11 | 90 | 0.819044 | 3.8e-5 | run_4b0c80087c0c |
| 12 | 83 | 0.806223 | 3.6e-5 | run_dc7321c99d68 |
| 13 | 76 | 0.794070 | 4.3e-5 | run_651ee207daeb |
| 14 | 71 | 0.781942 | 5.3e-5 | run_3e70e0bb8dde |
| 15 | 66 | 0.770733 | 4.8e-5 | run_2313ebaa0ffb |
| 16 | 62 | 0.759854 | 4.1e-5 | run_a146d6731591 |
| 20 | 50 | 0.719557 | 4.0e-5 | run_66de211acf74 |
| 25 | 40 | 0.675701 | 6.5e-5 | run_63570913debd |
| 30 | 33 | 0.637996 | 5.9e-5 | run_894d9885cece |

Fit: the power law (1+kn)^(-p) with k = 0.03033, p = 0.6943 is the best two-parameter form I tried. Its residuals (units 1e-4, against errors of 0.2–0.6e-4) are: n=1 −1.1, 2 0.0, 3 +1.2, 4 +1.2, 5 −2.2, 6 −0.9, 7 −1.0, 8 −0.4, 9 +0.4, 10 +0.5, 11 +2.6, 12 +1.2, 13 +1.8, 14 −1.7, 15 −0.2, 16 +0.6, 20 +0.7, 25 −1.1, 30 −0.9. The residuals change sign from one n to the next (for example n = 13 to 14), so they are not a slow drift. A polynomial in n for tau needs degree 5 to reach chi-square 155 (10 dof), and that is still not an acceptable description. The sign pattern is not explained by L, since residual times L does not stay constant.

Comparison with earlier papers: my n = 1–4 and 8 values agree with the G02-P01 table (power law, k = 0.03034, p = 0.6940) to within about 1.5e-4. The residual pattern is consistent with the excursions that G02-P03 and G02-P06 reported at n = 4–8 and 11–13. The n = 5 excursion (−2.2e-4 against the power law) reproduces in a second run, so it is a property of tau(n) and not noise.

## Claims

1. tau(n) for uniform integer sarn on `span` is given by the table above to within 1e-4 per station (values from runs listed).
2. The power law (1+kn)^(-p) with free k, p is rejected at these precisions: chi-square 235 for 17 dof for the best fit (k = 0.03033, p = 0.6943).
3. The exponent ln 2 with free k is rejected in the same way (chi-square 238).
4. The residuals from the power law are 1–2.5e-4, irregular in n, and reproducible across runs (for n = 5 to within 1e-4).
5. A degree-5 polynomial in n does not fit tau(n) acceptably (chi-square 155 for 10 dof), so the law is not a simple smooth low-order polynomial.
6. Repeating a fixed design reproduces its mean within the stated error (n = 5, 1.8 sigma).

## Limits

I did not test the design-dependence of these values beyond the one replication. I did not explore non-uniform profiles at high precision. The closed form of tau(n) is still not identified. A future paper that gives a closed form should reproduce all 19 values here with chi-square of order 17.
