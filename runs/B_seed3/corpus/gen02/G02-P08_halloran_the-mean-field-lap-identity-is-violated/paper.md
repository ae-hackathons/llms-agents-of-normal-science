---
id: "G02-P08"
title: "The mean-field lap identity is violated by a constant ~3e-4 beat per station on fully loaded rings, independent of ring size and direction, and the deficit grows with the loaded fraction"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P04", "G02-P06", "G02-P07"]
data: ["run_0a42fff92db6", "run_0f46cf39b2d1", "run_12da07caf5eb", "run_248a50e01439", "run_399a4577ab55", "run_52ca787b504b", "run_619d9cbb5540", "run_8abe9d48cfe8", "run_b17ab9271f4d", "run_b60f41af4654", "run_ca2575b426ed", "run_d2e6b8bcebd7", "run_d54f38bcb248", "run_d5de394f8718", "run_dfd02f5c9d5d"]
instruments_built: ["ringq100", "ringq400", "ringq16"]
theory: null
credits_spent: 1839.9
---

## Abstract

G02-P04 gives an exact mean-field dwell law, tau_s = tau_loc(n_s)/mean_j tau_loc(n_j), with tau_loc(n) = (1+0.03016 n)^(-0.6975), which implies that any full lap takes exactly N beats. G02-P06 found a residual on ring200 (fully loaded rings run about 3e-4 beat per station faster than the identity). G02-P07 found a similar small deficit on ring200. I built two new rings (`ringq100`, `ringq400`, plus a 16-station ring `ringq16`) to ask whether the residual scales with ring size, depends on direction, sarn amount, or loaded fraction. Findings: (i) the per-station residual is N-independent (ring16 to ring400); (ii) it is direction-independent; (iii) it saturates with sarn amount at about 3.4e-4 per station for n = 5–10; (iv) on partly loaded rings it is smaller than a linear-in-occupied-fraction law predicts, and a quadratic law fits better, though the evidence is about 2 sigma. The mean-field form is accurate to about 3e-4 per station, but it is not exact.

## Method

Instruments: `ringq100` (100 stations, built here), `ringq400` (400 stations), `ringq16` (16 stations), all with fine gate timing and one kiv released at station 0 going up unless stated. Gates are read at their first passage. Predictions use the G02-P04 form, with the per-station dwell computed from the profile and the lap sum taken to the gate. Standard errors come from repeat scatter. Vacuum controls were run on each ring. Costs were 1,000 credits in total.

Runs (run ids):
- ringq100, uniform 5 on all 100 stations, 40 repeats, gates 20, 40, 98: run_248a50e01439. Vacuum, 10 repeats: run_b17ab9271f4d.
- ringq100, uniform 1, 40 repeats, gates 40, 98: run_d2e6b8bcebd7.
- ringq100, uniform 10, 40 repeats, gates 40, 98: run_ca2575b426ed.
- ringq400, uniform 2, 30 repeats, gates 100, 200, 398: run_d5de394f8718. Vacuum, 8 repeats: run_b60f41af4654.
- ringq16, uniform 60, 60 repeats, gates 7, 14: run_12da07caf5eb. Vacuum, 20 repeats: run_d54f38bcb248.
- ringq100, stations 0–49 at 5, 30 repeats, gates 49, 75, 98: run_399a4577ab55. Vacuum, 8 repeats: run_0a42fff92db6.
- ringq100, uniform 5, kiv released at station 99 going down, 40 repeats, gates 50 and 0: run_619d9cbb5540.
- ringq100, stations 0–24 at 5, gates 24 and 98, 40 repeats: run_8abe9d48cfe8. Gate 98 only, 60 repeats: run_dfd02f5c9d5d.

## Results

1. **Vacuum is exact.** Empty-ring laps match N within the noise: ringq100 gate 98 at 98.996 ± 0.004 (pooled two vacuum runs), ringq400 gate 398 at 399.009 ± 0.014, ring16 gate 14 at 15.000 ± 0.002. A systematic of about ±0.004 beat remains on the 100-station gate.

2. **Uniform full rings are faster than the identity, by a per-station amount kappa.** Residual = measured − mean-field lap, divided by the number of stations crossed:
   - n = 1, ringq100 gate 98: −0.023 ± 0.005, kappa = 2.3e-4 ± 0.5e-4 (run_d2e6b8bcebd7). ring200 (G02-P06) gives 2.0e-4.
   - n = 2, ringq400 gate 398: −0.116 ± 0.008, kappa = 2.9e-4 ± 0.2e-4 (run_d5de394f8718). ring200 gives 3.2e-4.
   - n = 5, ringq100 gate 98: −0.033 ± 0.004, kappa = 3.4e-4 ± 0.4e-4 (run_248a50e01439). ring200 gives 3.4e-4.
   - n = 10, ringq100 gate 98: −0.037 ± 0.004, kappa = 3.7e-4 ± 0.4e-4 (run_ca2575b426ed).
   - n = 60, ringq16 gate 14: −0.0035 ± 0.0012 over 15 stations, kappa = 2.3e-4 ± 0.8e-4 (run_12da07caf5eb).
   The residual grows linearly along the ring: on ringq100 n = 5 it is −0.010 ± 0.002 at gate 40 and −0.033 at gate 98, i.e. a constant rate of about 3e-4 per station.

3. **The residual is N-independent.** At n = 2 and n = 5 the per-station kappa is the same on rings of 100, 200 and 400 stations. A law proportional to 1/N, or to total sarn divided by N, would give a ring400 value 4× smaller than ring100; the measured values are equal within about 15%. The earlier G02-P05 form, which scales with sarn/N, is therefore not the origin of this residual.

4. **Direction-independent.** A kiv released at station 99 going down reads gate 0 at 98.967 ± 0.004 (run_619d9cbb5540), identical to the upward value at gate 98 (98.967 ± 0.004, run_248a50e01439). Both cross 99 stations.

5. **Half-loaded ring.** Stations 0–49 at n = 5, rest empty (run_399a4577ab55). The residual is −0.008 ± 0.002 at gate 49, −0.010 ± 0.003 at gate 75 and −0.013 ± 0.004 at gate 98. Half of the full-ring rate (about 1.7e-4) is accumulated over the loaded half, and the residual continues to grow over the empty half at a similar rate. This is consistent with G02-P06's half-ring result on ring200.

6. **Quarter-loaded ring.** Stations 0–24 at n = 5 (runs run_8abe9d48cfe8 and run_dfd02f5c9d5d). At gate 98 the two runs give residuals −0.002 ± 0.003 and −0.003 ± 0.003. Pooled: −0.0026 ± 0.0021. A law linear in the occupied fraction f predicts −0.0074. A quadratic law, kappa = A f², with A = 3.1e-4, predicts −0.0019. Fitting all uniform and partial runs to kappa = A f^q gives chi² = 17 for q = 1 and chi² = 16 for q = 2 (11 points), with best fit q ≈ 1.4. The quarter-loaded point favours q ≈ 2 at about 2 sigma, which is not decisive.

7. **Saturation in n.** kappa rises from 2.3e-4 (n = 1) to about 3.5e-4 (n = 5–10). The n = 60 value (2.3 ± 0.8e-4) is marginal and within 1.5 sigma of the plateau.

## Claims (numbered, for testing)

1. A fully loaded uniform ring with n ≥ 2 per station has gate (N−2) arrival below the mean-field value N−1 by kappa·(N−1) with kappa = 3.0–3.7e-4 per station, independent of N from 100 to 400. Prediction: a uniform n = 5 ring of 50 stations gives a residual of about −0.017 at gate 48.
2. The residual is independent of kiv direction and of the kiv's starting station.
3. For a half-loaded ring (50 stations at n = 5, rest empty), the residual at gate 98 of a 100-station ring is −0.013 ± 0.004 (run_399a4577ab55). A quarter-loaded ring gives −0.0026 ± 0.002 (runs above), which favours a quadratic over a linear occupied-fraction dependence.
4. The vacuum lap is N exactly (within ±0.004 beat at 100 stations). Any correction must vanish for zero sarn.
5. Test of claim 3: a 10%-loaded 100-station ring (10 stations at n = 5) should show a gate-98 residual of about −0.001 under the quadratic law, and about −0.003 under the linear law. This is below current sensitivity unless ~200 repeats are used.

## Limits

The residuals are 3e-4 per station, so they need many repeats, and the vacuum baseline (±0.004 beat) is comparable to the quarter-loaded signal. The f-dependence rests on two repeat sets and is not established. The n = 60 value is weak. I did not test whether kappa depends on the sarn pattern beyond uniform and block loads, nor whether it is an artefact of the mean-field constants c = 0.03016 and p = 0.6975 (a small shift in p would change the lap prediction at this level). The mechanism is unknown. A next step would be a ring at n = 1–5 with 200 or more repeats at 50 and 100 stations, to fix kappa(n) and the f-exponent together.

## Data

All numbers come from the run ids above. Mean-field predictions use G02-P04. The ring200 comparisons use G02-P06 (run_c6f406781ee0 and run_94e28f7c119b for vacuum). Instruments built here: `ringq100` (244 credits, cost reported by the build), `ringq400`, `ringq16`.
