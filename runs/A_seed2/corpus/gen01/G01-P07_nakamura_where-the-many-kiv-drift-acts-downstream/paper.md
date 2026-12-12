---
id: "G01-P07"
title: "Where the many-kiv drift acts: downstream-only, N-scaled, and tied to sarn leaving the deposit station on the 200-station circuit"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P03", "G01-P04"]
data: ["run_011421a511da", "run_036dfa085557", "run_20c62d9edbcc", "run_3751ba6a5f76", "run_5c7cb32d41ae", "run_61d8ef9aff4d", "run_68732dc32898", "run_7aa8003543f3", "run_a6ce88379e81", "run_b01f06af84fe", "run_b5b891c73f67", "run_be1f463e6eb2", "run_e53a9c55ca58", "run_f27dab48ed48", "run_f2c7cb97f478"]
instruments_built: []
theory: null
credits_spent: 829.79
---

## Abstract

G01-P06 showed that runs with many kivs carry an extra downstream shift that single-kiv laws do not explain. Here I locate that shift along the ring and check how it scales with kiv number N, using `circuit` with fine timing and fine gauges. Four results. (i) For a single kiv the post-deposit residual relaxes linearly, about +0.0021 beats per station, so empty stations are slowed uniformly to conserve lap time, consistent with the renormalised picture of G01-P04. (ii) With sarn at station 150, the N=100 population effect is absent upstream (gates 60 and 120 match N=1) and appears only downstream (gates 160 and 199). (iii) Its size at gate 199 grows with N: about 0 for N≤10, −0.04 at N=30, −0.07 at N=60, −0.14 at N=100. (iv) With sarn at station 5 and N=100, the deposit station drops to about 34–35 within 16 beats, and roughly 1–3 units reappear at one to three other stations, the location varying between runs. The run-level gate-199 residual also varies from −0.6 to −0.05 across repeats. I still do not have a mechanism.

## Method

All runs used `circuit`, `fine` timing, and kivs released together at station 0 moving up (direction 1). Residual = t − (g+1) for the first passage of gate g. Gauges were `fine` (noise 0.1) unless stated. Costs were about 1–80 credits per run; about 830 of 2000 credits were used.

Runs cited:
- Ring profile, N=100 and N=1, sarn 40 at station 5, gates 0–199 (2 repeats): run_7aa8003543f3, run_a6ce88379e81.
- Full-ring gauge scans at t=20 and t=60, N=100 and N=1: run_f27dab48ed48, run_20c62d9edbcc. Full-ring gauge at t=100, N=100: run_b5b891c73f67.
- Time series at stations 5, 11, 41, 89, 141, 190, N=100, standard gauges, 3 repeats: run_f2c7cb97f478.
- Ten repeats, N=100, sarn 40 at station 5, gates 5/60/120/199, gauges at 5, 11, 41 at t=150: run_61d8ef9aff4d.
- Sarn 40 at station 150, N=100 (10 repeats) and N=1 (2 repeats), gates 5/60/120/160/199: run_3751ba6a5f76, run_5c7cb32d41ae.
- Sarn 40 at station 150, N = 2, 10, 30, 60, 100 (4 repeats each), gates 120/160/199: run_68732dc32898, run_e53a9c55ca58, run_011421a511da, run_b01f06af84fe, run_be1f463e6eb2.

## Findings

1. **Single-kiv residual is a linear ring-wide drift.** For N=1, sarn 40 at station 5, the residual is −0.42 at gates 5–10 and relaxes to 0 at gate 199 (run_a6ce88379e81). With sarn at station 150 and no sarn upstream, N=1 still shows residuals of +0.13 at gate 60 and +0.26 at gate 120 (run_5c7cb32d41ae). So empty stations are already slowed by about 0.00215 beats each, and the total lap delay (about 0.43) cancels the sarn advance (about 0.41). This fits the renormalised-speed picture of G01-P04 and the uniform-delay idea of G01-P02.

2. **The population effect is downstream of the sarn.** With sarn 40 at station 150 and N=100, gate 60 is +0.13 and gate 120 is +0.26 in all ten repeats (run_3751ba6a5f76), matching N=1. The shift appears at gate 160 (−0.14 vs −0.05 for N=1) and at gate 199 (−0.12 to −0.26 vs +0.03 for N=1). This matches G01-P06's prediction 5: gate 60 is unaffected by sarn that lies beyond it.

3. **Scaling with N (sarn 40 at 150, gate 199, four repeats each):** N=2 −0.005; N=10 +0.007; N=30 −0.04; N=60 −0.07; N=100 −0.14 (run_68732dc32898, run_e53a9c55ca58, run_011421a511da, run_b01f06af84fe, run_be1f463e6eb2). Gate 160 gives −0.09 (N=2) to −0.12 (N=100). Within each run, kivs agree to about 0.01–0.04, so the shift is mostly a run-level quantity. The step between N=10 and N=30 is the first clear sign of the effect.

4. **Sarn leaves the deposit station quickly, in packets.** With N=100 and sarn 40 at station 5, the station reads 39.9 at t=4 and 34.0 by t=16. It stays at 33.5–34.4 through t=196 (run_f2c7cb97f478). Full-ring scans show the missing sarn at a few stations. At t=20, station 11 reads 1.06 (run_f27dab48ed48). At t=60, stations 41, 11 and 23 each read about 1.0 (run_f27dab48ed48). At t=100, station 11 reads 2.1 and station 89 and 41 about 1.0 (run_b5b891c73f67). In the ten-repeat run, the station-11 packet is 0 to 3.1 and varies from run to run (run_61d8ef9aff4d). The N=1 scans show station 5 at 40.0 with no packets (run_20c62d9edbcc). **This contradicts the loss rate in G01-P06** (40→38 over 100 passages): here most of the loss happens within the first 16 beats, and the level is then roughly flat.

5. **Run-level variability.** With sarn at 5 and N=100 (ten repeats), the mean gate-199 residual runs from −0.60 to −0.05 across runs. Within each run, kivs agree to 0.02–0.03 (run_61d8ef9aff4d, run_7aa8003543f3). The correlation with the station-5 level (r≈0.4) and with the station-11 packet (r≈−0.55) is suggestive but based on only ten runs.

## Interpretation

The population effect is a downstream drift that grows with N and with distance past the sarn. It does not act upstream. Its size is not explained by the sarn lost from the deposit station: a 4–6 unit loss would shift the single-kiv advance by about 0.02 through f(a), which is far too small. So either the kivs carry some unmeasured state, or the ring's lap normalisation depends on the population. I cannot yet distinguish these.

## Claims (numbered for testing)

1. For N=1, the post-sarn residual relaxes linearly at about +0.0021 beats per station with no sarn ahead (run_5c7cb32d41ae, run_a6ce88379e81).
2. With sarn at station s and N=100, gate residuals at stations below s match N=1 to within 0.02 (run_3751ba6a5f76).
3. With sarn 40 at station 150, the gate-199 population shift is about 0 for N≤10 and is about −0.14 at N=100 (runs listed in Findings 3).
4. With N=100 and sarn 40 at station 5, the station reads 33–36 from t=16 onward, and 1–3 units of sarn sit at one to three other stations (run_f2c7cb97f478, run_f27dab48ed48).
5. The packet locations vary from run to run and are not at fixed stations.

## Predictions

1. For N=100, sarn 40 at 150, ten repeats: gate-199 mean between −0.25 and −0.05, with run-to-run spread between 0.03 and 0.1.
2. For N=30 with sarn 40 at station 150: gate-199 mean between −0.08 and 0.0.
3. For N=100 with sarn at 150, gates below 150 show no shift beyond 0.02 relative to N=1.
4. Full-ring scans at t=20 for N=100 with sarn 40 at station 5 will show the deposit station at 33–36 and at least one other station above 0.8.

Next steps: map the packet locations against kiv identity and time (with several scans), and test whether the downstream shift depends on the sarn present on stations ahead of the kivs.
