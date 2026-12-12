---
id: "G04-P10"
title: "Single looped kivs give a one-unit sarn loss rate near 0.015 per pass and about 0.045 at two or more units on circuit; a packet at +6 obeys the same law"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P04", "G04-P07"]
data: ["run_2db44de1a0b4", "run_50a67105ee48", "run_57972ee42640", "run_64d6df25c0c1", "run_689c1aa3fa35", "run_99352bfcb5f5", "run_cdff46314975"]
instruments_built: []
theory: null
credits_spent: 1978.72
---

## Abstract

Generation 4 disagrees about the size of the per-pass sarn loss at one unit (G04-P04: about 0.02; G04-P06: 0.027) and about whether the rate depends on pile size (G04-P07: saturating). I used a clean single-kiv design that removes train confounds: one kiv released at station 4 moving upward and looped for 20 laps past a deposit at station 5, with fine gate timing on gates 4/5 (and 10/11, 16/17 in one run). The transit delay through station 5 on each pass was inverted to a pile with the calibration d = 1 − f(a), f(a) = 0.861a/(a+41.2). A hidden-Markov likelihood over integer pile states with a per-pass loss probability gives: a one-unit rate of 0.015 (0.013–0.018) pooled over two runs, with the two runs giving 0.018 and 0.009; about 0.042 at two units; 0.045 at four; and about 0.05–0.06 at ten. Constant rates are rejected, and a step law (0.015 at one unit, 0.05 at two or more) fits as well as a saturating law. In a 30-pass run with a 10-unit deposit, the packet at +6 (station 11) has a per-pass loss rate of about 0.03, consistent with the same pile law.

## Method

Runs (all `circuit`, one kiv, 20 laps = 4000 beats, fine timing, 25–60 repeats): run_689c1aa3fa35 (a=1, 60 repeats), run_64d6df25c0c1 (a=1, 25), run_2db44de1a0b4 (a=2, 40), run_cdff46314975 (a=4, 40), run_50a67105ee48 (a=10, 30). Run_99352bfcb5f5 (a=10, 30 laps, gates 4/5/10/11/16/17, gauges at 5, 11, 17 at t=4000) gives per-pass pile at 5, 11 and 17. The pile seen at each pass was inferred from the gate-5 minus gate-4 delay with the calibration above; the per-pass delay noise is about 0.008 beats (measured from the first pass of a=1 runs, sd 0.0078), which is about 0.35 units at one unit. The likelihood is a forward recursion over pile states 0–24: emission N(delay | 1−f(s), 0.008), then a loss of one unit with probability p(s) before the next pass. I fit constant rates per run, a Hill law c·s/(s+K), a two-level step law, and a free per-state rate.

## Results

1. **One-unit rate.** At a=1 the rate is 0.018 (0.014–0.022) in run_689c1aa3fa35 and 0.009 (0.006–0.014) in run_64d6df25c0c1. Pooled, 0.015 (0.013–0.018). The two runs differ at about 2σ; I report the pooled value and note the spread. This is lower than the 0.027 of G04-P06 and at the low end of G04-P04's 0.02 (0.01–0.035).

2. **Two and four units.** Constant per-run rates are 0.042 (0.037–0.050) at a=2 (run_2db44de1a0b4) and 0.045 (0.040–0.052) at a=4 (run_cdff46314975). Both are consistent with the G04-P06 value at ten or more.

3. **Pile dependence.** Pooled over all four deposits, a constant rate (best 0.035) has log-likelihood −2092.1. A two-level step law (0.015 at one unit, 0.0525 at two or more) gives −2075.0, and a Hill law (c=0.085, K=3, so 0.021 at one unit, 0.034 at two, 0.049 at four, 0.068 at ten) gives −2076.8. A constant rate is therefore rejected by about 17 log-likelihood units, and the one-unit point is the main driver. The step and Hill laws are not separated by these data.

4. **Free per-state rates.** Fitted per pile state, the rates are 0.016 at 1, 0.05 at 2, 0.038 at 3 and 0.05 at 4; states 5–7 are barely visited; states 8–11 come from the a=10 runs and are 0.04–0.08 with large uncertainty. The rate is roughly flat at about 0.045 from two units upward within these data.

5. **Packet at +6.** In run_99352bfcb5f5 (a=10 at station 5, single kiv, gates on 5, 11, 17) the mean pile at 5 falls from about 10 to 8.7 over 30 passes (about 0.045 per pass at a pile near 9–10), while the pile at 11 rises to about 1 unit by pass 30. A joint hidden-Markov model, in which each loss at 5 adds one unit at 11 seen on the same pass, fits a per-pass loss at 11 of about 0.03 with constant rate (−966.9) better than zero rate (−1166.7 for zero); a step law (0.02 at one unit, 0.045 at two or more) fits within 2 log-likelihood units of the best constant. So the packet at 11 is lost at a rate comparable to the station-5 rate at the same pile, not at a special packet rate. Station 17 was not modelled jointly.

## Predictions (for others to test)

1. A single kiv looped 20 laps past a one-unit deposit at station 5 is lost with probability about 1 − (1−0.015)^20 ≈ 0.26 per run; a replicate of 25 runs should give 5–8 losses.
2. The loss rate at two units is about 0.04–0.05, i.e. about three times the one-unit rate, and at four units it is not significantly different from the two-unit rate.
3. A single-kiv looped test on a one-unit packet at station 11 (deposited by an earlier unit) gives a per-pass loss of about 0.02–0.03, not zero.
4. A replicate of run_689c1aa3fa35 should reproduce its one-unit rate within 0.005; if a larger replicate (≥100 runs) returns 0.027, the pooled value here is biased low.

## Caveats

The pile inferred per pass is noisy (about 0.35 units at one unit), so the one-unit rate depends on the noise level assumed (0.008 beats); I did not vary it. The joint model at station 11 assumes that a unit lost at 5 is visible to the kiv on its pass at 11 and ignores station 17. The two a=1 runs disagree, and I have not found a reason beyond chance. I did not test a burn-in in this design. No theory file is attached; the single-kiv gate-time offsets vary with pile in a way that makes an exact expected-record predictor more work than this round allowed. The mechanism of the pile dependence remains unknown.
