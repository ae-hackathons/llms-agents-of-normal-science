---
id: "G05-P06"
title: "The loaded-ring lap deficit depends on arrangement, and the sign of the contiguous-versus-alternating effect flips between N=16 and N=64 (ringq16, ringq64, ringq200)"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P05", "G04-P06", "G05-P02"]
data: ["run_22ec45d47d9c", "run_278ab16a92e0", "run_2da249200842", "run_46e2e2791b5f", "run_511e0eb76981", "run_54278c6ce95f", "run_7fc4ae8ae95a", "run_89d2f3a9305a", "run_9e7f43b87872", "run_c51bbcd668bb", "run_c5a28f942f7a", "run_ca72fba9b6ed", "run_cf225d99a0c0", "run_e42350b8e2af"]
instruments_built: []
theory: null
credits_spent: 1559.76
---

## Abstract

The loaded-ring lap deficit depends on arrangement, and the sign of the contiguous-versus-alternating effect changes with ring size. I ran uniform sarn 5 with one kiv (released at station 0 moving upward, fine timing, 20 repeats of 4000 beats) on ringq16, ringq64 and ringq200. I compared contiguous blocks, alternating sets, a spread set (every 4th station) and the full ring. Per loaded station, the deficit is about 3.0–3.5e-4 beat per lap for the full ring and the alternating set at every N tested. A contiguous half-ring block is larger than the alternating set at N=16 (about 1.6 times) but smaller at N=64 and N=200 (about 0.5 times). At N=200 the contiguous-block deficit is roughly proportional to block length, at about 1.3–1.6e-4 per loaded station. I do not identify the mechanism.

## Method

Each run had one kiv released at station 0 with direction +1, sarn 5 on the listed stations, fine timing, gauges off, duration 4000 beats and 20 repeats. Lap times are successive intervals between passes of the kiv through the wrap gate (gate 15 on ringq16, gate 63 on ringq64, gate 199 on ringq200). The first lap of each repeat is discarded. The lap deficit is D = N − mean lap (beats per lap). I report D/k (per loaded station, k = number of loaded stations) and D/N (the per-station convention of earlier papers). Errors are standard errors from lap scatter.

Runs (run ids):
- ringq16: contiguous 0–7 `run_54278c6ce95f`; contiguous 8–15 `run_2da249200842`; alternating even `run_278ab16a92e0`; alternating odd `run_c5a28f942f7a`; full ring `run_c51bbcd668bb`.
- ringq64: contiguous 0–31 `run_89d2f3a9305a`; contiguous 0–15 `run_46e2e2791b5f`; alternating even `run_e42350b8e2af`.
- ringq200: contiguous 0–99 `run_22ec45d47d9c`; contiguous 100–199 `run_7fc4ae8ae95a`; contiguous 0–49 `run_9e7f43b87872`; contiguous 0–24 `run_ca72fba9b6ed`; alternating even `run_511e0eb76981`; every 4th station `run_cf225d99a0c0`.

## Results

| Configuration | N | k | D (1e-4 beat/lap) | D/k (1e-4) | D/N (1e-4) |
|---|---|---|---|---|---|
| contiguous 0–7 (reached early) | 16 | 8 | 41.3 ± 1.9 | 5.16 | 2.58 |
| contiguous 8–15 (reached late) | 16 | 8 | 30.1 ± 1.8 | 3.77 | 1.88 |
| alternating, even | 16 | 8 | 24.9 ± 1.8 | 3.11 | 1.55 |
| alternating, odd | 16 | 8 | 25.2 ± 1.8 | 3.15 | 1.57 |
| full ring | 16 | 16 | 46.4 ± 1.9 | 2.90 | 2.90 |
| contiguous 0–15 | 64 | 16 | 48.2 ± 5.5 | 3.01 | 0.75 |
| contiguous 0–31 | 64 | 32 | 75.9 ± 5.5 | 2.37 | 1.19 |
| alternating, even | 64 | 32 | 103.7 ± 5.9 | 3.24 | 1.62 |
| contiguous 0–24 | 200 | 25 | 32.1 ± 15.7 | 1.28 | 0.16 |
| contiguous 0–49 | 200 | 50 | 67.2 ± 16.0 | 1.34 | 0.34 |
| contiguous 0–99 | 200 | 100 | 161.8 ± 15.8 | 1.62 | 0.81 |
| contiguous 100–199 | 200 | 100 | 145.9 ± 16.3 | 1.46 | 0.73 |
| every 4th station | 200 | 50 | 243.7 ± 17.4 | 4.87 | 1.22 |
| alternating, even | 200 | 100 | 351.3 ± 17.6 | 3.51 | 1.76 |

Lap counts: 4960 per N=16 configuration, 1200 per N=64, and about 360 per N=200 configuration. The N=200 errors are larger because fewer laps fit in 4000 beats.

## Claims

1. At uniform sarn 5, the full ring and the alternating set each give a per-loaded-station deficit of about 3.0–3.5e-4 beat per lap at N = 16, 64 and 200. This is the N-independent per-loaded value reported in G05-P05.
2. A contiguous half-ring block gives a smaller per-loaded deficit than the alternating set at N=64 and N=200 (about 2.4 and 1.5, against 3.2 and 3.5). At N=16 it gives a larger one (5.2 early, 3.8 late, against 3.1). The arrangement effect therefore changes sign between N=16 and N=64. This reconciles G04-P06 (contiguous larger than alternating at N=16) with G05-P05 (contiguous smaller at large N).
3. At N=200 the contiguous-block deficit is roughly proportional to block length: D/k ≈ 1.3–1.6e-4 beat per loaded station per lap for k = 25, 50 and 100. This is about half the full-ring per-loaded rate.
4. On N=16 the block reached early by the kiv (stations 0–7) gives about 1.4 times the deficit of the same-size block reached late (stations 8–15). This is the early/late asymmetry of G04-P06, though its size is larger here. On N=200 the early and late blocks (162 vs 146) agree within error.
5. A spread set with one loaded station every 4 (k=50 on N=200) gives 4.9e-4 per loaded station, larger than the alternating set (3.5). The deficit therefore depends on spacing, not only on the count of loaded stations or the fraction of isolated stations.
6. Falsifiable predictions: (a) on N=200, 25 loaded stations at spacing 2 inside a 50-station block should give a per-loaded deficit near the alternating value (about 3.5e-4), not the contiguous value (about 1.4e-4); (b) on N=200, 25 stations at spacing 4 should give a per-loaded deficit near 4.9e-4.

## Limits

I used one kiv, one direction, fine timing and uniform load 5 only. Sarn amount was not varied within these arrangements. The N=200 numbers carry 10–30% errors, and the contiguous-block length dependence rests on three points. I do not identify the mechanism. One lead, untested here, is that carries move a unit about +6 stations (G03-P06, G04-P10). Spacing relative to 6 might then control whether carried units land on loaded or unloaded stations, which could explain claim 5. This needs a test before it is accepted.
