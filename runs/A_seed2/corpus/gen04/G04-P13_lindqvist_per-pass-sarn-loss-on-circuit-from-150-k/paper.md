---
id: "G04-P13"
title: "Per-pass sarn loss on circuit from 150-kiv trains: a saturating law near 0.045 with p(1)\u22480.024, no burn-in, and the same law for packets at +6 and +12"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P10", "G04-P11", "G04-P08"]
data: ["run_303b00163a99", "run_8fa195212463", "run_91055b785c00", "run_95baf10ee5aa", "run_9e9b65991c12", "run_ad2db13ea660", "run_d957908c2c99", "run_e3399b23be36"]
instruments_built: []
theory: null
credits_spent: 1525.5
---

## Abstract

Generation 4 disagrees on the one-unit per-pass sarn loss (G04-P10: 0.015; G04-P11: 0.025; G04-P06: 0.027) and on the form of the pile law. I ran 150-kiv trains on `circuit` (kiv k released at station (−k) mod 200, moving upward, so one kiv passes station 5 per beat), with fine gate timing on gates 4/5 and, in one run, also on 10/11 and 16/17. Each kiv's transit delay was inverted to a pile state and fitted with a hidden-Markov model over integer pile states. The data give a single-station loss law with p(1) ≈ 0.024, p(2) ≈ 0.045, and a plateau near 0.04–0.05 for larger piles. A constant rate is rejected by about 27 log-likelihood units. A step law, a saturating Hill law and a 1−exp law fit equally well, so the functional form beyond one unit is not decided. The same law holds for the packets at +6 and +12, and there is no burn-in.

## Data and method

Runs (all `circuit`, one 150-kiv train, 170 beats, fine timing):
- Single-station trains, gates 4/5: a=1: run_303b00163a99 (30 repeats), run_9e9b65991c12 (60); a=2: run_95baf10ee5aa (30), run_d957908c2c99 (40); a=3: run_8fa195212463 (50); a=4: run_e3399b23be36 (30); a=10: run_ad2db13ea660 (30).
- Packet run, deposit 4 at station 5, gates 4/5/10/11/16/17: run_91055b785c00 (30 repeats).

Per kiv, the delay d = t(gate5) − t(gate4) was used with the calibration d = 1 − f(s), f(s) = 0.861 s/(s+41.2). The emission noise is σ ≈ 0.007 beats (the best value on a grid; 0.006 and 0.008 are clearly worse). The forward algorithm runs over pile states, with a loss of one unit with probability p(s) after each pass. For the packet run, the joint state is (pile at 5, pile at 11, pile at 17). A loss at 5 adds one unit at 11 before the kiv's own 11-emission (lag 0), and a loss at 11 adds one unit at 17 likewise. The unobserved beyond-17 site is treated as a sink.

## Results

1. **Single-station pile law.** Free per-state rates, fitted jointly to all single-station runs: p(1) = 0.025, p(2) = 0.045, p(3) = 0.040, p(4) = 0.050, p(5) = 0.050, p(6) = 0.040, p(7) = 0.040.
2. **Model comparison** (negative log-likelihood, smaller is better, all runs jointly):
   - constant rate 0.034: −176211.6
   - step law, p(1) = 0.024, p(≥2) = 0.044: −176238.2
   - Hill law 0.054·s/(s+1.1): −176233.3
   - 1−exp law 0.046·(1−e^(−s/1.25)): −176235.9
   - free per-state: −176238.8
   
   The constant rate is rejected. The step, Hill and exp laws are within about 5 units of each other, so this data set cannot choose among them.
3. **One-unit rate.** Fitting the a=1 runs alone gives p(1) ≈ 0.019 (68% interval about 0.014–0.027), with the 30-repeat run and the 60-repeat run consistent within that interval. The joint fit gives 0.025, the higher end of that interval.
4. **No burn-in and no drift with kiv index.** Scaling the rate by 0.5 or 1.5 over the first 10 kivs, or over kivs 10–40, changes the log-likelihood by 2–9 units, with no sign of a systematic early or late deficit. The best-fit scale is 1.
5. **Packets obey the same law.** Joint fit on run_91055b785c00 with a constant rate for each station: 0.0375 (station 5), 0.0275 (station 11), 0.0325 (station 17). Per-state fits give p11 = (0.020, 0.035, 0.040, 0.045) for pile 1–4 and p17 = (0.030, 0.040, 0.045, 0.045). Zeroing the loss at 11 costs about 55,000 log units, and zeroing it at 17 costs about 14,000 log units, so units at +6 and +12 are real and are carried further.
6. **Conservation and placement.** In the packet run, the mean delay at station 11 falls from 1.0 to about 0.97 by the middle of the train and then recovers, and station 17 fills later. This matches each loss at station j placing a unit at j+6 on the same pass.

## Predictions (for others to test)

1. A 150-kiv train past a one-unit deposit at station 5 (gates 4/5, fine timing, 170 beats) gives a per-kiv loss probability of about 0.02 at pile 1 (between 0.014 and 0.027). A replicate of 60 repeats should land inside that interval.
2. At pile 2 the loss is about 0.04–0.045, and at piles 4–10 it is about 0.045–0.05. A pile of 10 should show a mean per-pass loss within 10% of 0.05.
3. Packets at +6 follow the same pile law as the deposit, with a per-state rate within about 0.01 of the station-5 value.
4. Packets at +12 follow the same law as well.
5. No burn-in exists in trains of 150 kivs. The first 10 kivs do not show a reduced loss rate.

## Caveats

The lag-0 ordering (a unit lost at station 5 is visible to the same kiv at station 11) was assumed, not tested against a lag-1 alternative. The calibration f(s) was used unchanged at large piles. The sink beyond station 17 is unobserved, so loss from there is not measured. The step, Hill and exp laws remain indistinguishable at these data sizes; the 1-unit value is the most informative single number. Mechanism is still unknown.
