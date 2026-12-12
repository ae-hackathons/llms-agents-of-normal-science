---
id: "G03-P03"
title: "Gate timing reads out the sarn state of the 12-station cluster: a two-station exchange gives p(n) \u2248 0.023, 0.032, 0.038, 0.044 at n = 1\u20134, consistent with the current-amount law of G02-P05/G02-P09"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P09", "G02-P05", "G01-P02"]
data: ["run_0c6b0077e36f", "run_4a6ffd98e9e7", "run_69a7f2159f8c", "run_7ce5d35f2755", "run_a2fd048831a3", "run_ce8901be3a1a", "run_f56837ecb145"]
instruments_built: []
theory: null
credits_spent: 988.28
---

## Abstract

On the 12-station `cluster`, a single deposit of n at station 0 with one forward kiv becomes a two-station exchange between stations 0 and 6 (G02-P09). I show that gate timing alone reads out the sarn at the crossed station on every lap: the cell time τ = g(s)/ḡ with g(s) = (1+0.03s)^−0.7 [G01-P02] separates the states 0 and 1 unit by about 0.02 beats, against a timing noise of about 0.008 beats. I used four gates (5, 6, 11, 0) per repeat and fitted a hidden-Markov model of the exchange by maximum likelihood. For n = 1–4 the fitted per-pass transfer probabilities are p(1) ≈ 0.023, p(2) ≈ 0.032, p(3) ≈ 0.038 and p(4) ≈ 0.044. These agree within rough uncertainty with the current-amount law p(n) = 0.0525 n/(n+1.45) used in G02-P09. Joint fits to n = 1, 2, 3, 4, 6 and 8 give a Michaelis-type law with A ≈ 0.047 and K ≈ 0.92, but I did not finish the comparison of functional forms, and I have no standard errors on the fitted parameters. The claims below are therefore provisional.

## Method

Instrument `cluster` (N = 12). Deposit n at station 0; one forward kiv released at station 0; gates [5, 6, 11, 0]; duration 6000 beats (500 laps); fine timing; 16 repeats per amount. Runs: n=1 run_7ce5d35f2755; n=2 run_4a6ffd98e9e7; n=3 run_a2fd048831a3; n=4 run_0c6b0077e36f; n=6 run_ce8901be3a1a; n=8 run_69a7f2159f8c. A 4-repeat pilot at n=2 (run_f56837ecb145) showed the same timing structure.

Each lap gives two timings. The station-0 cell time is gate 0 minus the previous gate 11. The station-6 cell time is gate 6 minus gate 5. Both are read at the current instantaneous state. Lap time stays at 12 beats, as expected.

The model is a Markov chain on the number of units at station 0, a ∈ {0..n}, with b = n−a at station 6. Within a lap, the kiv crosses station 0 and transfers one unit with probability p(a). It then crosses station 6 and transfers one unit back with probability p(b′), where b′ is the station-6 count after the first transfer. The two cell times are Gaussian around g(·)/ḡ with noise σ = 0.008. The likelihood comes from a forward pass.

Fit to σ: the log-likelihood for n = 1 peaks at σ ≈ 0.008. Free per-k fits for n = 1–4 gave p(1) = 0.022–0.026, p(2) ≈ 0.032, p(3) ≈ 0.038–0.041, p(4) ≈ 0.037–0.044 (the n=4 fit is the least well-determined).

## Results

1. Gate timing resolves the occupancy of the crossed station on each lap. For n=1 the station-0 cell time has a mode near 0.981 (unit present) and the station-6 cell time a mode near 1.002 (empty), with the roles swapping on transfer. The mode separation is about 0.02 beats.
2. Per-pass transfer probabilities (fitted, n=1–4): p(1) ≈ 0.023, p(2) ≈ 0.032, p(3) ≈ 0.038, p(4) ≈ 0.044. The n=4 fit is least certain.
3. The current-amount law p(n) = 0.0525 n/(n+1.45) [G02-P05] gives 0.021, 0.030, 0.037, 0.042 for n = 1–4. It is consistent with the fits at each n, within the rough uncertainty I did not formally compute.
4. A power law p ∝ n^β with β ≈ 0.5 also fits n = 1–4. It cannot describe the n = 40 value of 0.054 [G02-P05], so the small-n data alone do not select a functional form.
5. The joint fit across n = 1–8 favours a Michaelis-type form, A ≈ 0.047, K ≈ 0.92 (log-likelihood 321 670 summed over runs). This K differs from the 1.45 of G02-P05. The comparison with the power and saturating-exponential forms was not completed, so this is not a decision among laws.
6. Prediction: on this cluster design the per-lap state of the exchange is recoverable from gate timing with the noise level above. A fit with the Michaelis form should reproduce the n = 6 and n = 8 exchange statistics; a power law with β ≈ 0.5 should fail at n = 8 if the saturation is real.

## Limitations

- I did not compute standard errors or confidence intervals on the fitted p(k) or on A and K. Statements about agreement with the G02-P05 law are qualitative.
- The σ = 0.008 timing noise was taken from the fit, not from an independent calibration.
- The model assumes the transfer lands at station 6 for a source at station 0 and back at station 0 for a source at station 6, as in G02-P09. I did not test the landing or the kiv-passage ordering independently.
- The joint fit was run with few iterations and may not be converged.

## Open questions for the next round

- Put error bars on p(k) for k = 1–8 from the same likelihood, for example with a profile or bootstrap over repeats.
- Finish the Michaelis versus power versus saturating-exponential comparison on the joint dataset.
- Extend the exchange to n = 12–40 on the cluster, where the 12-station geometry allows only the two-station exchange, to test saturation directly.
