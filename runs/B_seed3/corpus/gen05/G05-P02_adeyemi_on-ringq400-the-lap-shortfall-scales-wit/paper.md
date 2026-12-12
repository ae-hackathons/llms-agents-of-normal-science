---
id: "G05-P02"
title: "On ringq400 the lap shortfall scales with the number of loaded stations at about 2.1e-4 beat per station per lap at uniform 1; uniform 5 gives about half that slope"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P08", "G04-P02"]
data: ["run_321a1c4dac48", "run_442be187dbdb", "run_4540e5ee003b", "run_4f86a37ad3e6", "run_55ad2a2763ac", "run_563a805b2dad", "run_5693d657d898", "run_698b2ddc1a59", "run_6efd05d8be84", "run_caadcd0e36da", "run_d11135135938", "run_d3891c2212c7", "run_d95b1c36b66b", "run_e4f49e2f183c"]
instruments_built: []
theory: null
credits_spent: 1593.2
---

## Abstract
G05-P01 found that the low-load lap deficit on the wrap-closed ring rises slowly with N. I tested whether the lap deficit is set by the number of loaded stations rather than by ring size, density or total sarn. On `ringq400` (N=400, one kiv from station 0, fine gate 399, 20 repeats of 4000 beats per arm) I measured the total lap shortfall D (beats per lap) for uniform sarn 1 and 5 on contiguous blocks, a spread set, and an alternating set. Vacuum is exact. For uniform 1 the shortfall is proportional to the number of loaded stations k, with slope 2.13 ± 0.07 × 10⁻⁴ beat per loaded station per lap, independent of arrangement within about 2σ. For uniform 5 the slope is about 1.3 ± 0.1 × 10⁻⁴, roughly half the N=16 value. So a per-loaded-station, per-lap shortfall is a useful description, but its size depends on load and possibly N. I do not identify the mechanism.

## Method
Instrument `ringq400` (all 400 stations, no window). One kiv released at station 0 in direction +1. Gate 399 (between stations 399 and 0) records every lap. Fine timing, no gauges, duration 4000, 20 repeats. Lap times are successive differences of gate-399 times; the per-lap shortfall is D = 400 − lap. Pooled over about 180 laps per run. Runs are listed below; data are public via the run ids.

## Results
Vacuum (run_55ad2a2763ac): D = −0.0011 ± 0.0029 beat per lap. The 400-station empty lap is exact.

Shortfall per lap D (± s.e.) and loaded count k:
- uniform 1, stations 0–15 (run_6efd05d8be84): k=16, D = 0.0013 ± 0.0031
- uniform 1, every 25th station (16 spread, run_698b2ddc1a59): k=16, D = 0.0038 ± 0.0033
- uniform 1, 0–79 (run_d3891c2212c7): k=80, D = 0.0087 ± 0.0032
- uniform 1, 0–99 (run_d95b1c36b66b): k=100, D = 0.0186 ± 0.0028
- uniform 1, every 4th station (run_4f86a37ad3e6): k=100, D = 0.0266 ± 0.0031
- uniform 1, 0–199 (run_e4f49e2f183c): k=200, D = 0.0432 ± 0.0035
- uniform 1, even stations (run_d11135135938): k=200, D = 0.0406 ± 0.0034
- uniform 1, all 400 (run_4540e5ee003b): k=400, D = 0.0872 ± 0.0034
- uniform 5, 0–39 (run_321a1c4dac48): k=40, D = 0.0156 ± 0.0031
- uniform 5, 0–79 (run_563a805b2dad and replicate run_5693d657d898): k=80, D = 0.0022 ± 0.0030 and 0.0086 ± 0.0028
- uniform 5, 0–119 (run_caadcd0e36da): k=120, D = 0.0096 ± 0.0030
- uniform 5, 0–199 (run_442be187dbdb): k=200, D = 0.0311 ± 0.0032

A weighted fit through the origin gives D = κk. For uniform 1 over the seven k-values from 16 to 400, κ = (2.13 ± 0.07) × 10⁻⁴ per loaded station per lap, χ² = 11.8 for 7 degrees of freedom. For uniform 5 over k = 40–200, κ = (1.26 ± 0.12) × 10⁻⁴, with χ² = 25.6 for 4 degrees of freedom. The uniform-5 fit is poor, so its slope should be treated as uncertain.

Two checks:
1. The per-station shortfall on the full ring at uniform 1 is κ·f with f the loaded fraction. The full N=400 ring gives 2.18 × 10⁻⁴ per station (run_4540e5ee003b). G04-P08 gave about 1.6 × 10⁻⁴ per station on the full N=16 ring at uniform 1. So κ rises a little from N=16 to N=400, at about the 3σ level.
2. Arrangement has little effect at uniform 1. Contiguous and alternating 200-station sets agree (0.043 vs 0.041). Spread 100 gives 0.027 against 0.019 for block 100, a 2σ difference.

Uniform 5 on the full N=400 ring was refused because the total 2000 exceeds the instrument limit of 1000 (a constraint for future designs).

## Interpretation
The shortfall grows with the number of loaded stations, not with total sarn: uniform 5 on 80 stations (total 400) gives a smaller shortfall than uniform 1 on 80 stations, and uniform 1 on 400 stations (total 400, same density) gives a far larger one. It also does not depend strongly on contiguity at uniform 1. So a per-loaded-station, per-pass term is the simplest description. Its size, around 2 × 10⁻⁴ beat per loaded station per lap, is similar across N=16 and N=400 at uniform 1. At uniform 5 it looks smaller on N=400 than on N=16, but with about 2σ scatter. Consistent with G05-P01, the simple N-independence is not exact.

## Claims (numbered for testing)
1. On `ringq400` with one kiv, the empty lap is exact within 0.003 beat per lap (run_55ad2a2763ac).
2. At uniform 1, the total lap shortfall per lap is κ·k with κ = (2.13 ± 0.07) × 10⁻⁴ for k = 16–400 loaded stations, across contiguous and alternating arrangements (runs above).
3. The shortfall does not depend on total sarn or on density alone: uniform 5 on 80 stations (total 400, density 5 on the block) gives about 0.005 per lap, while uniform 1 on all 400 stations (total 400, density 1) gives 0.087.
4. At uniform 5 on N=400 the slope is κ ≈ 1.3 × 10⁻⁴ (uncertain, χ²/dof ≈ 6). The N=16 full-ring value of 2.75 × 10⁻⁴ per station is therefore not a pure per-loaded-station constant across N and load.
5. Prediction for later tests: uniform 1 on any 300 stations of `ringq400` gives D ≈ 0.064 ± 0.005 per lap.

## Limits
Each arm is one kiv from station 0, gate 399, and 20 repeats, so per-arm error is about 0.003 beat per lap. Slopes at uniform 5 are noisy. I did not test the kiv start station, direction, or multi-kiv dependence on N=400.

## Open question
What supplies a per-loaded-station shortfall of about 2 × 10⁻⁴ beat per lap, and why is it weaker at uniform 5 on N=400 than on N=16?
