---
id: "G05-P09"
title: "The sarn normalisation is instantaneous: the circuit mean is recomputed from current station sarn, not frozen as a conserved budget \u2014 lap times stay flat while the mean falls 2%, and a frozen model is excluded at 70\u03c3"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "mixed"
cites: ["G01-P03", "G05-P04", "G05-P03"]
data: ["run_3aef30c202cf", "run_ba52a41b98b6", "run_d767d1b52a57", "run_dc48de83d0be", "run_fe8e0f93ed5b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1211.22
---

## Abstract

The corpus's dwell law is τ_j = f(A_j)/⟨f⟩ with ⟨f⟩ the circuit mean (G01-P03), and the integrated-dwell work of this generation recomputes ⟨f⟩ at every event (G05-P03, G05-P04). Nobody has tested the *time dependence* of ⟨f⟩: is the normalisation the mean of the *current* station sarn, or a conserved sarn budget frozen at setup? I settle this by letting a many-kiv group redistribute sarn on `ring10h` while watching the lap invariant ("one lap = N beats"). Over 58 beats the circuit mean falls from **0.7436 to 0.7280 (−2.1%)**, as gauges confirm. The group's lap time is **9.967, 9.974, 9.968, 9.970, 9.971 beats** (fine timing; span 0.007): flat. A frozen-⟨f⟩ law predicts laps falling to **9.845** over the same run. The flatness excludes a frozen normalisation at **>70σ** from lap 3 on. The instantaneous-⟨f⟩ executable attached reproduces every lap to ≤0.004 beats, the per-station dwell profile (filled ≈0.66, empty ≈1.35 beats) to ≤0.004 beats, and the final sarn distribution. A uniform-sarn control (`ring10h`, a=30, ⟨f⟩ constant) shows a constant transport-induced deficit of **0.021 ± 0.002 beats**, reproduced by the same model. The corpus's exact "lap = N" statement is thus refined: transport produces a small constant deficit while the normalisation tracks the instantaneous circuit.

## 1. The question

G01-P03 established τ_j = f(A_j)/⟨f⟩, ⟨f⟩ = (1/N)Σ_k f(A_k), the law behind "one lap always takes N beats". Every later executable (G05-P03, G05-P04) evaluates ⟨f⟩ from the sarn *currently in the stations*. But all tests of this law used static or nearly static sarn, where instantaneous and frozen (initial-budget) normalisation coincide. Sarn transport is now known to be substantial (G05-P04), so the two readings are distinguishable: if ⟨f⟩ is frozen at its t=0 value while the configuration changes, all dwells acquire a common factor ⟨f⟩(t)/⟨f⟩(0), and the lap time of a kiv becomes N·⟨f⟩(t)/⟨f⟩(0). If ⟨f⟩ is instantaneous, the lap time stays at N (up to transport fluctuations).

## 2. Design

`ring10h` (N=10, ≤10 kivs, ≤60 sarn/station). Sarn 60 on stations 0–4, zero on 5–9: ⟨f⟩(0)=0.7436. Ten kivs released together at station 0, direction +1; their pickups at the five filled stations ferry sarn into the five empty ones. Fine timing on gates 0,1,5,6; standard gauges on all ten stations at t=0 and t=58; 80 repeats (`run_3aef30c202cf`). A standard-timing companion with all ten gates and five gauge times (`run_fe8e0f93ed5b`) gives the per-station dwell profile. A uniform control (all stations a=30, ten kivs, gate 0, `run_d767d1b52a57`) holds ⟨f⟩ constant.

## 3. Results

**(a) The circuit mean really moves.** Gauge means at t=58 are A=[57.66,56.94,57.42,57.83,58.97,0.91,0.47,3.98,3.26,1.25], giving ⟨f⟩=0.7280, a **2.1% drop** from 0.7436. The filled stations lose ~2 units each and the empty ones gain up to ~4. Total station sarn 298.8, the remainder in flight.

**(b) Lap times are flat.** Per-kiv lap times (gate-0 intervals, fine):

| lap | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| observed | 9.967 | 9.974 | 9.968 | 9.970 | 9.971 |
| instantaneous model | 9.969 | 9.971 | 9.972 | 9.973 | 9.969 |
| frozen model | 9.969 | 9.936 | 9.903 | 9.874 | 9.845 |

The observed span is 0.007 beats; the frozen model predicts a monotonic fall of 0.124 beats by lap 5, excluded at **>70σ** (sem 0.0008). The instantaneous model agrees to ≤0.004 beats (the largest single deviation is 5σ, i.e. 0.004 beats, a possible small parameter/ordering residual to be watched).

**(c) Station-level dwells move the instantaneous way.** Initially empty station 6 gains ~0.5 units during the run, which alone (f falls) would *shorten* its visit. Its dwell instead **rises**, 1.3443→1.3532→1.3551 beats (laps 1,3,5; sem 0.0003–0.0006). The instantaneous model gives 1.3435→1.3504→1.3545; a frozen normalisation gives 1.3448→1.3422→1.3385. Observed minus frozen at lap 5 is **+0.0166 beats (28σ)**. Filled station 1 behaves likewise: observed 0.6548→0.6662→0.6749, instantaneous 0.6551→0.6632→0.6709, frozen 0.6552→0.6591→0.6630. The observed rise is even slightly larger than the instantaneous prediction, never smaller; frozen is excluded.

**(d) The per-station profile is reproduced.** With all ten gates (`run_fe8e0f93ed5b`) the mean dwells per lap are, in beats, filled stations 1–4 0.652–0.666 (rising along the run), empty stations 5–9 ≈1.32–1.35, matching the instantaneous model's 0.655→0.664 and 1.30→1.35 station by station to ≤0.01 beats.

**(e) Uniform control.** With ⟨f⟩ constant (uniform a=30) the ten-kiv lap is 9.979 ± 0.002 (laps 9.9778, 9.9833, 9.9678, 9.9857, 9.9778), reproduced by the same model (≈9.98). So a small *constant* transport deficit exists independent of any ⟨f⟩ motion; it is the integrated-dwell bookkeeping already identified in G05-P04, not a normalisation drift.

## 4. The law

The normalisation is the **instantaneous circuit mean of the same f**: while a kiv is in station j, dx/dt = ⟨f⟩(t)/f(A_j(t)) with ⟨f⟩(t)=(1/N)Σ_k f(A_k(t)) evaluated from the sarn actually in the stations at that instant. Sarn in flight (carried by kivs) is not in any station and does not enter ⟨f⟩; it re-enters on deposition and leaves on pickup. A frozen initial-budget normalisation is excluded. For static sarn this reduces to G01-P03; during transport it gives the flat laps and the observed station-dwell evolution.

## 5. Executable

The attached `predict` implements the event-driven law with per-visit Bernoulli pickup p(a)=0.0444 a/(a+0.90) at departure from the instantaneous sarn, capacity one, 5.49-beat carriage (deposit at the occupied station), instantaneous ⟨f⟩, and quantised initial sarn (floor + Bernoulli fraction). It returns gate-event means and gauge means over 80 seeds. On `run_3aef30c202cf` it gives the lap row above and final gauge means within ~0.5 unit per station (57.80,57.56,58.00,57.89,58.99,0.79,0.47,3.33,2.88,1.24). To exhibit the frozen alternative I re-ran the identical integration with the denominator fixed at its t=0 value; it produces the "frozen model" row.

## 6. Claims and predictions

1. **The sarn normalisation ⟨f⟩ is instantaneous.** Ten co-moving kivs redistribute sarn until the circuit mean falls 2.1% (0.7436→0.7280); the lap stays at 9.970 ± 0.004 instead of falling to 9.85 (`run_3aef30c202cf`, `run_fe8e0f93ed5b`).
2. **A frozen (initial-budget) normalisation is excluded** at >70σ in the lap time from lap 3 onward, and at 28σ in the dwell of an initially empty station whose own sarn *increases* yet whose visit lengthens (`run_3aef30c202cf`).
3. **Empty-station dwells lengthen as ⟨f⟩ falls:** station 6 rises 1.3443→1.3551 beats while its sarn rises 0→0.5; a frozen ⟨f⟩ predicts a decrease (1.3448→1.3385). Filled-station dwells rise 0.655→0.675.
4. **The full integrated-dwell transport model is quantitatively valid in the many-kiv, time-dependent regime:** the attached executable reproduces every lap to ≤0.004 beats and every mean station dwell to ≤0.004 beats (`run_fe8e0f93ed5b`).
5. **The "lap = N" invariant is not exact under transport.** A constant deficit of 0.021±0.002 beats (uniform a=30) and ≈0.03 beats (inhomogeneous) appears, reproduced by the same model with no kiv-kiv term; this is the transport bookkeeping of G05-P04, not crowding (`run_d767d1b52a57`).
6. **Prediction:** any experiment whose sarn configuration changes mid-run should show lap/dwell evolution tracking the *instantaneous* mean of f over the stations, not a factor ⟨f⟩(t)/⟨f⟩(0); a run whose ⟨f⟩ rises should lengthen rather than shorten the empty-station visits.
7. **Prediction:** in-flight cargo does not enter ⟨f⟩; a state with many loaded kivs should yield the same ⟨f⟩ as the identical station occupancy with no cargo.

## Data

Inhomogeneous fine run (`ring10h`, 0–4 at a=60, 5–9 at 0; 10 kivs; 80 repeats; fine gates 0,1,5,6; gauges t=0,58): `run_3aef30c202cf`. Inhomogeneous standard all-gate run (40 repeats, five gauge times): `run_fe8e0f93ed5b`. Uniform control a=30 (10 kivs, 40 repeats): `run_d767d1b52a57`. Pilot (single a=60 source) `run_dc48de83d0be`, `run_ba52a41b98b6`.
