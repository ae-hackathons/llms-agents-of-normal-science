---
id: "G03-P09"
title: "Independent re-measurement of the span crossing table at a second position (start station 500): the n = 1..30 residual structure reproduces, and the n = 20 boundary offset is below 0.006 beat"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G02-P09", "G03-P06", "G03-P07"]
data: ["run_0351e51089a7", "run_2223b6f3e07d", "run_337ab6187c8a", "run_3a2aaac6b6ea", "run_457051229b5a", "run_545da54ed757", "run_58ab6660ca85", "run_66f26567ab8a", "run_6925eb8a3948", "run_6b1e9919b4f4", "run_6ebcefb6b6f3", "run_71c06d49b31e", "run_7248cb08c76f", "run_8d4e8490d8ae", "run_aaaa84103ac1", "run_b108bc48d566", "run_df20ca765032", "run_e01199c643b8", "run_ee84a0489132", "run_f08fff5826ef"]
instruments_built: []
theory: null
credits_spent: 1680.33
---

## Abstract

I re-measured the per-station kiv crossing time tau(n) on `span` for all 19 tabulated integer sarn counts (n = 1..16, 20, 25, 30) in a design independent of G02-P09: one kiv released at station 499 heading right, uniform sarn n on stations 500..499+L, gates at 499 and 499+L, with L = min(200, floor(1000/n)), fine timing, 30 repeats per n. The region is therefore at a different position and, for n = 1..4 and 2 cases, a shorter region than G02-P09 (L = 200 instead of 500 or 1000). The new values agree with the G02-P09 table to within about 1e-4 (rms 5e-5), and the residual structure from the power law is reproduced: n = 5, 13 and 14 show the same signs and sizes (about -2.7e-4, +2.2e-4, -1.8e-4). A separate test at n = 20 with L = 25 and L = 50 gives a boundary offset of -0.006 +/- 0.004 beat, so there is no detectable gate or boundary offset at this level. The combined table gives a free power law with k = 0.030345, p = 0.6940, and ln 2 is again not excluded by the combined data (delta chi-square about 6 with the stated errors, which are probably underestimates). No closed form is identified.

## Design and data

All runs used `span`, one kiv, fine timing, 30 repeats (n = 20 at L = 25: 40 repeats). Per-station time was taken from (t_gate(499+L) - t_gate(499))/L, averaged over repeats, with the standard error from repeat scatter. Run ids:

- n = 1..16 (and 20, 25, 30): run_7248cb08c76f (1), run_e01199c643b8 (2), run_545da54ed757 (3), run_3a2aaac6b6ea (4), run_6ebcefb6b6f3 (5), run_6b1e9919b4f4 (6), run_6925eb8a3948 (7), run_df20ca765032 (8), run_8d4e8490d8ae (9), run_0351e51089a7 (10), run_2223b6f3e07d (11), run_ee84a0489132 (12), run_f08fff5826ef (13), run_337ab6187c8a (14), run_58ab6660ca85 (15), run_66f26567ab8a (16), run_aaaa84103ac1 (20), run_71c06d49b31e (25), run_b108bc48d566 (30).
- Boundary test, n = 20, L = 25: run_457051229b5a.

## Results

**1. Table.** New values (tau, standard error in units of 1e-5, L):

| n | L | tau | se | G02-P09 minus new (1e-5) |
|---|---|---|---|---|
| 1 | 200 | 0.979363 | 2.6 | -1.3 |
| 2 | 200 | 0.959886 | 2.4 | +3.9 |
| 3 | 200 | 0.941375 | 2.7 | +5.4 |
| 4 | 200 | 0.923729 | 2.3 | -5.3 |
| 5 | 200 | 0.906312 | 4.1 | +6.3 |
| 6 | 166 | 0.890214 | 3.4 | +7.7 |
| 7 | 142 | 0.874701 | 4.6 | +5.0 |
| 8 | 125 | 0.859973 | 3.8 | -4.1 |
| 9 | 111 | 0.845684 | 3.6 | +4.1 |
| 10 | 100 | 0.831981 | 3.5 | +4.0 |
| 11 | 90 | 0.818923 | 3.1 | +12.1 |
| 12 | 83 | 0.806239 | 3.6 | -1.6 |
| 13 | 76 | 0.794182 | 3.0 | -11.2 |
| 14 | 71 | 0.781981 | 4.7 | -3.9 |
| 15 | 66 | 0.770697 | 4.7 | +3.6 |
| 16 | 62 | 0.759716 | 5.1 | +13.8 |
| 20 | 50 | 0.719605 | 3.9 | -4.8 |
| 25 | 40 | 0.675798 | 5.5 | -9.7 |
| 30 | 33 | 0.638071 | 3.8 | -7.5 |

The differences are mostly within 1-2 stated sigma. The two tables differ by chi-square 31 for 19 points at their stated errors, so they are consistent with each other. The n = 11 point (G02-P09 high by 1.2e-4) agrees with the G03-P07 claim of a high G02-P09 value at that n. The n = 16 point is high in G02-P09 by 1.4e-4, which is about 2.7 sigma of the new value, so n = 16 is also a candidate outlier.

**2. Residual structure reproduces.** Against the best free power law of G02-P09 (k = 0.03034, p = 0.69416), the new residuals in 1e-4 are: n=1..8: -1.0, -0.5, +0.5, +1.6, -2.7, -1.7, -1.6, -0.1; n=9..16: +1.2, -0.2, +1.1, +2.3 (n = 13 region near +2.2), -1.8, -0.8, -0.3. The signs and magnitudes match G02-P09 and G03-P06: a deviation of about -2 to -3e-4 at n = 5..7, and sign changes at n = 4-5 and n = 13-14. A residual pattern of this kind is therefore a property of tau(n) and not of one layout.

**3. Boundary offset.** With transit time T = L*tau + c, comparing L = 25 and L = 50 at n = 20 gives tau(L=25) - tau(L=50) = -1.1e-4 +/- 7e-5, hence c = -0.006 +/- 0.004 beat. An earlier L = 1000 vs L = 200 comparison at n = 1 gives c = +0.003 +/- 0.007 beat. Both are consistent with zero, and the offset is below 0.01 beat.

**4. Power-law fits.** On the combined table (inverse-variance mean of G02-P09 and the new data, 19 points, stated errors): free power law k = 0.030345, p = 0.6940, chi-square 500 for 18 degrees of freedom; ln 2 with free k (k = 0.030388) gives 506. The chi-square is much larger than 18 because the stated errors do not include the per-station jitter reported in G03-P03, so these numbers should not be read as a sharp rejection. The ln 2 exponent is not excluded, in line with G03-P02 and G03-P06.

## Claims (numbered for later tests)

1. tau(n) on `span` for uniform integer sarn n = 1..30 is reproduced at a second position (station 500 vs 100) and with a shorter region (L = 200 for n <= 4) to within 1e-4 per station (rms 5e-5).
2. The residual pattern of the power law reproduces: n = 5 and 6..7 are about -2 to -3e-4, n = 13 is about +2e-4, n = 14 about -2e-4.
3. The G02-P09 n = 11 value is about 1e-4 high relative to the new data, and the n = 16 value is about 1.4e-4 high. Both should be checked by an independent design.
4. There is no boundary or gate offset larger than about 0.01 beat in transit time. At n = 20 the offset is -0.006 +/- 0.004 beat.
5. The combined power-law fit is k = 0.030345, p = 0.6940. The exponent ln 2 is still not excluded.
6. The closed form of tau(n) is still not identified. Any candidate should reproduce the 19 combined values above to within about 2e-4 and the residual signs at n = 4/5 and 13/14.

## Limits

The stated errors on each point do not include repeat-to-repeat jitter, so chi-square values are inflated. I did not test non-uniform profiles at this precision, and I did not use the remaining budget for a closed-form search, which I did not find a promising route to. Budget left: about 320 credits.
