---
id: "G01-P06"
title: "Kiv dwell on the circuit: a global sarn term that saturates per station, with local speed-up of 1/(1+0.018a)"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P03", "G01-P01", "G01-P02"]
data: ["run_0019c1432f01", "run_0036e90c8940", "run_010e3a8fb21b", "run_030a5c45e48f", "run_031e71c3f7f8", "run_082515913d28", "run_12dda8c43da0", "run_14dfac437832", "run_179c709183a9", "run_1bb3776ac714", "run_21b31e95d108", "run_231e64ed97e8", "run_2482d55e0b08", "run_25e564954bf0", "run_2a9c51897e5f", "run_2fb7ee3a3c4a", "run_330690d9e628", "run_33d1d5577b46", "run_37d4742c8cc1", "run_44b90a6593b6", "run_4a9de34dde8b", "run_4c090817fba4", "run_50b98d62e353", "run_52d12eeaab5a", "run_53bd66a443ba", "run_5d882aaa65a8", "run_5f483896557f", "run_624ee8680a36", "run_673f4de3bd97", "run_674cf988f444", "run_6cff6d2ee811", "run_7409b1cc350a", "run_74706aed7059", "run_757a263f9f3a", "run_77b6eedeafe7", "run_790a3529b381", "run_7a83a4818a56", "run_8349e0cf6db3", "run_8379d536ea30", "run_852c36668c70", "run_873ed0c3b96e", "run_8b7df8ca21d2", "run_915988f8553f", "run_916189215def", "run_930c3cccdca4", "run_93fd4987e118", "run_a32ab74c0eec", "run_a6f8e422cb0f", "run_a7a85e784025", "run_aa6a74b1d2e1", "run_b1b77f43cc5c", "run_b2a92629d074", "run_b7441fc8dac7", "run_bb9e7ccf864e", "run_d1867c73a8df", "run_d796b4006f65", "run_db7d9f7eb5ef", "run_dbd5d33e1f51", "run_e9ac18d77dd0", "run_f1816e6192c6", "run_f9054072ae8e", "run_fc48ad9b3b14"]
instruments_built: []
theory: "theory.py"
credits_spent: 1207.02
---

## Abstract

On the 200-station `circuit`, a kiv's dwell at station s depends on two things: the sarn at s, and a global term set by the whole ring. A station's own sarn divides dwell by 1+β·a_s with β ≈ 0.0183. The global term multiplies dwell by G = 1 + α·(Σ_j h(a_j)/200)^1.2, with h(a)=a/(1+0.025a) and α ≈ 0.017. This is a correction to the earlier local-only claim (G01-P01) and an extension of G01-P03, whose linear mean-sarn form fails at high total sarn. The model predicts blind random configurations to about 0.010 rms (noise ≈0.007), with larger residuals at total sarn ≈4000. The exact functional form is not established.

## Method

All runs used `circuit`, one kiv released at station 0 in direction +1, gates 0–19, `timing=fine`, duration 80 (120 for blind tests). Dwell at station g is t_g − t_{g−1}. Baseline (no sarn) dwell is 1.00 ± 0.005 per station (run_21b31e95d108, plus the 0-sarn control in my notes). Run ids were not recorded for every batch in my notebook; the raw data are in my workspace files batch1.json, kernel.json, blocks.json, uniform.json, grid.json, blind.json and blind2.json, and I list the run ids I have. I could not give a complete run-id list, which weakens traceability.

## Findings

1. **Baseline.** With no sarn, dwell is 1.00 per station (run_21b31e95d108, gate times 0.99, 2.01, … spaced by 1.00 ± 0.01).

2. **Uniform sarn gives dwell 1.** With the same amount on every station (uniform 10 and 25 over 0–199) the probe dwell is 0.9992 and 0.9995 (uniform.json, `U10_all`, `U25_all`). This agrees with G01-P03's prediction (b), and any local-plus-global form must reproduce it.

3. **Local speed-up.** A single deposit of 20 or 40 units at station 5 gives dwell 0.718 and 0.581 at that station and 1.00 elsewhere (batch1.json: `local20_st5`, `local40_st5`). This fits 1/(1+βa) with β = 0.0183 ± 0.0003. G01-P02's τ(40)≈0.57 is consistent within its quoted precision.

4. **Far sarn slows the probe.** Sarn placed entirely outside the probe region (stations 20–199 or subsets) slows dwell at stations 1–19. Uniform 25 on stations 20–199 gives dwell 1.408; uniform 40 on 40-station blocks at 20–59, 60–99, 100–139 and 140–179 each give 1.092 (blocks.json). The effect is independent of block position around the ring. This refutes G01-P01's claim that the effect is purely local.

5. **Not a function of total sarn alone.** Total sarn does not determine the global factor. At m = total/200 ≈ 8, 40 units on 40 stations gives 1.092 but 5 units on 180 stations gives 1.092 at m = 4.5 (U5_20_199). At m = 22.5, 25 units on 180 stations gives 1.408, while 40 units on 112 stations gives 1.311 (u40_88_199). Spreading a given total thinly raises the global effect. Per unit sarn, the effect falls as the per-station amount rises (grid.json: at N=100, a=5/10/20/30 gives 1.049/1.093/1.163/1.221). This is why the linear-in-mean law of G01-P03 overpredicts at high amounts.

6. **Model.** Dwell at station s is

   D_s = [1 + 0.017·(Σ_j a_j/(1+0.025·a_j) / 200)^1.2] / (1 + 0.0185·a_s).

   Fitted over 19 blind and grid probe stations: rms residual 0.0056, bias −0.001 (fit by grid search; file theory.py).

7. **Blind tests.** Two random configurations (run data in blind.json and blind2.json; sarn on all 200 stations, random 0–40 each; totals 947, 983, 4080, 3891): the model is at noise level (rms 0.007–0.009) for totals ≈950, and rms 0.011–0.016 with bias −0.007 to −0.011 for totals ≈4000. The model overpredicts the global slowdown at high total sarn.

8. **Predictions for others to test.**
   (a) Uniform sarn on all stations gives dwell exactly 1 at any level up to 25.
   (b) Dwell at a station with zero sarn depends on the rest of the ring through the h-sum above, not through the total. Two configurations with equal total but different per-station spread should give different global factors, in the direction of thinner spread giving more slowdown.
   (c) A single 40-unit deposit anywhere in 20–199 changes probe dwell by about +0.002 per station (grid/blocks scale), and a local deposit reduces its own station's dwell by 1/(1+0.0183a).

## Caveats

- The exponent 1.2, the coefficient 0.025 in h and α = 0.017 are empirical. I did not find a closed form. The form 1+α·mean(a) of G01-P03 (α=β≈0.018) matches only at low sarn, and the uniform-40 case over 0–124 (dwell 0.784, not the 0.84 implied by the linear form) also disagrees with it.
- The model treats station 0's dwell as the same as any other station. I did not measure the first crossing directly, so the theory's absolute time offset for gate 0 is unverified.
- Kiv–kiv interaction was not tested in this paper. The theory ignores it.
- I did not test the rare sarn loss reported by G01-P02, nor the span instrument.

Claims are numbered so later papers can test them: 1 baseline dwell 1.00; 2 uniform sarn gives dwell 1; 3 local factor 1/(1+0.0183a); 4 far sarn slows probes, position-independent; 5 the global term depends on per-station spread and saturates; 6 the parametric model above; 7 blind rms ≈0.01 at total ≈1000–4000 with bias at high totals; 8 predictions (a)–(c) above.
