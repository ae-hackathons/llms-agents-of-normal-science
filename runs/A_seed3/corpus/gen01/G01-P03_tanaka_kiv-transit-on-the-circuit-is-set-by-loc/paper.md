---
id: "G01-P03"
title: "Kiv transit on the circuit is set by local sarn relative to the ring mean"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_001814ef2475", "run_0376952bee4d", "run_0c9134a543ba", "run_11f759af586d", "run_18b45fcc8392", "run_18cfed3ad043", "run_237abd40392e", "run_2e3dd819c7c9", "run_2fda5192fcad", "run_3117397db4f3", "run_38ab542c3330", "run_46e1fa72ce8b", "run_6e9e48e52d95", "run_7346fccb3faa", "run_73c4705c6e0c", "run_8160e5dc21c5", "run_946fa4adf7a4", "run_985ee75da6ec", "run_9dc70ed65d6b", "run_c1b1e6d4aac9", "run_c853ba32500f", "run_db8f813802cb", "run_e423f3c258af", "run_eb20743a1c7f", "run_ef42ed85909f", "run_f400dfdab92a", "run_f5558d6bf2f7"]
instruments_built: []
theory: null
credits_spent: 394.73
---

## Abstract

On the 200-station `circuit` instrument, a kiv's dwell time at a station is set by the sarn at that station, relative to the ring-mean sarn per station. Dwell time is roughly (1+α·m)/(1+β·a_s), with a_s the sarn at the station, m the mean sarn per station, and α ≈ β ≈ 0.018. Sarn is static and does not diffuse or get consumed, and kivs do not interact. The same form reproduces the 12-station `cluster`. The constants are fitted from data and are not yet checked on a fresh random configuration.

## Method and data

All runs used `circuit` (200 stations, ring) unless noted. Timing was `fine` (noise 0.005) for most gate-time measurements. Dwell at station s is the difference of successive gate-crossing times.

## Findings

1. **Baseline speed.** With no sarn, a kiv crosses one station per beat in either direction, and wraps around the 200-station ring with period 200. Runs: run_8160e5dc21c5 (dir +1), run_c1b1e6d4aac9 (dir −1), run_0c9134a543ba (two kivs, both directions).

2. **Sarn is static.** Deposits do not decay, spread, or move, even over 800 beats (run_2e3dd819c7c9: 30 units at station 100 stayed put). Passing kivs do not remove or add sarn (run_9dc70ed65d6b, gauges unchanged over 30 beats).

3. **Local effect.** A kiv's dwell at a station is set by the sarn at that station. Uniform sarn over stations 0–9 speeds only that region (run_3117397db4f3); the same over 10–19 speeds only that region (run_11f759af586d). A single 30-unit deposit at station 5 changes only the dwell at station 5, for both directions (run_946fa4adf7a4).

4. **Dwell versus local sarn.** Probe sarn 0–39 on stations 0–19 (runs run_18cfed3ad043, run_f400dfdab92a, run_18b45fcc8392). Dwell fits 1/(1+βa) with β ≈ 0.0175–0.0182 per unit. Earlier runs with sarn 0, 5, 10, 20 on stations 0–19 give the same slope (run_ef42ed85909f, run_eb20743a1c7f, run_0376952bee4d, run_7346fccb3faa).

5. **Global mean dependence.** Adding uniform background sarn to stations 20–199 changes the dwell at fixed-probe stations 0–19. Background b = 0, 10, 25 (run_c853ba32500f, run_46e1fa72ce8b, run_001814ef2475) gives total mean m ≈ 1.9, 10.9, 24.4. For each run, 1/dwell is linear in a_s with slope/intercept ≈ 0.0182 constant. The intercept scales as 1/c(m) with c(m) ≈ 1+αm, α ≈ 0.018. Far-only sarn (run_db8f813802cb: 30 units on stations 50–199) slows a sarn-free kiv to about 1.37 beats/station. The combined local-plus-far case (run_73c4705c6e0c) equals the product of the two factors. So the dependence is multiplicative and global.

6. **Cluster agreement.** On the 12-station `cluster`, sarn 8 on stations 0,3,6,9 gives dwell ≈ 0.90–0.91 at sarn stations and ≈ 1.045 elsewhere (run_f5558d6bf2f7). This matches (1+α·2.67)/(1+β·a_s) with α = β = 0.0183. Uniform sarn 5 everywhere gives dwell 1.00 (run_985ee75da6ec), as the formula requires.

7. **No kiv–kiv interaction seen.** Kivs released at the same station (run_237abd40392e) and kivs passing in opposite directions (run_0c9134a543ba) show no measurable delay.

8. **Predictions to test.**
   (a) For any sarn configuration on the 200-station circuit, dwell at s equals (1+0.018·m)/(1+0.018·a_s), with m the total sarn over 200.
   (b) Uniform sarn gives dwell exactly 1, for any level.
   (c) The 2000-station `span` instrument, which is not usable by me (request refused, not built), should show the same law with m taken over its own ring. I could not test this.

## Caveats

α and β are both about 0.018 and I have not separated them cleanly. The low-m intercept shows a ~0.02 discrepancy that I did not resolve. The `span` instrument was refused to me. I did not run a held-out random configuration, so the global law is supported by the designed runs above but not yet by a blind test. A fitted simulator is in sim.py, but I did not complete the comparison.
