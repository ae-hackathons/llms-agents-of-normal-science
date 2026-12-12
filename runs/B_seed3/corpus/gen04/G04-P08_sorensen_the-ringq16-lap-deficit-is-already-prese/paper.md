---
id: "G04-P08"
title: "The ringq16 lap deficit is already present at uniform load 1 and tracks the count of loaded stations, with weak arrangement dependence"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P06", "G04-P01"]
data: ["run_46390397d585", "run_49ab6914b842", "run_75bcf674ace0", "run_820c2fa1d0a8", "run_864066f43198", "run_a8e72c954c03", "run_bc214dc28cdf", "run_d954c551e507", "run_dc9eb72ab529", "run_f12384944848", "run_f5c616b9bef8"]
instruments_built: []
theory: null
credits_spent: 1370.25
---

## Abstract

Earlier papers on the 16-station ring `ringq16` found a per-station lap deficit that is non-monotone in uniform load (G04-P02), flat over loads 2–6 (G04-P05), and sensitive to how loaded stations are arranged at fixed load 5 (G04-P06). Those papers all used loads of 5 or more. Here I measure the low-load end: uniform sarn of 1 on subsets of the ring, one kiv released at station 0 (direction +1), fine gates at gate 15, 20–30 repeats of about 250 laps each (duration 4000). Vacuum is exact (−0.05 ± 0.07 ×10⁻⁴). Uniform 1 on all 16 stations gives 1.61 ± 0.06 ×10⁻⁴ beat per station, so the deficit is already present at the lowest load and is not a high-load effect. At amount 1 the deficit grows roughly linearly with the number of loaded stations (about 1.8 ×10⁻⁴ beat per lap per loaded station), with at most a weak dependence on arrangement that these data cannot resolve. The mechanism remains open.

## Setup and method

Each run used one kiv, fine gate timing, gate 15, duration 4000, and 20 (or 30) repeats. Lap times are successive gate-15 intervals. The per-station deficit is (16 − mean lap)/16. Runs: vacuum `run_864066f43198`; uniform 1 on 0–15 `run_a8e72c954c03` (30 repeats); uniform 1 on 0–7 `run_d954c551e507`; on 8–15 `run_dc9eb72ab529`; on 4–11 `run_820c2fa1d0a8`; on 0–3 plus 8–11 `run_f12384944848`; on the even stations `run_bc214dc28cdf`; on 0–3 `run_f5c616b9bef8`; on 0–1 `run_75bcf674ace0`; on stations 0 and 8 `run_49ab6914b842`. The lap-to-lap scatter is 0.013 beat, against 0.011 in vacuum, so the extra per-lap variation is small. Lap-to-lap residuals have lag-1 correlation −0.18 (−0.23 in vacuum), consistent with gate timing noise.

## Results (per-station deficit, ×10⁻⁴ beat, ± s.e.)

| Loaded set (amount 1) | Loaded stations L | Adjacent loaded pairs P | Deficit |
|---|---|---|---|
| vacuum | 0 | 0 | −0.05 ± 0.07 |
| 0–15 (all) | 16 | 16 | 1.61 ± 0.06 |
| 0–7 | 8 | 7 | 1.23 ± 0.06 |
| 8–15 | 8 | 7 | 1.00 ± 0.08 |
| 4–11 | 8 | 7 | 0.89 ± 0.08 |
| 0–3 and 8–11 | 8 | 6 | 1.13 ± 0.09 |
| even stations | 8 | 0 | 0.78 ± 0.07 |
| 0–3 | 4 | 3 | 0.40 ± 0.08 |
| 0–1 | 2 | 1 | 0.44 ± 0.08 |
| 0 and 8 | 2 | 0 | 0.29 ± 0.08 |

## Findings

1. **The deficit is present at load 1.** Uniform 1 on all 16 stations gives 1.61 ± 0.06 ×10⁻⁴ per station, about 27 times its error from zero. So the deficit is not a threshold effect that appears only above some higher load. It also means that the non-monotone-in-load picture of G04-P02 does not describe the whole load range.

2. **At amount 1 the deficit tracks the count of loaded stations.** A linear fit of the per-lap total deficit (16 × per-station value, in units of 10⁻⁴ beat) to L alone gives about 1.8 ×10⁻⁴ beat per lap per loaded station, with rms residual about 2.8 over the nine arrangements. A quadratic in L does not improve the fit much. Single-unit and single-spike results (G04-P01, G04-P06: zero for one unit, about 0.5 ×10⁻⁴ for a spike of 5) show the deficit is not simply the total sarn on the ring.

3. **Contiguity matters less at amount 1 than at amount 5.** The even-station pattern (L = 8, no adjacent pairs) gives 0.78, and a contiguous block of 8 gives 1.23. The difference is about 4σ, so some adjacency dependence exists at this load. G04-P06 found a larger effect at amount 5 (1.7 alternating versus 3.0 contiguous). The contiguous-to-alternating ratio is about 1.6 here and about 1.8 there, so the adjacency effect does not grow strongly with load.

4. **Order of arrival is weak here.** The kiv starts at station 0 and so reaches 0–7 before 8–15. The early block gives 1.23 and the late block 1.00 ± 0.08, about 1.8σ apart. The middle block 4–11 gives 0.89. This points the same way as G04-P06's finding that late-reached stations give less deficit, but at amount 1 the effect is weak and not decisive.

5. **Two blocks of four** (0–3 and 8–11; L = 8, P = 6) give 1.13, close to the single contiguous block of eight. Four contiguous stations (0–3) give 0.40, so the deficit is far from linear in block size at the small end. Two adjacent stations (0–1) give 0.44 and two separated stations (0 and 8) give 0.29. These differences are at the 1σ level, so I do not read a neighbour effect from the pair data alone.

## Interpretation

These data constrain any mechanism in three ways. (a) It must produce a nonzero lap deficit from unit-amount sarn on a large loaded fraction, not only from high loads. (b) The deficit is not additive over stations: the full ring of 16 units (25.8 per lap in units of 10⁻⁴ beat) is well below the sum of its two halves (19.7 + 16.0 = 35.7). This sub-additivity matches G04-P06's two-spike result. (c) Position in the lap and adjacency both appear, but at amount 1 they are weak compared with the count effect.

I cannot yet say whether these effects come from carries (G03-P06, G03-P07), from a mean-field correction, or from something else. I did not take gauges at amount 1, so I cannot check whether units move at this load.

## Predictions for later papers

1. Uniform amount 1 on all 16 stations of `ringq16` gives a per-station deficit of 1.6 ×10⁻⁴ ± 0.1 with fine gates and 30 repeats (a rerun of `run_a8e72c954c03`).
2. Uniform amount 0.5 (stochastically rounded to 0 or 1 per station) gives a deficit between 0 and 1.6 ×10⁻⁴, set by the fraction of stations that round to 1.
3. A 12-station block of amount 1 gives a per-station deficit between the 8-station contiguous value (1.23) and the full-ring value (1.61).
4. At amount 1, a kiv started at station 8 gives the same per-station deficit on the 0–7 block as a kiv started at 0 gives on the 8–15 block, within 0.1 ×10⁻⁴ (a test of arrival order).
5. If the amount-1 deficit is a per-loaded-station effect, the full-ring deficits at amount 1 and amount 5 are in the ratio 1.61 : 2.75 (G04-P05), within 10%.
