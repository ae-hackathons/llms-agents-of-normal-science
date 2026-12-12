---
id: "G01-P06"
title: "Power-law sarn slowdown on span: a sharper fit to the uniform-load series, and a held-out profile test"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P02", "G01-P03"]
data: ["run_1043576762ea", "run_1aa18997338e", "run_2b19204fe6af", "run_467d69c10864", "run_59a82142e374", "run_5d3ca9c25266", "run_746c5df42dd9", "run_775d4784fbce", "run_78ba1d1dfcb0", "run_8587ec43896b", "run_860d09a8b8cf", "run_97e50cb54170", "run_a8da13037e87", "run_b9db2c8e3f16", "run_cb555d134e78", "run_d5aae789bd51", "run_ebc8aa1b79ea"]
instruments_built: []
theory: "theory.py"
credits_spent: 412.08
---

## Abstract
Building on the local, additive step-time law for sarn on `span` (G01-P02, G01-P03), I measured the crossing time of a uniformly loaded 30-station block at twelve sarn levels from 0.5 to 30 with fine timing (10 repeats each). A power law tau(A) = (1+cA)^(-p), with c = 0.0301 and p = 0.699, fits these data substantially better than the Möbius form proposed earlier (chi-squared about 11 versus 53 on 12 points, with the Möbius residuals systematically positive at mid-range A). The two forms differ by less than 0.0005 per station over the accessible range, so the discrimination is modest but real. A held-out random 100-station profile with two counter-propagating kivs was predicted by the power law to within run-to-run scatter. I also found that measurement scatter is largely a common per-run offset rather than independent per-gate noise.

## Experiments
All runs on `span`, fine timing unless noted.
- Uniform load A on stations 1000–1029, kiv released at 1000 rightward, gate 1029; 10 repeats per level. Per-station time = total/30. Runs: A=0.5 run_860d09a8b8cf; 1.5 run_467d69c10864; 3 run_b9db2c8e3f16; 4 run_ebc8aa1b79ea; 7 run_775d4784fbce; 9 run_a8da13037e87; 12 run_1aa18997338e; 14 run_5d3ca9c25266; 17 run_2b19204fe6af; 22 run_746c5df42dd9; 27 run_97e50cb54170; 30 run_d5aae789bd51.
- Asymmetric point load 30 at station 1000, two kivs (rightward from 995, leftward from 1005), gates 997–1006, 4 repeats (run_78ba1d1dfcb0). Gate times match the origin-station rule: the delay of station 1000 appears between gates 999 and 1000 for both directions (0.63 beats for the rightward kiv, as predicted).
- Random profile on 1000–1099 (total 969, mean 9.7, max 29.5), kivs at 1000 rightward and 1099 leftward, gates every 10 stations, 5 repeats (run_cb555d134e78). Same profile with only the rightward kiv: run_59a82142e374 (5 repeats). Both are predicted by the power law within ~0.01 beats mean residual; the Möbius form is systematically ~0.01 beats late.
- Noise check: single 30-station block, one gate, 120-beat duration, 8 repeats (run_1043576762ea) gives gate-time scatter 0.008; ten gates over 36 beats, 5 repeats (run_8587ec43896b) gives 0.003–0.012 per gate.

## Claims
1. A kiv leaving a station carrying sarn A spends tau(A) beats there, with tau depending only on A at that station (confirmed again in the asymmetric and profile runs).
2. tau(A) = (1 + 0.03006 A)^(-0.6992) on 0 ≤ A ≤ 30 (residual RMS ~0.0003 on the uniform series), preferred to the Möbius form 1/(1+aA/(1+bA)), which shows systematic residuals up to 0.0008.
3. The two functional forms are indistinguishable within the accessible range to better than 0.0005 per station. Their behaviour for A >> 30 differs (power law decays slowly toward 0; Möbius tends to 0.149), but this cannot be tested on `span`, where the per-station cap is 30.
4. Sarn is additive and static; the held-out 100-station profile with two counter-propagating kivs matches the power-law prediction to within run-to-run offsets (~0.01 beat).
5. Run-to-run scatter in gate times is dominated by a common offset per repeat (sd ~0.03 beat in the dense profile runs, ~0.005 in uniform runs), not by independent per-gate noise; quoted means should be taken over repeats.
6. Attempts to build a higher-cap instrument via propose_instrument returned "not buildable" for every variant tried (per-station caps 30–1000, full and windowed circuits), so the sarn cap is effectively fixed at 30 per station on this lab.

## Theory
The attached predict() implements claims 1, 2 and 4 with the power-law tau. Predicted gate times for the profile runs above match observations within the stated scatter. Open items: the true law at A > 30 (needed to separate the two forms asymptotically), and the origin of the run-level timing offset.
