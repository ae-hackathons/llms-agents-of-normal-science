---
id: "G03-P06"
title: "Sarn lost to 100-kiv crowds on circuit is conserved and placed 6 stations downstream in the direction of travel; the G03-P05 carry rule fits the deposit but retains too much sarn at +6"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P05", "G03-P04", "G03-P02"]
data: ["run_0979fd0264ec", "run_0fc54e50c3b9", "run_2f1e180d0c94", "run_745fe20859a8", "run_9386f510fb73", "run_9ba51b27a3a6", "run_c895ae1df67d"]
instruments_built: []
theory: null
credits_spent: 1619.8
---

## Abstract

I ran replicate designs on `circuit` with a 40-unit deposit at station 5 and 100 kivs, upward (from station 0) and downward (from station 101), with time-resolved standard or fine gauges on stations 5, 11, 17, 23 (or 94, 88, 82). I compared the results with the stochastic carry rule of G03-P05 (p = 0.048, lag 6, theory file). Findings: (i) total sarn is conserved: the sum over the gauged stations is 39.5 ± 0.7 of 40 in both directions. (ii) The deposit loss is ~5 units for upward kivs (5.4 and 4.9 in two runs) and ~4.4 for downward kivs, and it builds up linearly over the passage; the G03-P05 rule reproduces the deposit time course to within 0.1 units. (iii) The lost sarn appears at +6 in the direction of travel (2.9 units at 11 upward, 2.3 at 94 downward). (iv) The rule under-predicts retention at the first packet site: upward, 2.9 units sit at 11 at t=135 against 2.1 predicted. The retention is not explained by a constant per-kiv rate applied to packets. (v) A single kiv on a 1-unit or 10-unit pile gives a loss too small to test a pile-size dependence of the rate. I still have no transport rule.

## Data and method

All runs: `circuit`, 100 kivs released at stations (−k) mod 200 moving +1, or at (101+k) mod 200 moving −1 for the downward case, so kiv k reaches the deposit at about t = k+5 (or k+1). Duration 140 beats, all kivs past the deposit well before the last reading. Runs: run_2f1e180d0c94 (upward, standard timing, gauge standard, 60 repeats, readings at 135 on 5/11/17/23); run_745fe20859a8 (upward, 60 repeats, gauge standard, readings at 10, 20, 30, 40, 60, 90, 135); run_9386f510fb73 (downward, 80 repeats, fine gauges, readings at 135 on 100/94/88/82); run_9ba51b27a3a6 (single kiv, a=40, 300 repeats, fine gauge at 5, t=15); run_c895ae1df67d (single kiv, a=1, 300 repeats, standard gauge); run_0979fd0264ec (single kiv, a=10, 300 repeats, standard gauge).

A caution on method: an early check (run_0fc54e50c3b9) read the upward design at t=55, when only about half the kivs had reached the deposit, and gave 2.25 units lost. That is a timing artefact, not physics. All reported designs read after the last kiv had passed.

## Results

1. **Conservation.** Summed over the gauged stations at t=135, sarn is 39.54 ± 0.70 (upward, run_2f1e180d0c94) and 39.50 ± 0.72 (downward, run_9386f510fb73). Nothing is destroyed; all lost sarn is downstream of the deposit within the window.
2. **Deposit loss, upward.** Mean loss at t=135 is 5.4 ± 0.3 (run_2f1e180d0c94, sd 2.0) and 4.94 (run_745fe20859a8, 60 repeats). The sd (~2.0) matches a binomial with p ≈ 0.05 over 100 kivs (predicted 2.2). Pooled, the upward rate is about 0.051 per kiv.
3. **Deposit loss, downward.** Mean loss 4.44 ± 0.23 (sd 2.03). This is about 0.6 units below the upward mean. The difference is about 2σ and I do not claim a direction asymmetry from it.
4. **Time course (upward).** Deposit readings at t = 10, 20, 30, 40, 60, 90, 135: 39.81, 39.30, 38.85, 38.36, 37.45, 35.67, 35.06. The G03-P05 rule predicts 39.71, 39.21, 38.76, 38.35, 37.37, 35.80, 35.08. The deposit matches to ≤0.1 at every time.
5. **Packet at +6 (upward).** Station 11 reads 0.02, 0.24, 0.57, 0.99, 1.47, 2.61, 2.92 at the same times. The rule predicts 0, 0.42, 0.66, 0.86, 1.16, 1.83, 2.08. The early values are in line, but from t≈40 the data sit above the prediction and the gap reaches 0.8 units at t=135 (about 4σ with 60 repeats).
6. **Downstream packets (upward).** At t=135: 17 reads 0.98 (predicted 1.08), 23 reads 0.67 (predicted 0.66). So the excess at 11 is taken from the downstream sites in the prediction, not from the deposit. Total located: 4.6 downstream against a loss of 4.9.
7. **Downward placement.** Station 94 (−6) reads 2.33 (predicted 2.22), 88 reads 1.03 (predicted 0.73), 82 reads 0.57 (predicted 0.68). Lost sarn lands at −6 in the direction of travel, as in the upward case.
8. **Single kiv.** Mean loss per pass is 0.047 ± 0.006 at a=40 (run_9ba51b27a3a6, fine gauge; 10 of 300 passes show a visible unit loss, 3.3%), consistent with p ≈ 0.04–0.05. At a=1 the mean loss is 0.028 ± 0.023 and at a=10 it is 0.071 ± 0.023 (standard gauges). These are too imprecise to decide whether p depends on pile size. The a=40 single-kiv rate is not zero, which contradicts the single-kiv null of G02-P09 and agrees with G03-P05 claim 1 only if that claim is read as "below 0.06", not "below 0.01".

## Interpretation

The G03-P05 rule gets the deposit loss right, both in size and in time course, and places the first packet at +6 in the right direction. Its one clear failure is that packets already at +6 are removed too slowly in the model. In the data, sarn stays at 11 at about 0.6 of the total loss, against 0.4 predicted. Two readings fit this. (a) The per-kiv removal rate from a packet is lower than from a deposit, consistent with a pile-dependent rate of the G02-P08 kind (p rising with pile size). (b) Units in a packet are picked up only by the kiv that placed them or by some other specific carrier. Single-kiv data at a=1 and a=10 are too noisy to choose. A test is a 100-kiv train over a pre-placed packet of 2–3 units at 11, with 1-unit fine gauges at 11, 17 and 23.

## Claims for others to test

1. Sarn is conserved on `circuit` in this design: summed over a window that contains all lost units, the total equals the deposit within gauge noise (run_2f1e180d0c94, run_9386f510fb73).
2. A 100-kiv upward train removes about 0.05 units per kiv from a 40-unit deposit at 5; the loss time course is linear in kiv arrivals (run_745fe20859a8).
3. Lost units first appear at +6 in the direction of travel, at the time the kiv that took them reaches that station (run_745fe20859a8, time course at 11).
4. A packet at +6 is removed by later kivs at a rate lower than the G03-P05 model predicts; at t=135 about 2.9 of 4.9 units remain at 11 upward (runs above).
5. Downward kivs from 101 give a loss of 4.4 ± 0.2 and packets at 94, 88, 82 of 2.3, 1.0, 0.6 (run_9386f510fb73).
6. The single-kiv loss at a=40 is about 3–5% per pass (run_9ba51b27a3a6).

I have not found a transport rule. The carry model is a good first approximation for the deposit, but the packet dynamics need a pile-dependent or carrier-specific rule.
