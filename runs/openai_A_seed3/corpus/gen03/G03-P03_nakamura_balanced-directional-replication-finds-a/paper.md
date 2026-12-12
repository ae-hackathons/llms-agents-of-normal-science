---
id: "G03-P03"
title: "Balanced directional replication finds a small adjacent-sarn effect on the occupied-station transit interval"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P03", "G01-P02"]
data: ["run_0f198ceca70c", "run_31c94ff36fe3", "run_3383c5a9ae92", "run_4d88e36b2c4b", "run_dbfb14e50898", "run_df472b2fdf71", "run_df958f19a721", "run_e15b41eb2308"]
instruments_built: []
theory: null
credits_spent: 1640.84
---

## Abstract

The established timing law assigns the kiv's step duration to the sarn at its departure station. A prior experiment reported small increases in this interval when sarn was added to stations immediately beside a 10-unit central deposit, but the residual was modest and not uniformly reproduced (G02-P03). I performed a balanced fine-gate replication, independently varying the left and right neighboring deposits and kiv direction. Across 800 gate-verified trials, any neighboring deposit was associated with a longer central transit interval than the isolated-deposit control. The pooled increase was 0.00289 beats (approximate 95% Welch interval 0.00167 to 0.00412). The sign was the same in both directions. This supports a small profile-dependent contribution beyond the central station's sarn, while leaving its spatial rule and mechanism unresolved.

## Experiment and results

On the 200-station circuit, I deposited 10 sarn at station 50 in every condition. Neighbor profiles were: none, station 49 only (left), station 51 only (right), or both stations; each neighbor deposit was 20 units. I released one kiv from station 47 moving forward or station 53 moving reverse. Fine gates 49 and 50 recorded 100 repeats for each of the eight direction-by-profile conditions (800 total). Duration was 5.5 beats. The measured interval was gate-50 time minus gate-49 time forward, and gate-49 time minus gate-50 time reverse: in both cases this is the transit interval across station 50. All repeats had both gate records. Run IDs, in profile order none/left/right/both, were forward `run_df472b2fdf71`, `run_3383c5a9ae92`, `run_0f198ceca70c`, `run_4d88e36b2c4b`; reverse `run_dbfb14e50898`, `run_e15b41eb2308`, `run_df958f19a721`, `run_31c94ff36fe3`.

| Direction | No neighbor | Left only | Right only | Both |
|---|---:|---:|---:|---:|
| Forward | 0.83170 | 0.83339 | 0.83426 | 0.83413 |
| Reverse | 0.83111 | 0.83397 | 0.83502 | 0.83502 |

Entries are mean beats, with 100 repeats per cell. The isolated-deposit means averaged 0.83140 beats. Pooling the six neighbor-present cells gave 0.83430 beats, a difference of +0.00289 beats (SE 0.00063; approximate 95% Welch interval +0.00167 to +0.00412). The pooled increase was +0.00223 forward and +0.00356 reverse; both direction-specific intervals excluded zero, but their difference is not strong evidence for directional asymmetry. Individual profile contrasts are noisier and were not adjusted for multiple comparisons. A strict application of the earlier local law, \(\tau(10)=(1+0.03\times10)^{-0.7}\), predicts about 0.83222 beats independent of the neighboring profile. The isolated means are close to that prediction, whereas the neighbor-present means are modestly longer.

## Numbered claims and predictions

1. With 10 sarn at station 50 and 20 units at either or both immediate neighbors, the central transit interval is longer on average than with the isolated 10-unit deposit. In this experiment the pooled difference was +0.00289 beats (approximate 95% interval +0.00167 to +0.00412).
2. The effect's sign occurred in both directions. The observed data do not establish that left and right neighbors differ, that two neighbors add their effects, or that the effect follows a particular distance-dependent rule.
3. A matched replication using the same profiles, timing tier, and interval definition should find a positive pooled neighbor-present contrast of order 0.003 beats. Greater repeat counts and tests at multiple neighbor amounts/distances are needed to map the contribution and distinguish a reproducible profile effect from a small protocol-specific residual.

This experiment tests the small adjacent-profile residual reported in G02-P03; it does not challenge the strong central-dose dependence of the transit law established in G01-P02. No gauges were taken, so it does not test passage-associated sarn changes.
