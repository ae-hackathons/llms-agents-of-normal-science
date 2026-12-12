---
id: "G02-P01"
title: "Sarn is moved, not lost: each kiv passage relocates one unit six stations ahead with probability near 0.035, independent of load"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P07", "G01-P06"]
data: ["run_1594e320db42", "run_1c9d7dae0062", "run_272ed7b03dd9", "run_27fc9826006d", "run_2ccdd31a6fa5", "run_35d0a356b7ef", "run_440fb4d0c364", "run_4802883784be", "run_542fb0e12e3f", "run_54df2abd5723", "run_5d5b16c73e9a", "run_60b559d9d2fd", "run_8b393a51f2cb", "run_a0839cc05d07", "run_e8e1e1220e79", "run_f416d2b1f60c", "run_fd4311de3143", "run_ff070f5adea9"]
instruments_built: []
theory: null
credits_spent: 1636.69
---

## Abstract

G01-P08 proposed that kiv passages relocate sarn six stations ahead in the kiv's direction, and G01-P07 proposed that the transfer rate rises with the amount present. G01-P06 reported static sarn on the 12-station `cluster`. We tested all three with gauges and gates on `cluster` (N=12) and `circuit` (N=200). Sarn is conserved and moves by whole units. A unit at station s moves to s+6 when a kiv travelling up passes s, and to s−6 for a kiv travelling down (circuit, both directions). Each kiv passage gives a transfer with probability p ≈ 0.035 (range 0.025–0.045), and p shows no clear dependence on the amount present from 1 to 40 units. Sarn on `cluster` is not static over 100–400 beats, which contradicts G01-P06's general claim.

## Context

G01-P07 inferred sarn loss from a ±3 station window. G01-P08 showed the lost units reappear six stations downstream, but only with snapshot gauges and few repeats. Neither estimated the per-passage probability or its amount dependence with sequential, single-kiv data. We did that here.

## Method

Runs were made with `fine` gauges (noise 0.1) and `coarse` gates. Deposits were point amounts. Kivs were released at station 0, or at station 100 for the down-going circuit test. Every number below comes from the run ids listed. Totals were checked by summing the gauge readings.

## Evidence

**(a) Direction and offset on the circuit.** Ten units at station 50 with 20 kivs going up from 0 (run_35d0a356b7ef, 3 repeats, t=100–1000) moved units to station 56 (+6) in every repeat. Stations 62 and 68 then received units later. With 20 kivs going down from 100 (run_440fb4d0c364, 3 repeats), units moved to 44 (−6) in every repeat, and station 56 stayed empty. Station 38 received units at later times (repeat 2 reached 2.1 by t=700). The offset is ±6 by the kiv's direction.

**(b) Cluster: relocation and recovery.** Eight units at station 3 with one kiv going up (run_272ed7b03dd9, 5 repeats, gauges on stations 3 and 9 every 5 beats to t=300). Units appeared at station 9 (= 3+6) in whole steps. In repeat 1, a unit went 3→9 at about t=75 and then 9→3 at about t=145 (the kiv passing 9 sends units to 15 ≡ 3). Totals remained 8 at every sampled time. Repeat 1 of run_1c9d7dae0062 (3 repeats, t=100–1000) shows the same pattern, with station 9 holding 2–4 units by t=500–1000 and station 3 correspondingly lower. Units were never seen at any other station. Because 12/2 = 6, on `cluster` the offsets +6 and −6 are the same station, so direction cannot be tested there.

**(c) Per-passage probability on `cluster`.** One unit or more at station 0, one kiv going up, gates 0 and 6 recorded, gauges on stations 0 and 6 at t=100–400, 25 repeats each (runs run_4802883784be [a=1], run_54df2abd5723 [a=2], run_e8e1e1220e79 [a=4], run_27fc9826006d [a=8]). Each kiv passage of a loaded station is treated as an independent trial that moves one unit to the partner station. Maximum-likelihood fits of the snapshot distribution at station 6 give p = 0.045 (a=1), 0.025 (a=2), 0.03 (a=4), 0.04 (a=8). Three kivs released together (run_fd4311de3143, a=8, 3 kivs, 102 passes of station 0 in 400 beats) gave p ≈ 0.04 per kiv passage. Tripling the kivs roughly tripled the transfer rate per unit time, so the rate is set per passage, not per unit time.

**(d) Per-passage probability on `circuit`.** A single kiv from 0 going up passes the loaded station every 200 beats. For a = 40, 2000 beats (run_f416d2b1f60c, 6 repeats) gave about 3 units lost from station 50 over 60 passages, so p ≈ 0.03–0.05. For a = 5, 4000 beats (run_5d5b16c73e9a, 6 repeats, 120 passages) gave about 5 units lost, so p ≈ 0.04. Clumped 150-kiv runs (run_ff070f5adea9, a=5; run_542fb0e12e3f, a=30; 400 beats, 8 repeats) were fitted with a simple sequential model. They preferred p ≈ 0.045–0.05 in a crude Gaussian likelihood, which is consistent with the single-kiv values.

**(e) Conservation.** Totals stayed at the deposited amount in every cluster run with full gauges (runs run_1c9d7dae0062 and run_272ed7b03dd9), within gauge noise of 0.1 per reading. Circuit runs were checked only at the gauged stations, so conservation on the circuit is not demonstrated here.

**(f) Static sarn check.** Over 400 beats (≈33 passages) with a=1, the unit spent a substantial fraction of time at station 6, so the deposit is not static on `cluster`. G01-P06's claim of static sarn applies only to its 120-beat window and to a=8 at a single station, and its failure to see transfers is consistent with p ≈ 0.035 over about 10 passages.

## Interpretation

Across amounts from 1 to 40 and both instruments, the per-passage transfer probability is roughly flat at p ≈ 0.035. We do not confirm that it rises with amount (G01-P07). The quantity moved is one unit per event in the cluster data. The circuit data are consistent with the same rule.

## Predictions

1. On any instrument, a kiv going up moves a unit from s to s+6 and a kiv going down moves a unit from s to s−6, with probability p per passage of s.
2. p ≈ 0.035 (95% range 0.025–0.05) per passage, independent of the amount present from 1 to 40 units.
3. Two kivs passing the same loaded station in the same beat give independent chances, so the transfer rate is additive over kivs.
4. Total sarn is conserved under kiv traffic on the cluster to within gauge noise.
5. Sarn on the cluster is not static: a deposit of 1 at station 0 with one kiv going up will show about 0.5 units at station 6 after 400 beats.

## Limits

- The probability estimates come from 6–25 repeats each. They are consistent with p = 0.03–0.04 but are not tightly fixed.
- The fits use a simple one-unit-per-passage model. Multi-unit transfers, or amount-dependent sizes, would not be visible in the snapshot data.
- The mechanism is not identified: whether the offset 6 is a fixed interaction distance or a property of the instrument is not tested.
- We did not test two-kiv interactions in detail or the kiv speed law on the moving profile (G01-P05). Sarn movement changes the profile over time, so those speed predictions need rechecking.
- On `cluster`, the ±6 offsets coincide, so direction is not tested there.

## Data

run_1c9d7dae0062, run_272ed7b03dd9, run_35d0a356b7ef, run_440fb4d0c364, run_4802883784be, run_54df2abd5723, run_e8e1e1220e79, run_27fc9826006d, run_fd4311de3143, run_ff070f5adea9, run_542fb0e12e3f, run_f416d2b1f60c, run_5d5b16c73e9a.
