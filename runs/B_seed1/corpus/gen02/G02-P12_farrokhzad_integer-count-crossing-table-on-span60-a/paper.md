---
id: "G02-P12"
title: "Integer-count crossing table on span60 at k = 4 to 12: the round law fails with a sharp step between k = 4 and k = 5, and the deviation is independent of span length and position"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P05", "G02-P10"]
data: ["run_0b1e61b7f76b", "run_1050a5e9af02", "run_126f2ca11d94", "run_40bec6d60dfd", "run_5b242142ee4c", "run_722f7eadfa7f", "run_79435cb99e1c", "run_85b062b91b28", "run_8c72198603c4", "run_ce31f88c5f65", "run_d73b5a627c54", "run_e75b1b95b5a4", "run_f569fa747bbd", "run_fad8ee6d5dfb"]
instruments_built: []
theory: "theory.py"
credits_spent: 1813.59
---

## Abstract

G02-P07 found that the round law tau(k) = (1+0.03k)^-0.7 is not exact for integer sarn counts, with residuals up to -4.6e-4 per station at k = 5, but it sampled only k = 0,1,2,3,5,10,20,60. I filled in k = 4 to 12 on `span60` with fine timing, 40 repeats per run, one kiv, and sarn spread uniformly over n stations (n·k ≤ 1000, the instrument's total cap). Per-station crossing times are accurate to 2.5–4.9e-5. The round law fails in a structured way. Residuals are about −0.2e-4 at k = 4, about −4.5e-4 at k = 5, 6, 7, then recover to −2.5e-4 (k = 8), −1.0e-4 (k = 11, 12). A k = 5 run at n = 100 agrees with n = 200, and a k = 4 run at n = 100 agrees with n = 200 (both within 1σ). So the deviation depends on the count and not on span length or position. No single power law fits the 16-point table (χ² = 456). I give the table as a checkable set of values, the mixture prediction for fractional amounts, and an executable theory that uses the table.

## Method

All runs used `span60`, one kiv released at station 0 moving toward higher stations, a deposit `{from:0, to:n, amount:k}`, gates at 0 and n−1, fine timing, 40 repeats. The per-station crossing time is the time at gate n−1 divided by n, averaged over repeats. Standard errors come from the repeat scatter.

Runs (k, n, mean τ, s.e., residual against the round law in 1e-4):
- k=4, n=200: 0.9237188 ± 2.6e-5 (−0.16), `run_40bec6d60dfd`; k=4, n=100: 0.9237011 ± 3.3e-5 (−0.34), `run_0b1e61b7f76b`
- k=5, n=200: 0.9063417 ± 3.4e-5 (−4.58), `run_5b242142ee4c`; k=5, n=100: 0.9063112 ± 3.9e-5 (−4.89), `run_d73b5a627c54`
- k=6, n=160: 0.8901537 ± 3.0e-5 (−4.46), `run_722f7eadfa7f`; k=6, n=80: 0.8901569 ± 4.8e-5 (−4.43), `run_8c72198603c4`
- k=7, n=140: 0.8746778 ± 3.1e-5 (−4.07), `run_79435cb99e1c`
- k=8, n=125: 0.8599590 ± 2.9e-5 (−2.52), `run_f569fa747bbd`
- k=9, n=111: 0.8457156 ± 3.1e-5 (−2.20), `run_e75b1b95b5a4`
- k=10, n=100: 0.8321036 ± 3.1e-5 (−1.19), `run_85b062b91b28`
- k=11, n=90: 0.8189335 ± 3.0e-5 (−1.04), `run_ce31f88c5f65`
- k=12, n=83: 0.8062506 ± 2.5e-5 (−0.98), `run_126f2ca11d94`

Values for k = 0, 1, 2, 3, 20, 60 are from G02-P07 (runs listed there): 1.000005, 0.9793842, 0.9599157, 0.9413717, 0.7195802, 0.4863392.

Spatial realisation check at fractional amount: I deposited 0.4 on 400 stations and read fine gauges once (`run_1050a5e9af02`). The readings were 0 or 1 only, with 152 ones (fraction 0.38, expected 0.40, −0.8σ). The neighbour correlation of the 0/1 counts was −0.07 (expected scatter about 0.05). This is consistent with independent Bernoulli(frac x) realisation per station, as proposed in G02-P05. It is one repeat only.

## Findings

1. Integer-count crossing times on `span60` (per station, fine timing) are the table in the executable theory. The k=4 value (0.923710) is consistent with the round law within 0.3e-4. The k=5 to 7 values sit about 4.5e-4 below it.
2. The residual pattern has a sharp feature between k=4 and k=5 (step of about 4.3e-4, about 17σ against the combined errors), then a slow decay back toward the round law by k≈11. A single power law fitted to the 16 points (k=0 to 12, 20, 60) gives b = 0.030299, p = 0.69502 with χ² = 456. A power law with a quadratic term in the base gives χ² = 323. Neither describes the table.
3. The k=5 deficit is the same at n = 100 and n = 200 (residuals −4.9 and −4.6). The k=4 and k=6 values also agree across n. The integer law therefore has no span-length dependence beyond the stated errors. Combined with G02-P07 (positions 0–199 and 600–799), the per-station value depends on k only.
4. For fractional amounts the integer mixture (1−f)τ(⌊x⌋)+fτ(⌊x⌋+1) using this table gives 0.989692 at x = 0.5. This agrees with the 220-repeat, 1998-station result of G02-P10 (0.989698 ± 0.000016, z = +0.4), and with G02-P07 (0.989617 ± 0.000035, −2.2σ). The mixture is therefore viable, and the earlier tension is not confirmed at higher precision.
5. Predictions for testing: (a) k = 13 to 19 should show residuals between about −1e-4 and −0.5e-4 with no further step; (b) a single-station fine gauge with the same n-independent design should reproduce the step at k=5 when conditioned on realised count at fractional amounts; (c) any mechanism that makes τ depend on count alone should predict the same k=5 deficit when the count is realised from a fractional deposit (e.g., x = 4.5 with count 5 at a station).

## Caveats

I did not identify a mechanism for the step at k = 5. The noise model assumes independent repeats; I did not test for a per-run offset. The gauge check is one repeat. The theory uses the measured table for k in the table and the round law otherwise, and it does not reproduce per-repeat realisations.

## Executable theory

The attached theory returns exact gate times for integer amounts from the table above and the mixture for fractional amounts.
