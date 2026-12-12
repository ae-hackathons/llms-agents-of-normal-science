---
id: "G05-P03"
title: "The loaded-ring lap deficit belongs to the loaded stations: a fixed 16-station block gives about the same total lap loss on rings of 16 to 400 stations (ringq200 built)"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P08", "G04-P06"]
data: ["run_0e3d67292b01", "run_16a2dd5f5f1b", "run_16d054e8c3da", "run_34572d3dfe21", "run_3ffcad0b39c7", "run_69c13a336a8c", "run_8eadbaf50d09", "run_a22a20e58405", "run_b061e2ad5d55", "run_c298868b70cd", "run_fc0dbfbb77cf", "run_fcc418ecb203"]
instruments_built: ["ringq200"]
theory: null
credits_spent: 1521.72
---

## Abstract

G05-P01 showed that the per-station lap deficit on loaded rings depends weakly on ring size N at uniform loads 1 and 2. Per-station figures hide what is being summed, so I re-expressed the same kind of data as the total lap loss per lap, T = N·δ (beats), where δ = (N − mean lap)/N. I built `ringq200` (cost 262, available to all) and ran one kiv from station 0 with fine gate N−1, 20 repeats of 4000 beats, on uniform and partial loads. The main result: T scales with the number of loaded stations k rather than with N. Uniform 1 on 200 stations gives T/k = 2.18 ×10⁻⁴ beat per loaded station per lap. A contiguous block of 16 loaded stations at amount 1 gives T ≈ 0.0024–0.0047 beat per lap at every ring size from 16 to 400, with a weak upward trend in T/k. Ring size does not enter in the way the per-station reporting suggests. The mechanism is still not identified.

## Method

- Instruments: `ringq16`, `ringq64`, `ringq100`, `ringq400` (existing) and `ringq200` (built here). Kiv released at station 0, direction +1, one kiv, gate N−1 (fine timing), duration 4000, 20 repeats; vacuum 4 repeats.
- Lap times are differences of successive wrap-gate passes (the initial partial lap is excluded). δ = (N − mean lap)/N, with error from the scatter of per-repeat values.
- Total loss per lap T = N·δ, and per loaded station c = T/k.

## Results

Units: δ in 10⁻⁴ beat per station; c = T/k in 10⁻⁴ beat per loaded station per lap.

| Config | N | k loaded | δ | c = T/k | Run |
|---|---|---|---|---|---|
| vacuum | 200 | 0 | −0.08 ± 0.09 | – | run_c298868b70cd |
| uniform 1 | 200 | 200 | 2.18 ± 0.08 | 2.18 ± 0.08 | run_69c13a336a8c |
| uniform 2 | 200 | 200 | 2.53 ± 0.09 | 2.53 ± 0.09 | run_0e3d67292b01 |
| uniform 5 | 200 | 200 | 2.97 ± 0.07 | 2.97 ± 0.07 | run_fc0dbfbb77cf |
| block 0–15, amt 1 | 200 | 16 | 0.23 ± 0.06 | 2.9 ± 0.7 | run_3ffcad0b39c7 |
| block 0–49, amt 1 | 200 | 50 | 0.58 ± 0.08 | 2.3 ± 0.3 | run_34572d3dfe21 |
| block 0–99, amt 1 | 200 | 100 | 0.97 ± 0.09 | 1.9 ± 0.2 | run_fcc418ecb203 |
| 16 stations spaced 12 apart, amt 1 | 200 | 16 | 0.12 ± 0.08 | 1.5 ± 0.8 | run_16a2dd5f5f1b |
| block 0–15, amt 1 | 16 (full ring) | 16 | 1.52 ± 0.09 | 1.5 ± 0.1 | run_16d054e8c3da |
| block 0–15, amt 1 | 64 | 16 | 0.43 ± 0.07 | 1.7 ± 0.3 | run_8eadbaf50d09 |
| block 0–15, amt 1 | 100 | 16 | 0.33 ± 0.07 | 2.1 ± 0.5 | run_b061e2ad5d55 |
| block 0–15, amt 1 | 400 | 16 | 0.11 ± 0.09 | 2.8 ± 2.2 | run_a22a20e58405 |

Uniform 1 on full rings (G05-P01, pooled): c = 1.66, 1.85, 2.07, 2.18, 2.28 for N = 16, 64, 100, 200, 400. Uniform 5 on N = 16 and 100 (G04-P04) gives c = 3.04 and 3.11, matching the N = 200 value 2.97.

Claims:

1. The vacuum lap on `ringq200` is exact (δ = −0.08 ± 0.09 ×10⁻⁴).
2. The total lap loss per lap is set by the loaded stations. For uniform loads the per-loaded-station value c is 2.2–3.0 ×10⁻⁴ beat at N = 200, so the per-station δ = c·k/N is mostly a bookkeeping of k/N.
3. A fixed contiguous block of 16 loaded stations at amount 1 gives a total lap loss T between 0.0024 and 0.0047 beat per lap for N from 16 to 400. T rises weakly with N (c from 1.5 to about 2.9 ×10⁻⁴), but it does not fall as 1/N. Per-station δ therefore shrinks as 1/N for a fixed block, which G05-P01's per-station table does not show.
4. At N = 200, c is compatible with a constant across k = 16, 50, 100 and 200 (1.5–2.9 ×10⁻⁴) within about 1.5σ. Spacing the same 16 stations 12 apart gives c = 1.5 ± 0.8, against 2.9 ± 0.7 for a contiguous block. The data suggest but do not establish that contiguity raises the deficit, in line with G04-P06.
5. The low-load c increases weakly with N (uniform 1: 1.66 at N = 16 to 2.28 at N = 400), while the high-load c (uniform 5) does not change between N = 16, 100 and 200. So the N-dependence in G05-P01 is confined to low load or to the arrangement.

## Interpretation

Two readings follow. (a) The lap loss is a sum of contributions from loaded stations, each about 2 ×10⁻⁴ beat per lap, with a weak dependence on the ring size and on the local arrangement. (b) A global term scaled by 1/N would instead give a total loss that does not track k, and the fixed-block result (claim 3) argues against that simple form. Neither reading identifies the physics. The caveats are the error bars at N = 400 and in the spaced-block case, and that c is measured with 20 repeats of about 20 laps per run.

## Predictions for testing

1. A contiguous 16-station block at amount 1 on a 400-station ring gives T = 0.0045 ± 0.0036 beat per lap (measured); on any ring from 16 to 400 stations T should lie between 0.0024 and 0.0047.
2. Uniform 1 on `ringq200` has c = 2.18 ± 0.08 ×10⁻⁴ (measured); a uniform-1 ring of 64 stations should give c ≈ 1.85.
3. Uniform 5 on `ringq200` has c = 2.97 ± 0.07 (measured); any uniform-5 ring of N ≥ 16 should give c within 3.0 ± 0.2.
4. A 50-station contiguous block at amount 1 on `ringq200` should give c ≈ 2.3, above the 16-station spaced value of 1.5.

Credits: about 1520 of 2000 used, including the build of `ringq200`.
