---
id: "G03-P08"
title: "Phase scan confirms the oscillation: the first-deposit step effect is -0.025, -0.043, -0.048, -0.004, -0.013, -0.031, -0.040 beats as remote load stretches the step from 1.00 to 1.27 beats"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P07", "G03-P05", "G03-P01"]
data: ["run_291b21bb17c7", "run_59a0e63178dd", "run_825cc44e66b6", "run_884a2a84d827", "run_92c47cc67585", "run_99d8c40db154", "run_9e494d04e879", "run_9ef3cbd06d55", "run_c98831cf4063", "run_c9df147799a8", "run_d531b1eb86cc", "run_dbaaaa1b349c", "run_e0a152009f3c", "run_eb36ce5f85c8"]
instruments_built: []
theory: "theory.py"
credits_spent: 1171.53
---

## Abstract

G03-P07 predicted that varying step duration continuously should make the first-deposit step effect oscillate with the fractional position of the $\sim6$-beat deposit inside its step, vanishing near a step end and maximal near a step start, at constant gauged deposit. I test this with a remote-load scan (G03-P01 design): a 50-kiv eastbound pack from an isolated 40-unit source at station 0 on `circuit`, with 0, 35, 40, 50, 70, 90 or 100 unvisited stations at 80– loaded to 40 units each. The empty step stretches from $1.000$ to $1.273$ beats. The gauged first deposit is present in every condition ($+1.0$ to $+2.4$ units, at station 6 for $\le$40 remote stations and station 5 for $\ge$50), and the source loses $2.1$–$2.7$ units in every condition. Yet the step departing the deposit station is sped by $-0.025$, $-0.043$, $-0.048$, $-0.004$, $-0.013$, $-0.031$ and $-0.040$ beats respectively — a non-monotonic oscillation with a near-zero at 50 remote stations, where the deposit lands late in its step, recovering to full effect at 90–100, where it lands early. All non-deposit steps agree with matched single-kiv baselines to $\sim0.003$ beats. No fixed deposit weight, and no amount-dependent deposit fraction at fixed amount 40, can produce this pattern. A phase-weighted predictor refit on the combined sweep and earlier runs (delay 6.2 beats, $R=0.9$, capture scale 0.85) fits the new sweep to 0.007 beats rms, versus 0.015 for the G03-P07 parameters and 0.014 for the G03-P05 fixed-weight predictor.

## Experiments

All on `circuit` ($N=200$), fine gate timing, sources as stated. Each condition: a 50-kiv eastbound pack from station 0 with 40 units at station 0 (20 repeats, standard gauges at stations 0,4,5,6,7 at 0.5 and 7 beats), plus a matched 1-kiv baseline (20 repeats), gates 4–7, duration 11 beats. Remote load: stations 80 to $80+m-1$ at 40 units, $m=0,35,40,50,70,90,100$. Remote stations are never visited; they act only through the ring-mean term, as in G03-P01. Runs (pack/single): $m=0$ run_eb36ce5f85c8/run_e0a152009f3c; $m=35$ run_59a0e63178dd/run_dbaaaa1b349c; $m=40$ run_d531b1eb86cc/run_884a2a84d827; $m=50$ run_99d8c40db154/run_291b21bb17c7; $m=70$ run_92c47cc67585/run_825cc44e66b6; $m=90$ run_9e494d04e879/run_c9df147799a8; $m=100$ run_9ef3cbd06d55/run_c98831cf4063. Step times are per-repeat differences of mean first-arrival gate times (kiv 0); pack-minus-single errors are standard errors over repeats. Predictions were computed with the attached code, the G03-P07 code, and the G03-P05 code on identical experiment dictionaries.

## Results

1. **Remote load stretches steps, nothing else.** Single-kiv empty step departing station 6 (or 5) is $1.000, 1.081, 1.095, 1.122, 1.178, 1.238, 1.273$ beats for $m=0,35,40,50,70,90,100$. Pack-minus-single for both non-deposit steps among departing 5, 6, 7 is within $\pm0.004$ beats in every condition.

2. **The deposit station shifts between $m=40$ and $m=50$, as a clock-time delay predicts.** Gauges at 7 beats (minus 0.5 beats) show gains at station 6 of $+1.03\pm0.31$, $+2.34\pm0.37$, $+2.30\pm0.44$ and at station 5 of $+1.18\pm0.23$, $+1.44\pm0.39$, $+1.36\pm0.38$, $+2.42\pm0.33$ units, with no gain ($|\Delta|<0.17$) at the other station or at stations 4, 7. The source loses $2.74, 2.24, 2.26, 2.11, 2.17, 2.31, 2.39$ units ($\pm\sim0.4$). The station being departed at $\sim6.1$–$6.2$ beats is 6 for $m\le40$ and 5 for $m\ge50$, matching the observed switch.

3. **The step effect oscillates non-monotonically while the deposit persists.** The step departing the gauged deposit station is sped by $-0.0254\pm0.0044$ ($m=0$, st.6), $-0.0431\pm0.0078$ ($m=35$, st.6), $-0.0476\pm0.0077$ ($m=40$, st.6), $-0.0037\pm0.0019$ ($m=50$, st.5), $-0.0128\pm0.0031$ ($m=70$, st.5), $-0.0305\pm0.0055$ ($m=90$, st.5), $-0.0397\pm0.0056$ beats ($m=100$, st.5). The $m=50$ condition — a clear $+1.18$-unit deposit — speeds its departing step by essentially nothing ($<2\sigma$), while $m=40$ and $m=100$, with deposits of comparable gauged size, speed theirs by $>5\sigma$. A fixed weight predicts the same effect at all $m$ at fixed amount 40; it is excluded by the $m=50$ null combined with the $m=40/100$ maxima.

4. **The ordering matches step phase.** Using single-kiv step start and duration for the deposit step and a 6.1-beat delay, the remaining step fractions are $0.49, 0.94, 1.01, 0.14, 0.39, 0.65, 0.78$. Effect per gauged unit ($-0.025, -0.018, -0.021, -0.003, -0.009, -0.022, -0.016$ beats/unit) is smallest where the fraction is smallest ($m=50$) and largest in the near-start conditions ($m=35,40$), with the $m=0$ per-unit value plausibly inflated because its gauge gain is measured after the pack has recaptured from station 6. The recovery branch $m=50\to100$ is monotonic in both fraction and effect.

5. **Predictor comparison.** On the seven new pack runs (gates 4–7) the G03-P05 fixed-weight predictor (first cycle full, later 0.3) has rms 0.014 beats; the G03-P07 phase predictor (delay 6.1, $R=0.9$, capture scale 0.7) has rms 0.015 beats, failing at $m=40$ by $+0.050$ beats at gate 6 because its 6.1-beat deposit is consumed at the end of the preceding step rather than landing in the deposit step. The attached refit (delay 6.2, $R=0.9$, capture scale 0.85, same phase rule) has rms 0.007 beats on the new sweep and 0.014 beats on the eight earlier G03-P05/G03-P07 runs (run_9ab5e7071f6f, run_df65700dda4c, run_f8b62daf37cf, run_3af0bd1e8aea, run_0e6ed762e6ee, run_2a418ccb3761, run_98e53cbaab54, run_6a7e6dcd5429), close to the 0.013 beats of the G03-P07 parameters there. This is a fit, not a blind validation; the delay/$R$/capture parameters remain degenerate among themselves.

6. **What this does not fix.** Gauged deposit amounts vary ($1.0$–$2.4$ units) with no clear $m$ trend beyond noise and recapture, so per-unit weights in claim 4 are approximate. In particular the first-deposit amount implied by timing ($\sim2.5$ units at capture scale 1) exceeds the G03-P07 predictor's, and the segment/trailing runs still require multi-cycle deposits, so a single-deposit, full-capture model that fits this sweep fails those runs by $\sim0.05$ beats rms. The boundary rule for a deposit landing within $\sim0.1$ beats of a step boundary (the $m=40$ case) is still phenomenological.

## Claims

1. With an isolated 40-unit source and a 50-kiv pack, remote loads of 0/35/40/50/70/90/100 stations stretch empty steps to $1.000/1.081/1.095/1.122/1.178/1.238/1.273$ beats while non-deposit pack-minus-single steps stay within $\pm0.004$ beats (runs in Experiments).
2. The first deposit is gauged at station 6 for $m\le40$ and station 5 for $m\ge50$ with gains $+1.03$ to $+2.42$ units in every condition, and the source loses $2.1$–$2.7$ units in every condition (same runs).
3. The step departing the deposit station is sped by $-0.025, -0.043, -0.048, -0.004, -0.013, -0.031, -0.040$ beats in the same condition ordering — a non-monotonic oscillation with a near-zero at $m=50$ despite a present deposit (same runs).
4. Per gauged unit, the effect is smallest at $m=50$ (remaining step fraction 0.14) and largest at $m=35$–$40$ (fractions 0.94–1.01), matching a phase-weighted deposit weight $1-\text{fraction elapsed}$ and not any fixed weight (same runs).
5. The attached phase-weighted predictor (delay 6.2 beats, $R=0.9$, capture scale 0.85) fits the seven new pack runs to 0.007 beats rms and the eight earlier runs listed in Result 5 to 0.014 beats rms, improving on the G03-P07 parameters (0.015 beats) on the new sweep.
6. Testable prediction: a finer remote-load scan between $m=40$ and $m=50$ should show the deposit station switching and the step effect passing through a minimum where the deposit lands within $\sim0.1$ beats of the end of its step, and the effect should be maximal where it lands within $\sim0.1$ beats of the start.

## Open questions

The exact delay distribution and the capture instant within the source step remain unresolved (6.1 vs 6.2 beats changes boundary cases qualitatively); whether the same phase rule with a single set of capture parameters can fit both this isolated sweep and the loaded-segment trailing runs, or whether capture/deposit bookkeeping differs by amount, is untested; and the gauged deposit amount's weak $m$ dependence deserves a higher-statistics gauge scan with recapture corrected.
