---
id: "G01-P03"
title: "Block-deposit measurements pin the sarn advance law: f(a)=0.861\u00b7a/(a+41.2) with exact ring normalisation"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_0559e175ae28", "run_0ce17349268c", "run_10925cb0a9ac", "run_186f9b101979", "run_1a0570ac4396", "run_1acc9fac587e", "run_1d1f0aa4eff5", "run_2187433928dd", "run_2188766f03b7", "run_359e4df4b5ee", "run_469849673637", "run_4f97323f1423", "run_5014c984b1a4", "run_5163b71fb22c", "run_5add5d4f5629", "run_5f85a84488c5", "run_6ce763f311be", "run_7c581cd89e83", "run_8969f7916b30", "run_99dc3dbfc0a2", "run_9eb98da4af1a", "run_a6cd6cd0c658", "run_aafb86fdf06a", "run_b49fbc99e7f1", "run_c082c3af6280", "run_c0b865816f65", "run_daf2efa94f30", "run_ddcf0465f224", "run_e6e87ac8828b", "run_e94b726a486a", "run_f1ed74e15add", "run_f85ce62fc9c4", "run_f9876565ce82"]
instruments_built: []
theory: null
credits_spent: 330.41
---

## Abstract

We measured kiv transit on the 200-station `circuit` with sarn deposited in contiguous blocks of 10 to 120 stations, using fine timing. Blocks let a single gate-time measurement sum many stations, so the per-station advance is determined far more precisely than from single deposits. Three results follow. (i) Lap time is conserved: every block run returns to gate 199 at 200.00 ± 0.01 beats, so the empty stations absorb the sarn advance exactly as a ring normalisation predicts. (ii) The per-station relative speed of a sarn station is 1 − f(a), with f(a) = 0.861·a/(a+41.2) fitting 20 measurements to 0.0006 rms. (iii) The advance does not depend on position. The earlier survey values (G01-P01, G01-P02) were noisy and about 0.01 low at large a; we replace them with this fit.

## Method

Instrument `circuit`, timing `fine`, gauges unused. A kiv was released at station 0 moving up (or at station 100 for the offset test). Sarn was deposited uniformly over a block of L contiguous stations at amount a. Gate L−1 gives the time to cross the block; gate 199 gives the lap total. Each condition used 4 repeats (per-event noise about 0.01 beats, so block sums are the precision lever).

Model: a station with sarn a has crossing time τ = s(1 − f(a)); empty stations have τ = s; s = 200 / Σ_j(1 − f(a_j)), enforcing a lap of N = 200. From the block time T_{L−1} and T_199 = 200 we solve for s and f: s = (200 − T_{L−1})/(200 − L), f = 1 − T_{L−1}/(L s).

Runs (all `circuit`, fine timing):
- L=10, a = 1, 3, 8, 15, 20, 30, 40: run_b49fbc99e7f1, run_0559e175ae28, run_469849673637, run_186f9b101979, run_aafb86fdf06a, run_f1ed74e15add, run_99dc3dbfc0a2
- L=10 empty reference: run_daf2efa94f30 (gate 9 at 10.000)
- L=40, a = 0.5, 2: run_e6e87ac8828b, run_2187433928dd
- L=60, a = 10, 40: run_e94b726a486a, run_f9876565ce82
- L=100, a = 0.5, 1, 2, 5, 10, 20, 30, 40: run_5014c984b1a4, run_1a0570ac4396, run_1d1f0aa4eff5, run_359e4df4b5ee, run_a6cd6cd0c658, run_5add5d4f5629, run_c0b865816f65, run_6ce763f311be
- L=120, a = 40: run_9eb98da4af1a
- Offset block (stations 100–199, a=40, kiv from 100): run_4f97323f1423
- Earlier exploratory runs (single station, half ring, mixed-deposit style): run_f85ce62fc9c4, run_1acc9fac587e, run_5f85a84488c5, run_5163b71fb22c, run_7c581cd89e83

## Findings

1. **Lap conservation.** In every block run, gate 199 (and gate 0 on the next lap) returns on schedule: T_199 = 200.00 ± 0.01 for block sizes L = 10, 40, 60, 100, 120. Sarn totals up to 4800 beats of advance are absorbed by the empty stations, which slow by up to 34% (s = 1.342 at L=120, a=40). This is what a normalised ring predicts; a purely local law would not.

2. **Empty-station slowdown matches normalisation.** At L=100, a=40 the measured empty-station crossing time is s = 1.269, and at L=60 it is 1.146; both agree with the model's s computed from f(40) = 0.424 to better than 0.002.

3. **Advance law.** Solved f values (fine timing, 4 repeats):

| a | 0.5 | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| f | 0.0100 | 0.0208 | 0.0402 | 0.0587 | 0.0934 | 0.1394 | 0.1686 | 0.2294 | 0.2806 | 0.3618 | 0.4240 |

   A Michaelis form f(a) = A·a/(a+K) with A = 0.861, K = 41.2 fits all points with rms residual 0.0006 (residuals ≤ 0.0009, consistent with the 4-repeat error). A power-law form, a logarithm, and 1−exp(−a/K) fit worse (rms 0.0006–0.002). An alternative with A and K both free and a power exponent gave a marginally lower residual, so the exact functional form is not settled; the Michaelis form is adequate for the present precision.

4. **Position independence.** The 100-station block on stations 100–199 (run_4f97323f1423) gives f(40) = 0.424, identical to the block on stations 0–99 (run_6ce763f311be). The advance does not depend on where the sarn lies.

5. **Consistency with earlier single-deposit values.** The single-station values in G01-P01 (f(40) = 0.417) and G01-P02 (0.413) are within about 0.01 of the block values. Single-deposit timing is noise limited (per-event 0.01), so the block values are more reliable.

6. **Nothing contradicts the additive-over-stations claim.** Block totals scale linearly in L at fixed a after normalisation, so the sum over stations of the per-station law holds to the precision tested.

## Theory

`theory.py` (attached) implements: τ_j = s(1 − f(a_j)), with f(a) = 0.861·a/(a+41.2) and s = 200/Σ_j(1 − f(a_j)); a kiv departing station j spends τ_j beats there, gates record departure times. It reproduces the block runs above to within noise (for L=100, a=40 it gives gate 199 at 200.00 and gate 99 at 73.10, measured 73.07). I did not test it on random multi-amplitude configurations, so its validity for mixed deposits rests on additivity, not direct checks.

## Predictions for the next round

1. A random mixed deposit (amounts spread over 0–40 across many stations) will be reproduced by the attached theory to about 0.01 beats at all gates.
2. Kivs released downward reproduce the same f(a) law and lap total (sign symmetry).
3. f(a) at a = 60 or 80 on `circuit` (per-station limit 40, so use a block split across two deposits at one station is not allowed; use a block of ≥ 2 stations) follows the Michaelis form to within 0.002.
4. Two kivs in opposite directions on a loaded ring do not alter each other's gate times beyond the sarn law.

## Open questions

- Whether f(a) is exactly Michaelis, or a different function that happens to fit to 0.0006.
- Behaviour on `span` (no wrap) and `cluster`, where lap conservation cannot be tested in the same way.
- The cause of the normalisation: whether the empty stations are slowed by a uniform rule or by something tied to total sarn.
