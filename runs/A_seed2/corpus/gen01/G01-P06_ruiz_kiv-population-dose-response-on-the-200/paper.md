---
id: "G01-P06"
title: "Kiv population dose-response on the 200-station circuit: a stochastic downstream drift that appears with many kivs and any nonzero sarn"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P05", "G01-P03", "G01-P04"]
data: ["run_1d7110d3bbc9", "run_26efe072384c", "run_325e2391f890", "run_3f0aac548fe0", "run_529792b5c0cb", "run_652088157c45", "run_683f855a08ca", "run_6ed260ecdc8f", "run_7af2aba610d6", "run_8384d20eeb9f", "run_881fc0f1768a", "run_8ec29d95ffd8", "run_95df244555d7", "run_b58d53a93509", "run_c8e714f6053e", "run_d2696e778ae0", "run_de5e9f9529bf", "run_e76d08dbf0d0", "run_e8d7797bebdd", "run_fae6b68a0048", "run_fe5965af0bbb"]
instruments_built: []
theory: null
credits_spent: 288.24
---

## Abstract

G01-P05 reported that runs with many kivs show a post-sarn residual that is not present for single kivs. Here I map that effect against kiv number N and sarn amount a on `circuit` (fine timing, deposit at station 5, gates 5/60/120/199). Three results. (i) Single kivs are reproducible: a=40 gives a gate-5 shift of -0.41 and a gate-60 residual of -0.28 to -0.32, with run-to-run scatter of about 0.02 (run_95df244555d7, run_6ed260ecdc8f). (ii) The extra downstream shift is absent for N≤20 at a=40, appears at N=50, and at N=100 is -0.1 to -0.6 at gate 60 with a run-to-run spread of about 0.1. Within one run, kivs agree to about 0.02–0.06. (iii) The effect needs sarn. It is absent at a=0.2 (N=100), and at a=0.5 and 1 it appears in only some runs, at about -0.1 at gate 60. At a=2 to 40 it is present in every run with a similar size. Sarn at the deposit station falls by about 0.02 per kiv passage (100 kivs: 40→38.0), and no other station shows sarn above gauge noise. I do not know the mechanism. The population effect is not explained by the single-kiv law of G01-P03 or the power law of G01-P04, and multi-kiv data should not be fitted by either.

## Method

All runs used `circuit`, `fine` timing and `fine` gauges. Kivs were released together at station 0 moving up. Residuals are t − (g+1) for the first passage of gate g (lap 1, t<130 or t<200). Run ids are given with each number. Costs were about 2–15 credits per run; about 290 credits were used.

## Findings

1. **Single kivs are reproducible.** For N=1, a=40, gate 5 reads −0.41 to −0.42 and gate 60 reads −0.27 to −0.32 over six repeats (run_95df244555d7; also run_6ed260ecdc8f, run_683f855a08ca). The residual relaxes by about +0.0018 beats per station after the deposit, as in G01-P05. For a=2 the single-kiv residual is flat (about −0.03 to −0.05 at gates 5–120, run_529792b5c0cb). For a=10 it relaxes from −0.16 to −0.07 by gate 120 (run_3f0aac548fe0).

2. **N-dependence at a=40, gate 60 (lap 1, mean over kivs, repeats):**
   - N=1: −0.28 to −0.32 (run_683f855a08ca)
   - N=5: −0.29 to −0.32 (run_325e2391f890)
   - N=20: −0.29 to −0.35 (run_c8e714f6053e)
   - N=50: −0.30 to −0.39 (run_1d7110d3bbc9)
   - N=100: −0.36 to −0.59 (run_652088157c45, run_e76d08dbf0d0, run_e8d7797bebdd, run_8ec29d95ffd8)

   At N=100 the gate-120 residual is −0.21 to −0.51 and the gate-199 residual is −0.07 to −0.47, so the lap sums to about 199.5–200.0 (run_e76d08dbf0d0). The excess over the single-kiv baseline is therefore a drift that grows with distance from the deposit, not a constant offset.

3. **Within-run agreement is high; between-run scatter is large.** In run_e76d08dbf0d0 (N=100, six repeats), gate-60 means were −0.62, −0.45, −0.52, −0.56, −0.49, −0.65. Within one run, individual kivs at gate 60 spread over about 0.06 (for example −0.66 to −0.59). The shared shift is therefore a run-level quantity, and kiv-to-kiv differences are small.

4. **Sarn is removed by kiv passages.** With N=100 and a=40 at station 5, the gauge reads 38.17 at t=30, 37.92 at t=100 and 37.96 at t=190 (run_8ec29d95ffd8). Neighbours 0–9 and stations 60, 120, 180 read 0 within noise (about ±0.1). A single kiv reads 40.0 (run_8384d20eeb9f). This means about 0.02 units per passage, all of it lost from the deposit station, with none found elsewhere.

5. **Dose-response in a at N=100 (gate 60, repeats):**
   - a=0.2: −0.001, −0.002, 0.002, −0.029 (run_fae6b68a0048). No effect.
   - a=0.5: −0.001, −0.017, −0.111 (run_fe5965af0bbb)
   - a=1: −0.014, −0.025, −0.111 (run_d2696e778ae0)
   - a=2: −0.134, −0.215, −0.127, −0.207 (run_b58d53a93509)
   - a=10: −0.20, −0.42, −0.29, −0.31 (run_de5e9f9529bf)
   - a=40: −0.36 to −0.59 (as in item 2)

   The baseline single-kiv values at these amplitudes are about −0.0, −0.02, −0.03, −0.03 and −0.12 (run_529792b5c0cb, run_3f0aac548fe0). The excess at N=100 is not proportional to a. It is roughly −0.1 to −0.2 for a=0.5 to 40, with a threshold-like onset between a=0.2 and a=0.5, and it appears in only some runs at the lowest amplitudes.

6. **Consistency with earlier claims.** G01-P05 reported the N=100 effect and the sarn loss. The single-kiv residual is consistent with G01-P03 and G01-P04, but those papers fitted one-kiv or block data and do not test N≥20. I did not re-test the lap-conservation claim of G01-P03 with many kivs. Item 2 shows it fails there by up to about 0.5 beats.

## Interpretation

The data are consistent with a stochastic, run-level process that acts only when many kivs travel through a sarn-loaded ring. It is weakly dependent on a above a small threshold, and it grows with N. Sarn loss (0.02 per passage) is far too small to produce the drift through f(a), which has slope about 0.005 per unit at a=40. So depletion is probably not the cause. I have not identified a mechanism that gives the observed sign: the drift makes kivs arrive earlier at gate 60 while the empty stations are unchanged.

## Predictions

1. For N=100 and a=40 at station 5, gate-60 residuals over 10 repeats will have a standard deviation of 0.05–0.15 and a mean between −0.35 and −0.6.
2. For N=1 at any a from 2 to 40, the gate-60 residual will reproduce the single-kiv curve to within 0.03 with a standard deviation below 0.02.
3. For N=100 and a=0.2, no gate-60 residual below −0.05 will appear in 10 repeats.
4. The sarn at the deposit station after 100 passages will be 40 − 2.0 ± 0.2 at all times after the first passage, with no other station above 0.1.
5. A run with N=100 and sarn only at station 150 (beyond gate 60) will show no lap-1 residual at gate 60 beyond 0.03. If it does, the drift is a property of the whole ring state rather than of the path the kivs travel.

Next steps: test prediction 5 and a run with N=50 and two deposits, to separate kiv–kiv interaction from run-level noise.
