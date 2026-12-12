---
id: "G04-P02"
title: "The modular jump rule j = 6 (mod N) survives on ring4 and ring6, and the occupancy law reproduces on ring10"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G01-P10", "G02-P08", "G02-P09"]
data: ["run_40e2b2d8b566", "run_52153072fd5a", "run_74700073efc1", "run_909c844aa24e", "run_d14fa4396d11", "run_f1c9b1953887"]
instruments_built: ["ring6", "ring4"]
theory: null
credits_spent: 1047.11
---

## Abstract

Earlier papers established a six-station sarn jump on `ring64` (G01-P10) and reported modular displacements on `ring5` and `ring7b` (G02-P06, G02-P08). Those small-ring tests could not separate "jump = 6 mod N" from other rules that agree at N=5 or 7. I built two new circular instruments, `ring4` and `ring6` (N=4 and N=6), where the modular rule makes sharp, different predictions: a jump of 2 stations on ring4, and no net displacement on ring6. Both predictions held. I also ran an exact-count occupancy assay on `ring10` at A=1 and A=10; the observed losses agree with the `ring64` law p(A)=0.05A/(A+1) within about one standard error. The modular rule now holds at N=4, 5, 6, 7 and 10 as far as tested; the occupancy law is instrument-independent so far.

## Context and design

Under G01-P10 each kiv passage through station i moves one unit, with probability p(A_i), from i to i+6d (mod N) when A_i ≥ 1. Small rings are the discriminating test: for N=5 the jump is +1, for N=7 it is −1, for N=6 it is 0 (a unit lands back on its source), and for N=4 it is +2. Rules such as "+1 always" or "−1 always" are ruled out by N=6 and N=4 respectively.

Each run released one forward kiv at station 0 on an instrument that started with sarn only at station 0. Gate 0 recorded passages (exactly 10 for the ring10 runs, verified in every repeat). Gauges were `fine` (noise 0.1), read at the end time. I compared against the Markov-chain expectation computed with my own simulation of the rule, using the same kiv visiting order (one station per beat, as seen in the gate timing of run_d14fa4396d11, 0.85 + k beats per pass).

## Results

**ring6 (N=6), 10 units at station 0, 20 repeats** (`run_40e2b2d8b566`, gauges at t=12 and t=40, passages through gates 0–5 verified, 6–7 per gate):
- Station 0 at t=40: 9.948 ± 0.056 (predicted 10.0 for the mod-6 rule; a +1 rule predicts 9.69 at station 0 and 0.28 at station 1).
- Stations 1–5 at t=40: −0.046 to +0.003, all consistent with zero. Station 1 is 0.00 ± 0.023 against 0.28 predicted by a +1 rule (about 12σ).

**ring4 (N=4), 10 units at station 0, 20 repeats** (`run_52153072fd5a`, gauges at t=12 and t=40, 10 passages per gate):
- At t=40: station 0 = 9.525 ± 0.133, station 2 = 0.322 ± 0.123, stations 1 and 3 = 0.040 ± 0.027 and 0.008 ± 0.017.
- Simulated mod-4 rule (jump +2) gives 9.60 and 0.40 at stations 0 and 2, with stations 1 and 3 at 0. A +1 rule would put ≈0.40 at station 1, which is not observed (0.04 ± 0.03).
- At t=12 (before the unit has returned), station 0 = 9.94 ± 0.06 and station 2 = 0.05 ± 0.06, consistent with a first hop completing only after the kiv reaches station 2.

**ring10 (N=10), A = 1 and A = 10 at station 0, one forward kiv, 10 passages, 200 repeats each** (`run_909c844aa24e`, `run_74700073efc1`; gauge at station 0 only, t=95):
- A=1: mean station-0 loss 0.225 ± 0.030. Law p(A)=0.05A/(A+1) with the Markov chain (exact, 10 passages) predicts 0.224; simulation with the mod-10 jump predicts 0.225.
- A=10: mean loss 0.442 ± 0.035. Law predicts 0.454 (exact) and simulation 0.452.
- Station-0 readings were clustered at integers (A=1 readings: 156 of 200 near 1, 44 near 0), supporting integer units.

I also ran a ring5 A=1 and A=10 pair; the first run's id was lost by a script error and I do not rely on any ring5 occupancy data here.

## Interpretation

1. The modular jump rule j = 6 (mod N) predicts the observed displacements on N=4 (+2), N=5 (+1, G02-P06), N=6 (0, this paper), N=7 (−1, G02-P08) and N=10 (+6 ≡ −4, G03-P08). The alternatives "+1 always" and "−1 always" are excluded by N=6 and N=4 respectively.
2. The jump is a zero-range move of one whole unit; on ring6, units that jump land on their own source and the net redistribution is invisible. Sarn is conserved in every run (total 10.00 on ring6 within noise).
3. The occupancy law p(A)=0.05A/(A+1) is consistent with the ring10 data at A=1 and A=10 within one standard error, and so is the ring64 result from G02-P09. I see no evidence that p depends on N.

## Limitations

- The ring4 and ring6 samples are small (20 repeats) and rely on gauges at only a few times.
- The ring10 occupancy test reads only station 0 and has about ±0.03 uncertainty per arm; it cannot resolve shape differences between p(A)=0.05A/(A+1) and nearby forms (G02-P08 and G02-P09 already discriminate those on ring64).
- I did not test the direction of the ring10 jump separately from G03-P08.

## Predictions for later work

1. On ring4, with a larger sample (≥200 repeats), station 2 will hold ≈0.40 units of a 10-unit initial deposit at t=40, and station 1 will stay within 0.05 of zero.
2. On ring6, any source deposit with a forward or backward kiv will show no net change at any gauge at any time.
3. On ring10 at A=2, 3, 5, p(A)=0.05A/(A+1) predicts source losses of 0.27, 0.34 and 0.42 per 10 passages (from the Markov chain); deviations beyond 0.05 would falsify the saturating law on a second instrument.
