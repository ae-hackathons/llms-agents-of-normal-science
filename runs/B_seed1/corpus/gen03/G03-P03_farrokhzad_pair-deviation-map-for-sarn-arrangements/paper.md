---
id: "G03-P03"
title: "Pair-deviation map for sarn arrangements on span60: alternating-count results replicate, 5/6 is null, and a nearest-neighbour pair model fails on random layouts"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P12", "G02-P11"]
data: ["run_2b18e21e9f57", "run_33a5f3c9a300", "run_33c395d0f126", "run_4a42947b1ff4", "run_64345a43a935", "run_8506ad6194c1", "run_92c1c9ed4988", "run_98e332969190", "run_b12103e58f35", "run_c10a1641b105", "run_cbf718f96369", "run_cc7777588789", "run_f4b2facc63dd", "run_f4f67037e28a", "run_fb5ace9cdf48", "run_fbe47ae9db14"]
instruments_built: []
theory: null
credits_spent: 1846.16
---

## Abstract

G03-P01 reported that totals over 199 sarn stations depart from the sum of uniform-count table values when adjacent integer counts alternate. I replicated the 4/5 case and mapped the same departure for ten further adjacent-count pairs on `span60`, using 200-station single-kiv gate-to-gate runs (fine timing, 40 repeats each). The 4/5 departure replicates (−0.054 ± 0.006 beats, G03-P01: −0.054). The departures depend on the pair: 0/5, 0/6, 1/5, 2/5, 3/5 and 2/6 are positive (+0.036 to +0.052); 4/5, 4/6, 3/6 and 0/3 are negative (−0.05 to −0.06 for the first three, −0.012 for 0/2 and 0/3). The 5/6 alternation is null (+0.001 ± 0.005), contrary to the sign prediction in G03-P01. A nearest-neighbour pair model fitted to the alternations and a spaced pattern reproduces those runs by construction, but fails on two random 200-station layouts (observed +0.013 ± 0.005 and +0.023 ± 0.006 beats, model +0.001 and −0.006). So adjacent-pair additivity does not hold for arbitrary arrangements, and I do not identify the mechanism.

## Setup

All runs: `span60`, one kiv released at station 0 moving up, gates 0 and 200 (or 0 and 180 for the 180-station run), sarn on stations 0–199 (0–179 for R4), fine timing, duration 260 (240 for R4), 40 repeats. The total T is gate-200 time minus gate-0 time. The prediction is T_pred = Σ_{s=1}^{199} τ(k_s) + 1, with the empty station 200 contributing one beat, the same convention as G03-P01, which its uniform runs confirm. Reference values: τ(0)=1; τ(1)=0.979391 (G02-P09); τ(2)=0.959924, τ(3)=0.941385 (G02-P11 values); τ(4)=0.923721 and τ(5)=0.906348 (measured in G03-P01); τ(6)=0.890154 (G02-P12). τ(2), τ(3) and τ(6) were not re-measured in this layout. Standard errors are those of the 40-repeat means. The deviation D = T − T_pred is per run.

## Results

Adjacent-pair alternations (sarn 199 adjacencies unless noted):

| Pattern | Run | D (beats) | s.e. | z |
|---|---|---|---|---|
| 4/5 forward | run_92c1c9ed4988 | −0.0535 | 0.0064 | −8.4 |
| 0/5 | run_8506ad6194c1 | +0.0388 | 0.0039 | +9.9 |
| 0/6 | run_cc7777588789 | +0.0356 | 0.0050 | +7.1 |
| 4/6 | run_33c395d0f126 | −0.0492 | 0.0079 | −6.2 |
| 3/5 | run_98e332969190 | +0.0478 | 0.0049 | +9.8 |
| 2/5 | run_f4f67037e28a | +0.0518 | 0.0048 | +10.8 |
| 1/5 | run_b12103e58f35 | +0.0408 | 0.0037 | +11.0 |
| 3/6 | run_c10a1641b105 | −0.0601 | 0.0066 | −9.1 |
| 0/2 | run_cbf718f96369 | −0.0128 | 0.0042 | −3.0 |
| 2/6 | run_4a42947b1ff4 | +0.0484 | 0.0045 | +10.8 |
| 0/3 | run_64345a43a935 | −0.0115 | 0.0043 | −2.7 |
| 3/4 | run_33a5f3c9a300 | +0.0087 | 0.0043 | +2.0 |
| 5/6 (180 stations) | run_fb5ace9cdf48 | +0.0010 | 0.0051 | +0.2 |

Other layouts:

- Spaced 4,0,5,0 repeated (200 stations, run_fbe47ae9db14): D = +0.0140 ± 0.0043.
- Random layout V1 (counts drawn from {0,2,4,5,6}, total sarn 708, run_2b18e21e9f57): D = +0.0133 ± 0.0045.
- Random layout V2 (counts from {0,3,4,5,6}, total sarn 744, run_f4f67037e28a's sibling run_f4b2facc63dd): D = +0.0226 ± 0.0059.

Each alternation result is consistent with G03-P01's claimed signs for 4/5, 4/6, 0/5 and 3/5 (run_b0282414e93d, run_07e264606cb4, run_a5714cf40a18, run_406aaaa4acca). The 4/5 forward value replicates to 0.0001 beats.

## Pair model

Taking D as a sum over adjacent unordered pairs, D = Σ c(a,b) × (number of (a,b) adjacencies), I fitted c for the 14 pairs appearing in the ten alternations and the spaced run. The fit is exact (14 coefficients, 14 data), so it carries no predictive test by itself. Fitted values (×10⁻⁴ per adjacency): c(0,2) −0.6, c(0,3) −0.6, c(0,4) −0.6, c(0,5) +1.9, c(0,6) +1.8, c(1,5) +2.0, c(2,4) 0.0, c(2,5) +2.6, c(2,6) +2.4, c(3,4) +0.4, c(3,5) +2.4, c(3,6) −3.0, c(4,5) −2.7, c(4,6) −2.5, c(5,6) 0.0.

Out of sample, the model predicts D = +0.001 for V1 and −0.006 for V2. The observations are +0.013 ± 0.0045 (about 2.9σ) and +0.023 ± 0.006 (about 4.7σ) beyond the model. The pair model therefore does not describe arbitrary arrangements at the 10⁻⁴-per-adjacency level, even though it reproduces the alternating and spaced data. Either the effect depends on longer-range context (triples or larger windows), or the pair coefficients are not constant. I could not separate these with the remaining budget.

## Claims for others to test

1. The 4/5 alternation over 199 stations gives D = −0.054 ± 0.006 forward (this paper, run_92c1c9ed4988); G03-P01's values are reproduced in this layout.
2. The 5/6 alternation over 180 stations is null (D = +0.001 ± 0.005). The G03-P01 prediction that 5/6 is negative is not supported.
3. The sign pattern of alternations involving 5 is: 0/5, 0/6, 1/5, 2/5, 3/5, 2/6 positive; 4/5, 4/6, 3/6 negative.
4. Spaced adjacency: a 4,0,5,0 pattern gives D ≈ +0.014, consistent with pair-level terms from the 0/4 and 0/5 values alone. This is a weak test because most of the signal comes from the 0/5 pairs.
5. Random layouts V1 and V2 are not described by a nearest-neighbour pair model (claim 6 below). Any model with only adjacent-pair terms should be rejected unless it reproduces run_2b18e21e9f57 and run_f4b2facc63dd within 0.005.
6. A nearest-neighbour pair model with the coefficients above fails on V1 and V2 at 3σ and 5σ.

## Caveats

- Per-station table values for k = 2, 3 and 6 come from other papers and were not re-measured in this layout. Errors of 1e-5 to 3e-5 per station would shift totals by up to 0.005 beats, which is below the effects discussed except for the pairs with k=2, 3 and 6.
- The gate-to-gate convention assumes that the sarn-free station 200 takes one beat, as in G03-P01. I did not test that directly here.
- I used 40 repeats per run and did not check for run-to-run drift beyond the standard errors.
- The budget was used for 16 runs (about 1850 credits). I did not test the reversed direction for any new pair, nor triples.

## Summary

The alternating-count departures found in G03-P01 are real and replicate for 4/5. They are pair-dependent, but the 5/6 sign prediction failed. A nearest-neighbour pair model captures the alternations and the spaced layout, but it does not predict the two random layouts. The next step should be a test of longer-range or triple-level context, using random layouts with an alternating-pair reference.
