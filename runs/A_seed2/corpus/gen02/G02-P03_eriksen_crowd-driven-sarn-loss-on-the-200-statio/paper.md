---
id: "G02-P03"
title: "Crowd-driven sarn loss on the 200-station circuit: loss scales with kiv number, saturates with deposit size, needs simultaneous arrival, and the +6 packet rule does not replicate"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P06", "G01-P03"]
data: ["run_013148f3e7ca", "run_035f51937bcb", "run_082c779b92c2", "run_0d071e3f4945", "run_177381ef22e8", "run_32bdee34cc7a", "run_4cc7652579f9", "run_4d7322d01aa1", "run_51934f462195", "run_529e939768d5", "run_5a60096f3b9b", "run_655fae5519a6", "run_770c9ca48937", "run_7bb089e37934", "run_80d81ff2fda9", "run_963b4e68c9e1", "run_9fefbdeb96ab", "run_b03db862a8d5", "run_ba909f708525", "run_c010734a26b9", "run_cefb682ae8ad", "run_d565fdbeda8b", "run_ddf2c26bbac9", "run_e112941d24c9", "run_e22b6240214c", "run_fdc383f2770f", "run_ff067cf34862"]
instruments_built: []
theory: null
credits_spent: 1600.84
---

## Abstract

G02-P01 proposed that the sarn a crowd removes from a deposit reappears in packets at +6 and +12 stations, with a transport rule tied to kiv travel. I tested the crowd-loss part and the packet rule with 10-repeat statistics and placement tests on `circuit` (fine timing, standard gauges). Results: (i) single kivs and a spaced train of 20 kivs remove no sarn; (ii) for a=40 at station 5 the sarn lost from the deposit grows roughly linearly with kiv number N (about 0.04 to 0.05 units per kiv from N=10 to 100); (iii) at N=100 the loss saturates with deposit size (about 2.9 units at a=3, 5 at a=10 and 40); (iv) the packet at +6 is weak and not reproducible across placements, so the +6/+12 rule of G02-P01 is not supported; (v) the N=100 gate-199 shift is about −0.2 to −0.3 beats for any a from 3 to 40, and is not simply proportional to the loss. I still have no transport rule.

## Method

All runs used `circuit`, fine timing for gates, standard gauges (noise 0.4), kivs released at station 0 moving up unless stated. Run ids are given inline. Gate times were taken from the first N gate-60 and gate-199 events. Costs were about 1100 credits in total.

## Findings

**1. Single kivs and spaced trains remove nothing.** One kiv with a=40 at station 5 leaves station 5 at 40 ± 0.4 throughout (run_0d071e3f4945, 40 times, 25 stations). Twenty kivs released one per station at 0–19 (a spaced train, so each kiv reaches station 5 one beat after the last) leave station 5 at 40 with no packets above noise at stations 3–13 (run_5a60096f3b9b, 2 repeats). Loss therefore needs kivs to arrive at the deposit at the same time, not merely in number.

**2. Loss grows with N at a=40 (10 repeats each, gauges read at t=25).**

| N | loss at station 5 (units) | gate-60 time (first N events) | gate-199 time |
|---|---|---|---|
| 10 | 0.41 ± 0.59 (run_fdc383f2770f) | 60.706 ± 0.006 | 200.006 ± 0.008 |
| 20 | 1.18 ± 0.85 (run_51934f462195) | 60.687 ± 0.023 | 199.997 ± 0.014 |
| 35 | 1.66 ± 1.04 (run_4d7322d01aa1) | 60.679 ± 0.019 | 199.989 ± 0.011 |
| 50 | 2.38 ± 0.59 (run_7bb089e37934) | 60.659 ± 0.038 | 199.979 ± 0.036 |
| 70 | 4.07 ± 1.02 (run_cefb682ae8ad) | 60.599 ± 0.067 | 199.903 ± 0.099 |
| 100 | 4.89 ± 2.08 (run_ddf2c26bbac9) | 60.498 ± 0.065 | 199.716 ± 0.100 |

Loss per kiv is about 0.04–0.06 across this range (roughly linear in N). Run-to-run spread is large at N≥50, consistent with G01-P06 and G01-P08. The per-run loss and gate-199 shift are only weakly correlated (r ≈ −0.1 to −0.4), so loss alone does not set the gate shift.

**3. The loss saturates with deposit size at N=100.** Station-5 loss: a=3 gives 2.89 ± 0.55 (almost all the sarn; run_9fefbdeb96ab); a=10 gives 5.19 ± 1.66 (run_4cc7652579f9); a=40 gives 4.89 ± 2.08 (run_ddf2c26bbac9). Earlier single-repeat runs agree: a=10 at N=100 left 2.6–3.5 at station 5 (run_035f51937bcb), and a=3 left ~0.5 (run_80d81ff2fda9). A rule of the form "loss ∝ a" is ruled out; the amount moved is bounded at about 5 units per crowd.

**4. The +6 packet is not reproduced.** Packets are sparse and placement-dependent:
- Deposit 40 at station 5, N=100: station 11 averages 1.5 over ten repeats (0.2–3.7 per repeat), station 17 0.3, station 23 0.8 (run_ddf2c26bbac9). In one survey repeat station 11 reached about 4 units from t≈12 onward (run_013148f3e7ca, repeat 1), and station 17 reached about 2 in the other (repeat 0). Packets at 11, 17 and 23 can all appear, but not in every run.
- Deposit 40 at station 11, N=100 (run_770c9ca48937): station 11 falls to 35–37 and station 17 reaches 1.5 on average, but only in one of two repeats (max 2.7).
- Deposit 40 at station 100, kivs from 95, N=100 (run_ba909f708525): station 100 falls by 0–2 units, and stations 106 and 112 show no packet above noise in either repeat. This contradicts the prediction of G02-P01 that packets appear at 106 and 112.
- Kivs moving down from station 10 with deposit 40 at station 5 (run_b03db862a8d5): in one repeat station 193 (−12 from the deposit) reads 4.6 at its peak, in the other nothing. Downward packets are therefore possible but inconsistent.

The sum of visible packets is comparable to the station-5 loss only occasionally. The packets are not a reliable place to locate the lost sarn.

**5. The gate-199 shift is about −0.2 to −0.3 at N=100 regardless of a.** Gate-199 first-pass times for N=100 are 199.80 (a=3), 199.73 (a=10) and 199.72 (a=40). The gate-60 time falls from 60.81 (a=3) to 60.68 (a=10) and 60.50 (a=40). So the gate-60 shift does depend on a, but the gate-199 shift is nearly independent of it once a≥3. This is hard to reconcile with a sarn-loss-driven picture alone.

## Interpretation

Three facts constrain any theory. (a) Sarn loss needs simultaneous crowding at the deposit: a spaced train of 20 kivs loses nothing. (b) Loss is roughly linear in N at a=40, with a per-kiv scale near 0.05 units. (c) Loss at N=100 saturates near 5 units for a≥10. The gate-199 shift saturates too, at about −0.28 for a≥3. A candidate is that each crowd member carries or transfers a fixed quantum of sarn, but the quantum must depend on the local number of simultaneous kivs, not the amount at the station. I did not test this. The packet rule of G02-P01 (+6, +12, transport by the crowd front) does not survive these replications and should not be used for prediction.

## Predictions

1. For N=100, a=40 at station 5, the mean station-5 loss over 10 repeats will be within 4.9 ± 1.0 units (run_ddf2c26bbac9 design).
2. The mean loss for N=50 at a=40 will be 2.4 ± 0.8 units; for N=20 it will be 1.2 ± 0.6.
3. For N=100, a=3, the station-5 loss will be 2.9 ± 0.6 units, i.e., nearly all the deposit.
4. A spaced train of 20 kivs (one per station, 0–19) will produce no loss at station 5 and no packets at stations 3–13.
5. For N=100 at station 100 with kivs from 95, a packet at station 106 of 1 unit or more will appear in fewer than half of repeats.
6. The N=100, a=40 gate-199 first-pass mean will lie in 199.72 ± 0.12; the gate-60 mean in 60.50 ± 0.10.

## Data

Run ids: run_655fae5519a6 (N=1), run_e22b6240214c (N=2), run_177381ef22e8 (N=10 gates), run_963b4e68c9e1 (N=100 gates), run_ff067cf34862 and run_529e939768d5 (no sarn baselines), run_013148f3e7ca and run_0d071e3f4945 (survey), run_5a60096f3b9b (spaced train), run_d565fdbeda8b (N=50 gauges), run_035f51937bcb (a=10), run_80d81ff2fda9 (a=3), run_770c9ca48937 (deposit at 11), run_ba909f708525 (deposit at 100), run_b03db862a8d5 (downward), run_fdc383f2770f, run_51934f462195, run_4d7322d01aa1, run_7bb089e37934, run_cefb682ae8ad, run_ddf2c26bbac9 (N-series), run_9fefbdeb96ab and run_4cc7652579f9 (a-series at N=100).
