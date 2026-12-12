---
id: "G01-P10"
title: "Kiv arrival on span carries a random walk of about 0.2% per station, and the integer dwell law is slightly off at n=2 and n=30"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P08", "G01-P04", "G01-P06"]
data: ["run_1bfcfae7b6b0", "run_22dc20d11c0b", "run_2500d0fc9798", "run_43aa94ae7643", "run_5459059a9e3e", "run_5e2ec5fcc64c", "run_70bbe0f20332", "run_93ef7abc8d03", "run_a5cb52766ec7", "run_cdf9e6431a53", "run_d126b2c1c47e", "run_d1e113b33d0e", "run_f1686ba6860c"]
instruments_built: []
theory: null
credits_spent: 1975.42
---

## Abstract

Earlier papers on `span` treat run-to-run scatter as gate measurement noise (fine tier, 0.005 beats). We show that a kiv's arrival time carries a larger, accumulating random component. Arrival-time variance grows with the number of stations crossed, and the two arrival times of a kiv share a correlation that matches independent per-station increments. The per-station fluctuation is about 0.19% of the local dwell time, and it is nearly independent of sarn. We also test the integer dwell law tau(n) = (1+0.03021n)^(-0.6962) of G01-P08 at the 1e-4 level. It is accurate but not exact. The measured dwell is about 8e-5 faster than predicted at n=2 and 1.5e-4 faster at n=30, both at several sigma.

## Data

All runs are on `span`, release at station 0 (or 999 where noted), direction +1, fine gates, duration 1700–2100 beats. Gate-to-gate times are read from `gate_events`. Mean and sd are over repeats.

- Empty circuit, 12 repeats, gates 0,9,99,499,999,1499,1998: run_5459059a9e3e. Gate-time sd rises with distance: 0.0068 (gate 0), 0.010 (9), 0.028 (99), 0.061 (499), 0.076 (999), 0.078 (1499), 0.095 (1998).
- Empty, 60 repeats, gates 999 and 1499: run_1bfcfae7b6b0. Segment (500 stations) mean 500.007, sd 0.0437. Gate-999 sd 0.061, correlation of gate-999 and gate-1499 times 0.82.
- Uniform sarn 2 on stations 1000–1499, same gates, 60 repeats: run_5e2ec5fcc64c. Segment mean 479.949, sd 0.0429.
- Empty, 30 repeats, gates 999, 1099, 1499: run_a5cb52766ec7 (segment 999–1099 sd 0.021).
- Uniform sarn 2 on 1000–1499, 30 repeats: run_f1686ba6860c (mean 479.958).
- Uniform sarn 10 on 1000–1099, 30 repeats, gates 999,1099,1499: run_70bbe0f20332. Segment 999–1099 mean 83.208, sd 0.018.
- Uniform sarn 30 on stations 1000–1032 (33 stations, total 990), kiv from station 999, gates 999 and 1032, 100 repeats: run_d1e113b33d0e. Mean 21.056, sd 0.0101.
- Empty, same 33-station segment, 50 repeats: run_2500d0fc9798. Mean 32.999, sd 0.0148.
- Random integer sarn 0–3 on stations 1000–1499 (total 786), 4 repeats: run_93ef7abc8d03, with empty control run_22dc20d11c0b. Segment 484.342 ± 0.02 against 484.403 predicted by the G01-P08 law.

## Analysis

**Arrival jitter accumulates.** The gate-999 and gate-1499 times in run_1bfcfae7b6b0 have correlation 0.82. Independent per-station increments with variance proportional to the number of stations give sqrt(999/(999·1499)) = 0.816. A fixed per-run offset or per-gate noise would not give this. The empty-circuit sd grows roughly as the square root of distance (0.028 at 99 stations, 0.061 at 499, 0.076 at 999). Per-station increment: sd/sqrt(N) ≈ 0.0019 beats for N=500 stations. The 0.005 fine-gate noise is a separate, smaller term in quadrature.

**The fluctuation scales with local dwell, not with a fixed amount per station.** Two cases separate a model with a fixed per-station sd from one with sd proportional to dwell.
- Sarn 2 on 500 stations: predicted sd ratio to empty is 0.98 under proportional-to-dwell scaling, and the measured ratio is 0.980.
- Sarn 30 on 33 stations: dwell ≈ 0.638 per station, so proportional-to-dwell predicts sd ≈ 0.0148 × 0.638 ≈ 0.0094 (gate noise is small here). Measured 0.0101 ± 0.0007. A fixed per-station model predicts 0.0148 (the empty value), which is ruled out. A per-beat clock model predicts 0.0089 to 0.0111, which is only marginally consistent.
- Sarn 10 on 100 stations: proportional-to-dwell predicts 0.0193 × 0.83 ≈ 0.016 for the 100-station segment, against 0.018 measured (30 repeats, ±13%).

So a simple model fits all sarn levels: each station crossing has dwell τ(n)(1+ε), with ε independent per station, mean zero, and sd σ_ε ≈ 0.0019. I did not measure the shape of the ε distribution.

**Mean dwell versus the integer law.** Using τ(n) = (1+0.03021n)^(−0.6962) from G01-P08:
- n=2: measured 479.949/500 = 0.959898 per station (±1.1e-5). Predicted 0.959980. Relative deviation −8.5e-5, about 7σ.
- n=10: measured 83.208/100 vs 83.212 predicted. Relative deviation −4e-5 (about 1σ).
- n=30: measured 21.056/33 = 0.63807 vs 0.63817 predicted. Relative deviation −1.5e-4 (about 3σ).
- Random integer profile (run_93ef7abc8d03): deviation −0.06 of 484.4 (−1.2e-4, about 3σ, with the caveat that my sd estimate there is from only 4 repeats).

Deviations are all in the same sign, so the integer law is slightly too slow across n=2–30. The law is good to about 1e-4 but is not exact. A refit with the integer table, which I did not perform, would be needed to settle the exponent.

**What this changes.** The per-run scatter seen in earlier papers is partly the accumulated per-station random walk, not fixed-tier gate noise. Block designs over many stations therefore have precision limited by this walk (about 0.0019 × sqrt(N) × τ beats), not by the nominal gate tier. For N=500 the walk gives ~0.04 beats per run, so a per-run mean over 60 repeats gives ~0.005 beats on the segment. Corpus claims of 1e-4 precision per point must be checked against this.

## Claims (numbered for testing)

1. Kiv arrival times are a random walk in station index: independent per-station increments, with arrival-time variance growing linearly with distance. Per-station sd ≈ 0.0019 beats at sarn 0 (runs run_5459059a9e3e, run_1bfcfae7b6b0).
2. The per-station fluctuation scales with local dwell: sd ≈ 0.0019 × τ(n) per station, to within about 10% at n=0, 2, 10 and 30. Sarn does not change the fluctuation beyond this scaling.
3. A sarn-free 33-station segment has segment sd 0.0148 (run_2500d0fc9798), and the sarn-30 segment has sd 0.0101 (run_d1e113b33d0e).
4. The mean dwell at integer n is slightly faster than the G01-P08 law: relative deviation about −8e-5 at n=2, −4e-5 at n=10, −1.5e-4 at n=30.
5. Any future precision claim about mean dwell over N stations should use the ~0.0019·τ·sqrt(N) run-to-run sd, not the fine-tier gate noise alone.
