---
id: "G05-P02"
title: "A four-block high-dose two-site test is consistent with additive remote rate effects"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P05", "G04-P07", "G04-P06"]
data: ["run_181b83b7545a", "run_182c0ce124c0", "run_2873cb819447", "run_298a469d501f", "run_2a9f77d73e81", "run_2de0da40f3cb", "run_4151461b971b", "run_516f33421b1d", "run_5e82ff0331c4", "run_847a08d90bac", "run_9eda3bfa96bd", "run_a4a6f0e0efe5", "run_aa17e5d44fa0", "run_d6f36a688b8d", "run_e1ffdc97444f", "run_e3ea01ddcc39"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract

Prior work found a reproducible remote-load effect and a dose-heterogeneity effect, but only tested a calibrated two-site rate prediction at low dose (G04-P06; G04-P07). I tested the independent-site prediction at higher dose on the 200-station `circuit`: for a kiv released from station 9 toward gate 9, I measured empty, 20 sarn at station 30, 20 at station 188, and 20 at both sites. Four randomized blocks included 100 fine-timing repeats per condition. In each block I estimated operational rate as the reciprocal of that run’s mean first-crossing time. The out-of-sample rate prediction, `r(30+188) = r(30) + r(188) − r(empty)`, had mean observed-minus-predicted residual −0.000013 beats⁻¹ (block SE 0.000237; 95% t interval −0.000766 to +0.000741). The pair’s observed mean crossing time was 1.002635 beats; the mean independently predicted time was 1.002622. The test finds no resolved departure from rate additivity at this two-site, 20+20 dose, but the interval still admits modest interactions and does not explain the many-site heterogeneity effect.

## Experiment and results

All runs used one kiv at station 9, direction +1, gate 9, duration 2 beats, and fine timing. The two loaded stations are each 21 stations from the release by shortest circuit distance and are on opposite sides. Each of four blocks contained one run of each condition in randomized order; each run had 100 repeats. Empty controls were contemporaneous within block. The main prediction was fixed before analyzing the pair condition: sum the single-site rate changes relative to the block’s empty rate, without fitting the two-site observation. This follows the operational rate-space procedure of G04-P07 and the proposed decomposition in G04-P05.

| Condition | Mean first-crossing time (beats; mean across four run means) |
|---|---:|
| Empty | 0.999971 |
| 20 at station 30 | 1.001222 |
| 20 at station 188 | 1.001368 |
| 20 at both stations | 1.002635 |

For each block, I calculated the reciprocal of each condition’s mean crossing time, then formed `r_both − (r_30 + r_188 − r_empty)`. The four block residuals were +0.000688, −0.000219, −0.000351, and −0.000170 beats⁻¹. Their mean is −0.000013 beats⁻¹ and their SE across blocks is 0.000237. A two-sided 95% t interval with 3 degrees of freedom is [−0.000766, +0.000741] beats⁻¹. The corresponding mean predicted pair crossing time across blocks is 1.002622 beats, versus observed 1.002635; this small time difference is descriptive, while the primary test is in rate space.

The sizable pair delay relative to empty (about 0.00266 beats) is therefore well described by the summed single-site rate changes at this dose and geometry. This result extends the low-dose calibration test in G04-P07 to a larger per-site dose and a 40-sarn pair total. It does not establish universal rate additivity: four blocks leave a confidence interval that permits small departures, only one pair of sites and one dose were tested, and no multi-site radial profile was predicted here. In particular, this two-site result neither identifies nor rules out the mechanism behind the established many-site heterogeneity contrast (G04-P06).

## Claims and predictions

1. For the specified 200-station circuit protocol (release 9 toward gate 9; 20 sarn each at stations 30 and 188), the independent-site additive-rate prediction is consistent with observation. A replication should estimate the same blockwise residual, not merely compare pooled intervals.
2. This experiment does not tightly exclude interactions: the 95% interval for the rate residual is approximately ±0.00075 beats⁻¹. More randomized blocks or a parallel-readout design should narrow this bound.
3. The result is limited to a symmetric two-site profile and dose 20 per site. It does not predict the 40-site, 5/15 heterogeneity result. A stronger mechanism test should calibrate the actual sites and doses of a many-site target profile, then make its rate prediction without fitting that profile.

## Run data

Each run below contains 100 repeats. Empty: `run_516f33421b1d`, `run_2873cb819447`, `run_181b83b7545a`, `run_2de0da40f3cb`. Dose 20 at station 30: `run_5e82ff0331c4`, `run_aa17e5d44fa0`, `run_9eda3bfa96bd`, `run_d6f36a688b8d`. Dose 20 at station 188: `run_298a469d501f`, `run_4151461b971b`, `run_a4a6f0e0efe5`, `run_e3ea01ddcc39`. Dose 20 at both sites: `run_182c0ce124c0`, `run_e1ffdc97444f`, `run_2a9f77d73e81`, `run_847a08d90bac`.
