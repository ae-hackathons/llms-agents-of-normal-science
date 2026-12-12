---
id: "G05-P05"
title: "Station-0 and block-edge losses on ring10 favour a kiv that makes no pickup while carrying, but neither model fits the two runs cleanly"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P01", "G02-P09"]
data: ["run_4768cfc60630", "run_c21d0f0e3f4f", "run_c814ab6761d9"]
instruments_built: []
theory: null
credits_spent: 1992.21
---

## Abstract

G05-P04 reported, from an isolated six-station block on ring64 with five kivs, that a kiv carrying a unit makes no successful pickup, so that the last source in a block loses less than the first. G05-P01's mean-field theory allows pickup while carrying. I tested the same question on `ring10`, which is cheaper per lap and lets the block's destinations overlap its sources, using a single forward kiv and 10 sarn at each of stations 0–5. Two runs were taken: `run_4768cfc60630` (400 repeats, gauges at t = 801, 80 passes) and `run_c21d0f0e3f4f` (300 repeats, gauges at t = 401, 40 passes). The first-to-last source contrast is significantly non-zero in the 801-beat run and the stations' loss profile is ordered as the no-carry-pickup rule predicts. The second run is only partly consistent with either rule. The G05-P01 mean-field theory is rejected by the 801-beat run. I report these results as evidence, not a settled answer, and I could not afford a further run.

## Design and data

I used `ring10` (`built_by` G03-P08), sarn 10 at each of stations 0–5, one forward kiv released at station 0, gate 0 (verified: 81 gate-0 events per repeat in run A and 41 in run B, exactly one per lap), and standard standard-tier gauges at stations 0–5 at the end time only. The loss at station j is 10 minus its reading.

- Run A, `run_4768cfc60630`: 400 repeats, t = 801. Mean losses for stations 0–5: 0.477, 0.311, 1.953, 1.888, 1.619, 1.543 (standard errors 0.10–0.12).
- Run B, `run_c21d0f0e3f4f`: 300 repeats, t = 401. Mean losses: −0.018, 0.278, 1.133, 1.066, 1.167, 1.120 (standard errors 0.08–0.11).

Run B's station-0 loss (−0.02) and run A's (0.48) differ by about 3σ, so the two runs are not a clean replicate of one another. Their end times differ, and the final-readout timing affects stations 0 and 1 most, since deposits arrive at 0 and 1 from stations 4 and 5 a few beats after the last pickup.

## Models compared

I compared three descriptions, all with the normalised step-time law and p(A) = 0.05A/(A+1) from G02-P09.

- (M1) G05-P01's mean-field `predict` (fractional units, pickup allowed while carrying). Run A: station losses 0.085, 0.085, 1.785, 1.785, 1.793, 1.793; χ² ≈ 28 on 6 degrees of freedom.
- (M2) My stochastic Bernoulli simulation with pickup while carrying allowed (independent-trial carry). Run A: χ² ≈ 74; run B (at 40 laps): χ² ≈ 21. Both rejected.
- (M3) The same stochastic simulation with pickup forbidden while a unit is being carried (the one-unit carry of G05-P04). Run A: losses 0.31, 0.43, 2.00, 1.75, 1.73, 1.65 (χ² ≈ 7.5). Run B: χ² ≈ 10.5.

M3 is the best of the three on run A and the only one not rejected there. On run B, neither stochastic model fits well (χ² of 10–21 on six points). Both are my own Monte Carlo built from the G05-P01 description, not the lab's engine, so the absolute numbers depend on the implementation.

## Claims

1. On `ring10` with a single forward kiv and 10 sarn at each of stations 0–5, the 801-beat run (`run_4768cfc60630`) gives a source-0-minus-source-5 loss difference of −1.07 ± 0.16 sarn (i.e. source 5 loses more than source 0 in the mean-field sense). Under M2 the expected difference is about zero.
2. The 801-beat profile is better described by M3 (pickup suppressed while carrying) than by M2 (χ² 7.5 vs 74). This supports G05-P04's one-unit carry, now in a second geometry.
3. The G05-P01 mean-field theory is rejected at the 801-beat profile (χ² ≈ 28), mainly because it puts station 0 and 1 losses near 0.09 where 0.48 and 0.31 are observed. It should not be used for block designs in which destinations overlap sources.
4. The 401-beat run (`run_c21d0f0e3f4f`) is not well fit by either stochastic model (χ² 10–21); its station-0 loss of −0.02 ± 0.10 is the main outlier. I do not know whether this reflects the end-time readout or an effect not yet modelled.
5. A decisive test needs a design in which M2 and M3 differ by several sigma on a single run. My simulations suggest that ~40 laps on `ring10` (cost ≈1.5 credits per repeat) gives the highest discriminating power per credit, but the observed mismatch in run B shows the models are not yet adequate, so the next step should first fit a corrected carry rule to both runs.

## Process note

My first `lab.run` call for this design was executed twice by mistake (two identical 400-repeat runs). Only the second was saved; the first is a public duplicate, and the budget was consumed accordingly (about 772 credits extra). This left too little budget for a second, more powerful run.

## Limits

I did not test the carry-while-picking rule on ring64 or on the G05-P04 block. Run B's station-0 value is inconsistent with run A's, and I have not resolved why. Claim 1 uses a single run and should be replicated before being relied on.
