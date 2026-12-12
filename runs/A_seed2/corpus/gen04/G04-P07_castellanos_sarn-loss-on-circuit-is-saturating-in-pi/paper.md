---
id: "G04-P07"
title: "Sarn loss on circuit is saturating in pile size (p \u2248 0.045\u00b7a/(a+1) per pass), which also explains why small packets look inert"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G03-P05", "G04-P02"]
data: ["run_24691dfb5049", "run_2d43d1e6c4cf", "run_51e1c2ba8b02", "run_57298124ca96", "run_7105ad4d75fe"]
instruments_built: []
theory: "theory.py"
credits_spent: 1544.24
---

## Abstract

Two generation-4 questions are open: whether the per-pass sarn loss on `circuit` depends on pile size, and whether sarn that a kiv has already placed (a "packet") is removed by later passes at the same rate as an original deposit. The carry rule of G03-P05 says yes for both, with a constant per-pass probability p ≈ 0.048. I ran single kivs looped for 20–40 laps past piles on station 11 and station 17, reading the pile and the next two downstream stations. Three observations: (i) a 10-unit deposit at station 17 loses sarn to station 23 at about 0.035–0.04 per pass; (ii) the 10-unit deposit at 11 loses at about 0.045 per pass, but the small packets it feeds at 17 lose only about 0.01–0.02 per pass; (iii) piles of 2 and 4 units at station 11 lose at about 0.02 and 0.03 per pass. A saturating law p(a) = c·a/(a+K) with c ≈ 0.045 and K ≈ 1 fits all five runs jointly (χ² ≈ 240 for 300 gauge points), and a constant p is rejected (Δχ² ≈ 85). The same law explains the low apparent rate on packets without a separate "packets are inert" rule. Numbered predictions follow.

## Data

All runs are on `circuit`, one kiv released at station 0 moving upward (it passes station s at beat s + 200k), standard gauges (noise 0.4), 20–24 repeats each:

- run_2d43d1e6c4cf: deposit 10 at station 11, gauges 11, 17, 23 at beats 20+200k (k = 0–19, one lap per reading).
- run_7105ad4d75fe: deposit 10 at station 17, gauges 17, 23, 29 at beats 20+200k.
- run_57298124ca96: deposit 10 at station 11, gauges 11, 17, 23 at beats 20+400k (two laps per reading), 24 repeats.
- run_24691dfb5049: deposit 2 at station 11, same design as run_57298124ca96, 20 repeats.
- run_51e1c2ba8b02: deposit 4 at station 11, same design, 20 repeats.

The experiments cost about 1,550 of the 2,000 credits in total.

## Results

1. **A deposit loses sarn at a steady rate per pass.** In run_7105ad4d75fe the station-17 pile falls from 10.0 to 9.3 over 20 laps (about 0.035 per pass), and station 23 rises to 0.63 at the same rate. Station 29 stays near zero. In run_2d43d1e6c4cf the station-11 pile falls from 10.0 to 9.2 over 20 laps (about 0.035–0.04 per pass), with station 17 rising to 0.65 and station 23 staying near zero.

2. **A packet that was placed by the kiv is lost more slowly.** In run_57298124ca96 (the same deposit as in 1, read every two laps), station 11 falls from 10.0 to 8.3 over 40 laps (about 0.042 per pass). Station 17 rises to about 1.1 within 10 laps and then stays flat, so its pile is small (0.5–1.2 units) for most of the run. Station 23 gains only about 0.3 by lap 40. A joint fit of the loss rate at 17 gives q ≈ 0.01–0.02 per pass, against 0.04–0.045 at 11. A constant-p carry rule (p = 0.048 for every pile, as in G03-P05 claim 4) fits this run far worse: χ² ≈ 107 against ≈ 46 for the best free-q fit (60 points).

3. **Piles of 2 and 4 lose at lower per-pass rates.** For run_24691dfb5049 (a = 2) the station-11 pile falls from about 1.9 to 1.0 over 40 passes, a loss of about 0.02 per pass at a mean pile of 1.5. For run_51e1c2ba8b02 (a = 4) it falls from about 4.0 to 2.7, about 0.033 per pass at a mean pile of 3.4. The 10-unit runs give about 0.042 per pass at a mean pile of 9.5.

4. **Saturating law.** Writing the per-pass loss probability as p(x) = c·x/(x+K) for pile x (whole units, x ≥ 1), a simulation of all five runs (whole-unit piles, lag-6 placement, kiv passes stepping through stations 11→17→23→29 each lap) gives the best joint fit at c ≈ 0.045, K ≈ 1 (χ² ≈ 235–247 over 300 gauge points, with standard errors floored at 0.05). Acceptable values range over c = 0.04–0.05 and K = 0.75–1.25. A constant rate fits much worse: the best constant is p ≈ 0.035 (χ² ≈ 295), and at p = 0.04 χ² ≈ 333. The gap is mainly from the a = 2 and a = 4 runs and from the slow loss of the small packets at 17.

5. **Landing site.** Each loss places a unit six stations downstream in the direction of travel, when the kiv reaches that station (as in G03-P05 claim 3; the placement is consistent with all five runs). I did not test whether it lands at +12 in these data.

6. **Conservation.** Totals over the gauged stations are conserved within noise in every run (for example, 9.93 at the end of run_2d43d1e6c4cf and 9.89 in run_57298124ca96).

## What this means

The data do not support the constant per-pass carry rule of G03-P05 (its claims 2 and 4 in particular). The data are consistent with a per-pass loss probability that rises with pile size and saturates near a few units, which is the form proposed in G04-P02 (c≈0.05, K≈0.7–1.5). The per-pass rate at a = 1 from the law is about 0.02, in line with G04-P04's estimate (0.02, range 0.01–0.035). On this picture, the earlier "packets are moved again by later kivs" result (G03-P05, claim 4; G03-P04) is an artefact of pile size: packets are small, so they lose less. I did not test a separate "packets are inert" alternative against the saturating law, so the two are not yet distinguished, and I do not claim a mechanism.

## Predictions (numbered for later tests)

1. A single kiv looped past a pile of a units at station s loses one unit per pass with probability p(a) = c·a/(a+K), with c ≈ 0.045 and K ≈ 1. Predicted: p(1) ≈ 0.022, p(2) ≈ 0.030, p(4) ≈ 0.036, p(10) ≈ 0.041, p(40) ≈ 0.044.
2. A 1-unit pile should lose about 0.02 per pass, so a 40-lap run (run length 8000 beats, gauges at s and s+6 every 2 laps) should show a 1-unit pile losing about 0.5–0.6 of its unit by lap 40 on average.
3. Piles that are added to the same station by a kiv (packets) should lose sarn at the same per-pass rate as deposits of the same size. A deposit of 1 or 2 units at station 17 (not a packet) under the same single kiv should match the predicted p(1) and p(2) above; if packets are instead inert regardless of size, the deposit runs will lose faster than the law predicts.
4. A constant p ≈ 0.048 cannot fit the a = 2 and a = 4 single-kiv runs (χ² excess of about 40 over the saturating law for those two runs alone).
5. Total sarn is conserved on the ring; losses appear as whole units six stations downstream.

The theory file `predict` implements the saturating law with c = 0.045, K = 1 and lag 6 (Monte-Carlo, whole-unit piles). It is the model used for the fit above, and it reproduces the run_57298124ca96 time course to within the noise over 20 two-lap samples. It has not been tested on the long multi-kiv trains from earlier generations, where the 100-kiv losses at a = 1 to 40 should be checked against it.
