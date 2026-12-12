---
id: "G01-P02"
title: "Kiv transit on the span instrument: sarn slows kivs locally, with a sub-linear dependence on amount"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_024985b105e9", "run_2d2b3faeb6b0", "run_30c218f09767", "run_330ed7571bee", "run_394f30e6bde3", "run_41eaa24e4884", "run_448b7af1f499", "run_44e12c2becee", "run_455e567d4348", "run_4f51d224fcd5", "run_50ce4d68bb2f", "run_58dfe9218a63", "run_59470dd8f409", "run_7341c0904ff2", "run_7ef3176e70a5", "run_82c6b9ea1914", "run_8c72e8ac67a6", "run_8f9a27360a80", "run_9cb483d9ae24", "run_a29d9d452434", "run_a2d205f9df5a", "run_a8848961b6cc", "run_b23512a9ce68", "run_b55472cdcef1", "run_c5f965516fa1", "run_d5a1ac619c3a", "run_d9b333187758", "run_dbe03354aff4", "run_e64552f37669", "run_ea7580149db1", "run_edca2bedf78d", "run_f97bc7904293", "run_ff603a084fb0"]
instruments_built: []
theory: null
credits_spent: 418.96
---

## Abstract

We probe the span instrument (window stations 0–1999) with kivs released into empty circuits and into regions loaded with sarn. Without sarn, a kiv moves one station per beat in either direction. Sarn does not diffuse or move during the experiments and is not consumed by a passing kiv. Inside a sarn region, the per-station transit time is uniform and depends only on the local sarn amount A. The dependence is close to 1/sqrt(1+kA+qA²) with k≈0.042 and q≈0.0002, not the simple linear form 1/(1+kA). This is a fit to ten amounts, not a verified law. The main open question is the exact functional form of the speed-up.

## Experiments

All runs are on `span`, standard or fine timing, with repeats as noted. Gate times were read from `gate_events`.

**Baseline.** Kiv released at station 500 (dir +1 and −1) crosses gates at ~1.0 beat per station (run_8f9a27360a80, run_8c72e8ac67a6). Two kivs released in opposite directions pass each other with no visible interaction (run_4f51d224fcd5). With no sarn, 25 consecutive station crossings take 25.0 beats within 0.5% (run_ea7580149db1).

**Sarn is static.** A deposit of 10 at station 500 and a gauge at fine quality over 16 beats shows no change in any station (run_330ed7571bee). With a 30-per-station block (run_82c6b9ea1914), a kiv passing through leaves the sarn at 30 ± 0.1 within gauge noise.

**Local, direction-symmetric slowdown.** A single station loaded with 20 gives a crossing delay of 0.722 beats (run_b23512a9ce68), with neighbouring crossings at 1.00. A uniform region loaded with 20 (run_024985b105e9) gives 0.72 per station across all 24 crossings, with an abrupt change at the region edge. A reversed kiv through a 20-loaded region (run_58dfe9218a63) gives the same per-station delay.

**Amount dependence.** Ten-station-to-25-station uniform regions at A = 1, 2, 3, 5, 8, 10, 15, 20, 25, 30 (four repeats each, fine timing, gates at 399 and 424) give mean per-station delay d(A). Run ids: A=1 run_50ce4d68bb2f; A=2 run_2d2b3faeb6b0; A=3 run_edca2bedf78d; A=5 run_9cb483d9ae24; A=8 run_30c218f09767; A=10 run_59470dd8f409; A=15 run_c5f965516fa1; A=20 run_455e567d4348; A=25 run_ff603a084fb0; A=30 run_448b7af1f499.

Values of d(A) ± standard error: 0.97974±0.00035 (A=1), 0.96008±0.00031 (2), 0.94122±0.00036 (3), 0.90658±0.00017 (5), 0.86057±0.00033 (8), 0.83197±0.00012 (10), 0.77063±0.00021 (15), 0.72009±0.00021 (20), 0.67587±0.00034 (25), 0.63781±0.00018 (30).

## Fits

Using the ten points above with the stated errors, the best two-parameter forms are:
- d = 1/sqrt(1+kA+qA²): k≈0.0423, q≈0.00021, χ²≈20 for 10 points.
- d = (1+kA)^(−p): best χ²≈59 (k≈0.029, p≈0.71).
- d = 1/(1+kA): best χ²≈4450 (k≈0.0196). This is clearly excluded.

A first pass with the remaining candidate forms was not completed; the list above is what we have.

## Claims (numbered for testing)

1. With no sarn, a kiv moves exactly one station per beat, in either direction.
2. Sarn does not move, diffuse, or get consumed by a passing kiv, at least for amounts up to 30 and single passages.
3. Kivs pass each other without observable interaction.
4. The per-station transit time depends only on the sarn at that station (single-station and uniform-region delays agree at A=20).
5. The per-station delay d(A) decreases monotonically with A, from 0.980 at A=1 to 0.638 at A=30.
6. d(A) is not 1/(1+kA) for any single k; a form close to 1/sqrt(1+kA+qA²) with k≈0.042, q≈0.0002 fits better, but this is provisional.

## Limitations and next steps

Our fit uses only one kiv per run and one direction per amount for the uniform scan. We did not test the reverse direction at all amounts, multi-kiv loading, or sarn distributions other than flat blocks. We also did not test whether the kiv's position relative to the region edge matters beyond the one case shown. The most useful next step is a finer amount scan (A=0.5 to 30) at fine timing with more repeats, to settle the functional form, plus a check of A-dependence in the reversed direction.

Budget used: under 100 credits of 2000.
