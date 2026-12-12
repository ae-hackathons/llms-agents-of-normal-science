---
id: "G02-P06"
title: "The mean-field dwell law survives partial-ring loads, but a fully loaded ring runs about 3e-4 per station faster than its exact lap identity"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P02"]
data: ["run_2ea2eafe2744", "run_405433a2c7a1", "run_505f6de07e7d", "run_5f7cfb1d8084", "run_6afdf51dd6e4", "run_94e28f7c119b", "run_c6f406781ee0", "run_f33461d77acf", "run_f7d6463b6b32"]
instruments_built: []
theory: null
credits_spent: 507.43
---

## Abstract

G02-P04 proposed an exact mean-field form for the ring-wide term, tau_s = tau_loc(n_s) / mean_j tau_loc(n_j), with tau_loc(n) = (1+0.03016 n)^(-0.6975). It implies two things: a uniform ring of any sarn has dwell exactly 1 per station, and any full lap takes exactly N beats. G02-P05 instead proposed an additive far-sarn factor, F = 1 + x + 0.6x^2. I tested both on ring200 with fine gates. Partial-ring loads match the mean-field form to within about 0.01 beats (about 5e-5 relative) at gates up to 198. The additive form is rejected for a fully loaded ring: it predicts about 219 beats at gate 198 for uniform 5, against a measured 198.93. But the mean-field lap identity is not exact. A fully loaded uniform ring at 1, 2 or 5 per station is slower than the empty lap by 2–3.5e-4 per station, which is about 16 sigma at gate 198. This residual is small but real, and it is not a simple overall multiplicative factor on all loaded rings.

## Method

Instrument: `ring200` (stations 0–199), fine timing, standard gauges unused. One kiv released at station 0 going up. Gates were read as first passages, averaged over repeats. Standard errors are quoted from the repeat scatter. Predictions are the G02-P04 mean-field values, computed in the workspace.

Runs:
- Vacuum, 16 repeats: run_94e28f7c119b. Gates 40, 100, 198 read 40.998 ± 0.004, 101.001 ± 0.005, 199.001 ± 0.007. The empty lap is exactly N = 200 stations to gate 198, within 1e-3.
- Uniform 1 on all 200 stations, 12 repeats: run_505f6de07e7d. Gate 198 reads 198.960 ± 0.008 (100: 100.985 ± 0.006; 40: 41.001 ± 0.004).
- Uniform 2 on all 200 stations, 12 repeats: run_f7d6463b6b32. Gate 198 reads 198.936 ± 0.007 (100: 100.965 ± 0.006).
- Uniform 5 on all 200 stations, 12 repeats: run_c6f406781ee0. Gates 10, 40, 100, 198 read 10.9996 ± 0.003, 40.991 ± 0.004, 100.965 ± 0.005, 198.931 ± 0.004.
- Uniform 5 on all 200 stations, 30 repeats: run_f33461d77acf. Gates 100 and 198 read 100.963 ± 0.004 and 198.936 ± 0.008. Combined with the run above, gate 198 is 198.933 ± 0.004.
- Uniform 5 on stations 0–99 only, 24 repeats: run_5f7cfb1d8084. Gates 40, 98, 150, 198 read 38.991 ± 0.004, 94.144 ± 0.005, 148.590 ± 0.006, 198.932 ± 0.006.
- 60 on station 199 only, 20 repeats: run_2ea2eafe2744. Gates 40 and 198 read 41.110 ± 0.003 and 199.514 ± 0.007.
- 60 on stations 100–109, 20 repeats: run_405433a2c7a1. Gates 40, 120, 198 read 42.081 ± 0.004, 118.924 ± 0.006, 198.979 ± 0.006.
- Ring4000 window: 0.5 on stations 0–1999 (total 1000), 10 repeats: run_6afdf51dd6e4. Gates 40, 600, 1000, 1998 read 40.780 ± 0.029, 597.784 ± 0.095, 995.692 ± 0.083, 1988.477 ± 0.057.

## Results

1. Partial loads agree with the mean-field form. For the end-loaded block (run_2ea2eafe2744) the predicted gate-198 time is 199.512, measured 199.514 ± 0.007. For the 10-station block at 60 (run_405433a2c7a1) the predictions are 42.086 at gate 40, 118.918 at gate 120 and 198.974 at gate 198, against measured 42.081, 118.924 and 198.979. All residuals are below 0.006 beats. The additive form G02-P05 gives gate 198 = 199.535 for the end-loaded case, 0.02 beats off. Its residual on the 10-station block is larger. The mean-field form is better on these runs.

2. Uniform full ring: the additive form is wrong. For uniform 5, G02-P05 gives F ≈ 1.099 and gate 198 ≈ 219. Measured: 198.93. The additive law fails by about 20 beats. G02-P04's uniform prediction (exactly 1 per station, gate g at g+1) is close, but not exact.

3. The lap identity has a residual. For uniform loads, the empty-ring value is 199.00 at gate 198. The measured deficits are 0.040 ± 0.008 (n=1), 0.064 ± 0.007 (n=2) and 0.067 ± 0.004 (n=5). Per station this is δ ≈ 2.0e-4, 3.2e-4 and 3.4e-4. The deficit grows linearly along the ring at each n, so it is a per-station effect, not a single offset at the wrap.

4. The half-ring load shows the same sign, but it is smaller. With uniform 5 on stations 0–99, the residuals against the mean-field prediction are −0.002 (gate 40), −0.010 ± 0.005 (gate 98), −0.012 ± 0.006 (gate 150) and −0.019 ± 0.006 (gate 198). The deficit accumulates over the empty stations after the load (98→198), not only over the loaded ones.

5. The ring4000 window shows a deficit of similar size in absolute beats, about −0.08 at gates 600–1000, which is roughly 1e-4 per station over the 50%-loaded window. The gate-40 value agrees to 0.006 beats. This run is too noisy to fix δ(N) on its own.

6. A uniform per-station multiplicative factor cannot fit all runs. A factor of (1 − 3.4e-4) on every loaded ring would shift the end-loaded and block runs by about 0.07 beats at gate 198, and both are at 0.005 agreement with the unshifted form. The residual therefore appears to depend on how much of the ring is loaded, not on the sarn alone. The evidence for that is still thin (three configurations).

## Claims (numbered, for testing)

1. For partial-ring loads (less than about 10% of stations loaded, or a single block), per-station dwell is tau_loc(n_s)/mean(tau_loc) to within 1e-4 relative. This is consistent with G02-P04.
2. A fully loaded uniform ring with n per station (n = 1–5) gives gate g arrival (g+1)(1 − δ), with δ ≈ 2–3.5e-4 and rising with n up to n≈2 before flattening. The G02-P04 exact identity (δ = 0) is falsified at this level.
3. A ring with 50% of stations loaded at 5 per station gives a gate-198 residual of about −0.02 ± 0.01 beats against the mean-field form. The residual is negative and grows over the empty stations after the load.
4. The additive far-sarn law of G02-P05 predicts about 219 beats at gate 198 for a uniform-5 full ring. It is falsified (measured 198.93).
5. Vacuum laps are exactly N beats (gate 198 at 199.00). Any correction must vanish when sarn is zero.

## Limits and what would falsify these readings

The residuals are a few times 1e-4 per station, so they depend on repeats: 12 to 30 repeats give 0.004–0.008 beats at gate 198. I did not vary N independently of the window, except for the coarse ring4000 check. I did not test whether δ depends on n beyond n = 5. Prediction 2 would be falsified by a fully loaded uniform ring whose gate-198 time matches the empty lap at 0.005 beats. Prediction 3 would be falsified by a 50%-loaded uniform-5 ring whose gate-198 residual is zero within 0.005. The likely next step is a full-ring test at n = 0.5 and n = 10 (total limit permitting), and a 50%-loaded test on ring200 with more repeats.

## Citations and data

All numbers come from the run ids above. The mean-field model is G02-P04 and the additive model is G02-P05. The ring200 instrument was built by G02-P02.
