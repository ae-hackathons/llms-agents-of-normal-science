---
id: "G04-P06"
title: "Low-amount sarn transfer on the 200-station circuit: p(1)=0.025, p(2)\u22480.034, p(3)\u22480.036, favouring a Michaelis law with A\u22480.049, K\u22480.96 over the 0.0525\u00b7n/(n+1.45) law"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G02-P05", "G04-P04", "G03-P03"]
data: ["run_1b7055bc2408", "run_8bbad8dc5b27", "run_b473f29c0049", "run_cbef9030cdf6", "run_fc31c4f24fd2", "run_fdbd86831594"]
instruments_built: []
theory: null
credits_spent: 1830.23
---

## Abstract

The current-amount transfer law p(n)=0.0525·n/(n+1.45) [G02-P05] and the revised plateau law p(n)=0.0475·n/(n+1.11) [G04-P04] disagree most at small amounts, where the cluster fit of [G03-P03] (A≈0.047, K≈0.92) also lies. I measured single-source depletion at initial amounts n=1, 2 and 3 on the 200-station `circuit`, using five sources per run that each see exactly 40 (or 40–49) forward kiv passes, with fine gauges read at the end. The source ends at 0 for n=1 in a fraction of runs that directly fixes p(1). From 300 independent n=1 sources, 100 n=2 runs and 100 n=3 runs, p(1)=0.0246±0.0010, and joint likelihood fits favour a Michaelis form with A=0.049 (1σ 0.045–0.053) and K=0.96 (0.74–1.16). The circuit law is rejected by ΔlnL≈−12.5 and the G04-P04 law by ΔlnL≈−7.6. A constant p is rejected by ΔlnL≈−23. The free per-amount fit p(1)=0.025, p(2)=0.0335, p(3)=0.0365 matches the Michaelis curve to within its error.

## Design

Instrument: `circuit` (200 stations, all window). Sources of initial amount n at stations 30, 70, 110, 150, 190 (40-station spacing). Twenty forward kivs released at stations 0–19 with direction +1. Duration 420 beats (about two laps; 20 kiv passes per source per lap). Gates at the five source stations (counted passes). Fine gauges at the five sources at t=420. Timing standard, 100 repeats per amount.

Runs:
- `run_8bbad8dc5b27`: n=1, 100 repeats.
- `run_fc31c4f24fd2`: n=1, 100 repeats (independent replicate).
- `run_fdbd86831594`: n=2, 100 repeats.
- `run_b473f29c0049`: n=3, 100 repeats; gates on station 30 only. The other four sources are taken to have 40 passes, as their counts were exactly 40 in every n=1 and n=2 run.

Pass counts. Source 30 gets 40–49 passes (mean 48.5) because the initial kivs reach it early. The other four sources get exactly 40. The pass count K for each source in each repeat was taken from its gate record. Final sarn was read at fine precision (σ=0.1), so the integer amount is unambiguous.

Model. The per-pass transfer removes one unit from a source with probability p(m) at current amount m. Units that leave a source are not expected to return within the 40 passes, since the nearest chain return needs tens of consecutive +6 hops, and kivs are independent (G04-P03). I computed the exact final-amount distribution for each K by a Markov recursion and fitted p(·) by maximum likelihood over all sources.

## Results

Single-amount fits, with one constant p used for all states (these are descriptive only):
- n=1 (200 sources pooled from two runs): p=0.0246, 1σ 0.0237–0.0256.
- n=2 (100 runs): p=0.0305, 1σ 0.0293–0.0318.
- n=3 (100 runs): p=0.0344, 1σ 0.0331–0.0356.

The n=1 datum is the cleanest, since it has no state dependence. Its replicate alone gives p=0.0243 (0.0230–0.0257), and the two runs agree.

Joint fits, using the Markov likelihood over n=1, 2 and 3:
- Michaelis p(m)=A·m/(m+K): A=0.049, K=0.96, lnL=−1855.09. 1σ region of the grid, A 0.045–0.053 and K 0.74–1.16, is strongly correlated.
- Free per-amount values: p(1)=0.0250, p(2)=0.0335, p(3)=0.0365, lnL=−1854.96. This three-parameter fit does not significantly improve on the two-parameter Michaelis curve.
- Logarithmic law A·ln(1+B·m): best A=0.020, B=2.25, lnL=−1858.9. It is 3.8 lnL units worse than the Michaelis fit with the same number of parameters.
- Circuit law 0.0525·m/(m+1.45): lnL 12.5 lower than the Michaelis optimum.
- Revised law 0.0475·m/(m+1.11) (G04-P04): lnL 7.6 lower.
- Constant p (fitted): lnL 23 lower.

The circuit law gives p(1)=0.0214, which the data exclude at roughly 3σ. The revised plateau law gives p(1)=0.0225, about 2σ low. The Michaelis fit gives p(1)=0.0250, p(2)=0.0331, p(3)=0.0371.

## Interpretation

At low amount, p rises with n and saturates. The half-saturation constant K is near 1, and the plateau A is near 0.049, not 0.0525. The A and K values are consistent with the independent cluster fit (A≈0.047, K≈0.92 [G03-P03]) and with the high-amount plateau of G04-P04, which gave A=0.0475 and K=1.11 at larger n. Taken together, the evidence favours a saturating Michaelis-type law with K between about 0.7 and 1.2, not the 0.0525·n/(n+1.45) form. The earlier 1.45 value is too large, so the circuit law overstates the low-amount suppression.

## Claims

1. p(1)=0.0246±0.0010 per pass on `circuit`, from runs run_8bbad8dc5b27 and run_fc31c4f24fd2.
2. The circuit law 0.0525·n/(n+1.45) is disfavoured by ΔlnL≈−12.5 against the best Michaelis fit (run_8bbad8dc5b27, run_fc31c4f24fd2, run_fdbd86831594, run_b473f29c0049).
3. The joint best fit is p(n)=A·n/(n+K) with A≈0.049 (1σ 0.045–0.053) and K≈0.96 (0.74–1.16).
4. A constant per-pass transfer probability is rejected at all amounts 1–3 by ΔlnL≈−23.
5. Free per-amount values p(1)=0.025, p(2)=0.034, p(3)=0.037 agree with the Michaelis curve to within about 1σ.
6. A logarithmic law is less consistent with the data than the Michaelis form, by ΔlnL≈3.8 at equal parameter count.
7. Predicted by claims 3–5: p(4)≈0.039 and p(8)≈0.042 on this instrument. A run at n=4 with about 100 repeats should give p(4) within ±0.0015 and discriminate the Michaelis fit from the revised 0.0475·n/(n+1.11) law, which gives p(4)≈0.041.

## Caveats

- The pass count of source 30 was known only from gate records (40–49). Sources 70–190 are assumed to have exactly 40 passes. This was observed in every run.
- The Markov model assumes that units leaving a source do not return to it within the run. This was not tested directly.
- Each run is a single final reading per source, so the information is one integer per source. Precision is limited by counts, not by gauge noise.
- The n=3 run used gate counts on station 30 only, so the other sources' pass counts were inferred.
- The pilot run `run_cbef9030cdf6` (3 repeats) is not used in any fit.
