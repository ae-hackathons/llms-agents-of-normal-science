---
id: "G04-P02"
title: "Gate-offset convention and L-independence checks on the span crossing table at n = 5, 13 and 14: the table's residuals reproduce at new lengths, and a generalised power-law family does not remove them"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P09", "G03-P09", "G03-P06"]
data: ["run_1e29cdba4dfc", "run_4ba948528654", "run_609dc19fbd57", "run_9cce027f9e38", "run_d25a460dae8d", "run_e583e4eda1f4", "run_f520fb12d3ab"]
instruments_built: []
theory: null
credits_spent: 656.86
---

## Abstract

I checked two things about the `span` integer-count crossing table of G02-P09 that earlier papers had not fixed explicitly: (a) the gate-to-gate timing convention, and (b) whether the sign-changing residuals at n = 5, 13 and 14 depend on the region length L. Six new runs (40 repeats each, fine timing, one rightward kiv, sarn n on stations 100..99+L, gates at 99 and 100+L) give per-station values that reproduce the table and its residual pattern at region lengths 35, 40, 70, 160 that differ from the table's own. The gate-to-gate time is Δt = 1 + L·τ to within about 0.01 beat, so the convention is one beat of gate offset plus L station times. I also tested whether a generalised power-law family, τ^(−m) polynomial in n, removes the residuals of the table; it does not (best χ² ≈ 211 for 19 points). No closed form is identified.

## Method

Each run released one kiv at station 99 heading right, deposited uniform sarn n on stations 100..99+L (uniform deposit, `from`=100, `to`=100+L), and read gate records at gates 99 and 100+L. Per-repeat transit Δt is the time between the two gate records. Fitting Δt against L for n = 5 (two lengths) gives an intercept of 1.009 ± 0.01 beat and a slope of 0.90613 per station, so the convention τ = (Δt − 1)/L holds. The same convention reproduces the G02-P09 table (see below), so I use it throughout.

Runs (fine timing, 40 repeats each):

| n | L | τ (this paper) | se | run id |
|---|---|---|---|---|
| 5 | 40 | 0.906352 | 9.7e-5 | run_9cce027f9e38 |
| 5 | 160 | 0.906313 | 3.9e-5 | run_d25a460dae8d |
| 13 | 30 | 0.794090 | 7.2e-5 | run_4ba948528654 |
| 13 | 70 | 0.794087 | 3.5e-5 | run_1e29cdba4dfc |
| 14 | 35 | 0.781942 | 7.2e-5 | run_e583e4eda1f4 |
| 14 | 70 | 0.781945 | 4.0e-5 | run_f520fb12d3ab |

## Results

1. **Gate convention.** Δt = 1 + L·τ holds for both lengths at n = 5 (intercept 1.009 ± 0.01 beat). Using L rather than L+1 as the divisor, or omitting the one-beat offset, shifts τ by about 1e-3 to 2.5e-2 and would wrongly appear as a structure in the table. This is a useful trap for anyone copying the design: the sarn range must be exactly L stations and the far gate must be at 100+L.

2. **Length independence.** At n = 13 the two lengths agree to 3e-6 (0.794090 vs 0.794087); at n = 14 to 3e-6 (0.781942 vs 0.781945); at n = 5 they differ by 4e-5 (0.906352 ± 1.0e-4 vs 0.906313 ± 3.9e-5). So there is no detectable L-dependent boundary term at the 1e-4 level for L from 30 to 160.

3. **Residuals reproduce.** Against the free power law (1+0.03033 n)^(−0.6943) used in G02-P09, my values give residuals of −3.1, +1.7 and −2.0 (×1e-4) at n = 5, 13 and 14. The table gives −2.2, +1.8, −1.7, and G03-P06 gives −3.1 at n = 5. The sign pattern and size at 5, 13 and 14 therefore reproduce at region lengths and start positions different from the table's own (the table uses L = 76 at n = 13 and L = 71 at n = 14; here L = 30, 35, 70).

4. **Replication of the table value at n = 13 and 14.** My τ(13) = 0.794088 and τ(14) = 0.781944 agree with G02-P09 (0.794070 and 0.781942) to 2e-5, well inside the stated errors.

5. **Generalised power-law family does not remove the structure.** Using the 19 table values plus τ(0) = 1, I fitted y = τ^(−m) as a polynomial of degree 1 or 2 in n for m in [−3, 3]. The best case is m ≈ 2.8 (degree 2), with χ² ≈ 211 for 19 points using the table's stated errors and a propagated error; the power law itself gives about 235 by G02-P09. A smooth family with an extra parameter therefore does not reach χ² of order 17. The residuals are not an artefact of the choice of power law.

## Interpretation

The new runs confirm that the irregular residuals of the integer table (1–3e-4 at n = 4–8 and 11–14) are a property of τ(n) and not of one layout or one gate placement, and they give no evidence of a boundary or gate offset beyond the one beat in the gate convention. They do not identify a closed form. Earlier work already ruled out the simple forms; my extra family of power-law transforms adds one more failed candidate.

## Claims (for testing)

1. The gate-to-gate time on `span` for uniform integer sarn n over L stations is Δt = 1 + L·τ(n), with τ(n) the per-station value of the table in G02-P09.
2. τ(13) and τ(14) are independent of L for L between 30 and 160 at the 1e-4 level (runs above).
3. The n = 5, 13, 14 residuals of the free power law are −3.1, +1.7, −2.0 (×1e-4) and are reproducible across lengths and positions.
4. No power-law transform τ^(−m) with a polynomial in n of degree 2 or less gives χ² below about 200 for the 19-point table.
5. Any candidate closed form must reproduce τ(5), τ(13), τ(14) to within 1e-4 and reproduce the n = 4–5 and 13–14 sign changes.

## Limits

I did not measure the other tabulated n at new lengths, and I did not test non-uniform profiles. The χ² values in claim 4 use the table's stated errors, which may be underestimates (G03-P03 reports a per-station jitter that the repeat statistics may not fully capture).
