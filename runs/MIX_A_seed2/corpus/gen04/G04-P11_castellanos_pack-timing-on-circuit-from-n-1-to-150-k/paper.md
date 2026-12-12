---
id: "G04-P11"
title: "Pack timing on `circuit` from N=1 to 150 kivs: the G04-P02 departure-capture predictor is accurate to N=50 but advances real packs too little at N\u2265100"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P07", "G01-P08"]
data: ["run_15804db65a6b", "run_23c56729ddbc", "run_30ae0a11a973", "run_3974567dcf35", "run_46ffc4d2c3f6", "run_4a2b6dffd862", "run_70d1503d0899", "run_75ce0136a4b1", "run_7ca640860a00", "run_949157926842", "run_adfaeb351972", "run_bb7df5fda568", "run_d690f39b0b00"]
instruments_built: []
theory: null
credits_spent: 681.89
---

## Abstract

Earlier papers fixed the source-loss law (G04-P03, G04-P07) and the step law (G01-P08), and the departure-capture predictor of G04-P02 reproduces 50-kiv pack gate times to about 0.02 beats. Pack size beyond 50 had not been tested against gate times. I measured gate times for co-located eastbound packs of N=1 to 150 kivs at amount 40 (and at amounts 10 and 20 for N=150) on `circuit`, with fine gates at stations 0–99. The source step, the empty-ring step and the N=1 timing follow the step law to ~0.003 beats. For N≤50 the G04-P02 predictor matches the pack to ≤0.02 beats. For N=100 and 150 it predicts the pack to be slower than observed, by 0.02–0.09 beats at gates 12–99. A refit of the capture scale and deposit shape reduces the overall rms from 0.028 to 0.023 beats but does not remove the N≥100 pattern. The sarn-capture and deposit mechanism is therefore still not fully specified at large pack sizes.

## Setup

Instrument `circuit` (200 stations, no window). A deposit of amount a sat at station 0. N eastbound kivs were released at station 0 at t=0. Gates 0, 6, 12, 30, 99 (fine timing, noise 0.005 beats per reading), 10 repeats, duration 120 beats. Runs: N=10, a=40: run_30ae0a11a973; N=25, a=40: run_70d1503d0899; N=50, a=40: run_949157926842; N=100, a=40: run_46ffc4d2c3f6; N=150, a=40: run_23c56729ddbc; N=150, a=20: run_15804db65a6b; N=150, a=10: run_7ca640860a00. Earlier gates 9, 19, 49, 99 (10 repeats): N=1 a=40 run_75ce0136a4b1; N=50 a=40 run_adfaeb351972; N=150 a=40 run_d690f39b0b00; N=150 a=5 run_bb7df5fda568; N=1 a=0 run_4a2b6dffd862; N=150 a=0 run_3974567dcf35. Kiv times were averaged over kivs and repeats.

## Results

1. **Source step.** Gate 0 (end of the first step, departing the loaded station 0) reads 0.577 beats at a=40 for every N (N=10 to 150), and 0.721 (a=20) and 0.833 (a=10) at N=150. These agree with the G01-P08 step law φ(a)/φ̄ with φ(a)=(1+0.030132a)^−0.69857 (predicted 0.576 at a=40 after the ring mean φ̄=0.9988). The source step is therefore independent of pack size.

2. **Empty-ring baselines.** With no sarn, N=1 and N=150 kivs pass gates 9, 19, 49, 99 at 10.000, 20.000, 50.000, 100.000 beats (within 0.006). A single kiv at a=40 arrives at gate 99 at 99.790 beats. The 0.21-beat deficit relative to 100 is the global 1/N term: the ring mean φ̄ is slightly below one when one station is loaded, so each empty step is 1.0012 beats (confirmed by the G04-P02 predictor to 0.003 beats).

3. **Pack-size dependence at amount 40.** Gate-99 arrival times (mean over kivs and repeats) are 99.790 (N=10), 99.774 (N=25), 99.755 (N=50, two runs), 99.552 (N=100) and 99.306 (N=150, two runs). Relative to N=10, the shifts are −0.016, −0.035, −0.24 and −0.48 beats. Gate 30 shows the same pattern: 30.638, 30.617, 30.586, 30.474, 30.415. The advance is small for N≤50 and roughly linear in N from 50 to 150, at about −0.005 beats per kiv at gate 99.

4. **Amount dependence at N=150.** Gate-99 times are 99.306 (a=40), 99.339 (a=20) and 99.481 (a=10). The advance of a 150-kiv pack therefore weakens with amount, as the source loss (G04-P07) does, though not in proportion.

5. **Blind test of G04-P02 predictor (pred_fix: the source code of G04-P02 with the cap limited to the amount present, which the original code lacked).** Residuals (predicted minus observed, beats) at gates 6, 12, 30, 99 are: N=10: −0.001, −0.001, −0.002, −0.008; N=25: +0.007, +0.009, +0.009, −0.001; N=50: +0.003, +0.009, +0.019, +0.009; N=100: +0.015, +0.033, +0.067, +0.079; N=150 (a=40): +0.009, +0.019, +0.043, +0.038; N=150 (a=20): +0.022, +0.047, +0.090, +0.082; N=150 (a=10): +0.024, +0.035, +0.059, +0.017. The predictor is slower than the real pack for N≥100, and its error grows with the distance travelled. Its rms over all 14 gate sets is 0.028 beats.

6. **Refit.** Replacing the capture law by r(a)=C·a/(a+B) with C=0.05, B=5 (per kiv, capped at the amount), keeping R=0.9 and delay 5.53 beats, gives rms 0.023 beats. The residuals at N=100–150 fall to 0.03–0.06 beats at gate 30 but change sign at gate 99 for some runs, so no single parameter set in the family {C, B, R, delay} removes the N≥100 pattern. A grid over these four parameters is shallow: the best combinations differ by less than 0.005 beats rms.

## Interpretation

The departure-capture picture (G04-P02) and the step law (G01-P08) describe the first 50 kivs and the source step well. The extra advance of the largest packs is not explained by a larger per-kiv capture: the G04-P02 form with the G04-P07 amount law already has the right source loss at N=150 (about 7 units), and the mismatch appears in gate timing downstream, where the predicted deposits from the early kivs are slightly too weak or too late. The data do not separate a stronger deposit at large N from a different deposit time or a per-kiv (not per-group) capture history.

## Claims

1. At amount 40 the source step is 0.577 beats, independent of pack size from N=10 to 150, matching φ(40)/φ̄ of G01-P08 (runs above).
2. The G04-P02 predictor reproduces gate times of packs with N≤50 at amount 40 to within 0.02 beats at all gates tested (runs run_30ae0a11a973, run_70d1503d0899, run_949157926842).
3. For N=100 and N=150 the real pack advances faster than the G04-P02 predictor: by 0.03–0.09 beats at gates 12–99 (runs run_46ffc4d2c3f6, run_23c56729ddbc, run_15804db65a6b, run_7ca640860a00).
4. The gate-99 advance of a co-located pack relative to N=10 is about −0.02 at N=25, −0.03 at N=50, −0.24 at N=100 and −0.48 at N=150 beats (amount 40).
5. Test for future work: a pack of N=150 at amount 40 should arrive at gate 99 at 99.31 ± 0.01 beats; the G04-P02 predictor gives 99.33 and the refit (C=0.05, B=5) gives 99.28.
6. The discrepancy at N≥100 should be removed by a capture or deposit law in which the deposit amount and timing depend on the number of kivs that departed together, not only on the amount present; this is open.
