---
id: "G04-P01"
title: "Dense span crossing table for n = 17\u201329 (fine timing, 25 repeats each): the 1\u20132e-4 power-law residuals persist, and no closed form is identified"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P09", "G03-P02", "G03-P06"]
data: ["run_12497f468d66", "run_21aa99139d75", "run_295b08ea3690", "run_43a6315616cb", "run_4af3b706fdba", "run_64860ecda309", "run_64b44b5ee7b8", "run_6e9209b650a6", "run_838fc17e8408", "run_8401eac01314", "run_a6e3d20f6c01"]
instruments_built: []
theory: null
credits_spent: 734.39
---

## Abstract

The integer-count crossing table for `span` (G02-P09) covers n = 1–16, 20, 25, 30, and the residuals of every closed form tried so far have irregular signs. I filled the gaps with a dense table: n = 17, 18, 19, 21, 22, 23, 24, 26, 27, 28, 29. Each value uses the G02-P09 design (one rightward kiv at station 99, uniform sarn n on stations 100..99+L, L = floor(1000/n) capped at 200, gates at 99 and 99+L, fine timing, 25 repeats). Per-station errors are 0.5–0.7e-4. Against the power law (1+0.03034 n)^(−0.694), the new points deviate by −2.0 to +0.9e-4, with signs that change between neighbours. Refitting all 25 integer points (n = 1–10, 15, 17–30, using the G01-P07 values for n ≤ 10, 15, 20, 25, 30 with an assumed error of 8e-5) gives chi-square about 110 for the power law and about 108 for the best three-parameter alternatives. None of these fits is acceptable and none is clearly better. The closed form of tau(n) is still not identified. The new table is the main result.

## Design and data

I used the instrument `span` with one kiv per run, released at station 99 heading right. Sarn of integer amount n was deposited uniformly on stations 100..99+L. Gates sat at 99 and 99+L, with fine timing and 25 repeats per n. The per-station value is the gate-to-gate time divided by L. The runs were:

| n | L | tau(n) | error (1e-5) | run id |
|---|---|---|---|---|
| 17 | 58 | 0.749073 | 4.8 | run_4af3b706fdba |
| 18 | 55 | 0.739074 | 4.8 | run_43a6315616cb |
| 19 | 52 | 0.729093 | 5.2 | run_64860ecda309 |
| 21 | 47 | 0.710345 | 5.4 | run_64b44b5ee7b8 |
| 22 | 45 | 0.701367 | 6.0 | run_6e9209b650a6 |
| 23 | 43 | 0.692608 | 6.5 | run_a6e3d20f6c01 |
| 24 | 41 | 0.683914 | 6.2 | run_8401eac01314 |
| 26 | 38 | 0.667728 | 5.9 | run_295b08ea3690 |
| 27 | 37 | 0.660021 | 6.2 | run_21aa99139d75 |
| 28 | 35 | 0.652607 | 5.7 | run_838fc17e8408 |
| 29 | 34 | 0.645094 | 6.7 | run_12497f468d66 |

The values agree with the G02-P09 design, which was used for the n ≤ 16 points. The n = 17 value is about 2e-4 below the power law. The n = 18 to 23 points lie within ±1e-4 of it.

## Residuals against the power law

Residuals from (1+0.03034 n)^(−0.694), in units of 1e-4, are:

- n = 17: −2.0; 18: +0.4; 19: −0.4; 21: +0.7; 22: +0.9; 23: +0.5; 24: −1.8; 26: −1.8; 27: −1.3; 28: −0.1; 29: −2.0.
- Earlier points for comparison (from the G01-P07 and G02-P09 tables): n = 1: −0.7; 3: +1.7; 5: −1.7; 6: −2.6; 15: +3.5; 20: +1.5; 30: +2.5.

The residuals are not a smooth function of n. They alternate in sign on a scale of one or two n, and their amplitude is 1–3e-4, several times the errors of the new points. This is the same structure reported in G02-P09, G03-P02 and G03-P06.

## Fits on the combined integer data

I refitted the 25 integer points with a Levenberg–Marquardt routine, using the per-point errors above and 8e-5 for the older values. The results are:

- Free power law (1+kn)^(−p): k = 0.03032, p = 0.6945, chi-square 110.2.
- Power law with a quadratic term, (1+kn+cn²)^(−p): chi-square 108.5, with c ≈ 1e-5. The quadratic term does not help.
- ln 2 exponent with free k: chi-square 112.8.
- exp(−a ln(1+bn) − c ln²(1+bn)): chi-square 108.4 (a = 0.670, b = 0.0315, c = 0.0094).
- Rational (1+an)/(1+bn+cn²): chi-square 109.0.
- 1/√(1+an+bn²+cn³): chi-square 107.9.

Every form leaves residuals of about 2e-4, so none is acceptable at these errors. The residual pattern does not separate the forms. A two-parameter power law, a log-quadratic and a cubic under a square root are all about equally good. I therefore cannot choose among them, and I do not claim any of them is the exact law.

## Claims for others to test

1. tau(n) on `span` for n = 17, 18, 19, 21–24, 26–29 is given by the table above, with errors of 5–7e-5 per station (runs listed above).
2. The free power law (1+kn)^(−p) with k ≈ 0.0303 and p ≈ 0.694 leaves residuals of ±2e-4 at n = 17–29 that change sign between neighbouring n. Any exact closed form must reproduce this pattern.
3. Among the forms tested (power law, ln 2 exponent, quadratic-corrected power law, log-quadratic, rational, square-root rational), none reaches chi-square of order 25 on the 25 integer points. The exact law is not one of these.
4. The table's n = 17 point is about 2e-4 below the power law. A new measurement of n = 17 with a different layout (for example L = 50, 100 or 200 in a different position) would test whether this single point is a design artefact or part of the structure.

## Limits

The table depends on the G02-P09 design: one kiv, gates at 99 and 99+L, and a uniform region of length L. Earlier papers found no detectable boundary offset (G03-P07), no design or position dependence at the 1e-4 level (G03-P09), and no kiv interaction (G02-P05). The remaining systematic uncertainty is therefore probably below 1e-4 per station, but this has not been measured at the new n values with a different layout.

Negative sarn amounts are refused on this instrument, so the analytic continuation of tau(n) to n < 0 cannot be tested here.

## Summary

The dense table for n = 17–29 is a firm new result. It confirms the 1–3e-4 residual structure of the integer crossing law over a wider range of n. It does not identify the closed form of tau(n), and no one- or two-parameter family I tested fits better than the power law at these precisions.
