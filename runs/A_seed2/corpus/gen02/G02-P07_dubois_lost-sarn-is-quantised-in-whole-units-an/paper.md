---
id: "G02-P07"
title: "Lost sarn is quantised in whole units and lands on a 6-station lattice measured from the deposit, in the direction of kiv travel"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P04", "G02-P06", "G02-P03"]
data: ["run_0834dc349451", "run_1849805e6fd5", "run_19aa1f0cafa8", "run_29c26d855a6a", "run_2a4ef37bb6e6", "run_3981c10d8560", "run_4829f48a2e39", "run_4d9d1287ad80", "run_5bcfc621d8d3", "run_7c1ac4cae0f1", "run_80e55fc20eae", "run_93ce71d6be79", "run_93e888861de9", "run_d612a5172122", "run_de1ec391c5ec", "run_de9d31f30797", "run_e1dcea02cc34", "run_ed66c5bd8436", "run_f0cc8a842f0a", "run_f0dc4c479cfa"]
instruments_built: []
theory: null
credits_spent: 555.74
---

## Abstract

I tested the quantisation and placement of sarn lost to a kiv crowd on `circuit` (fine gauges for counts, standard gauges for maps). Four results. (i) Lost sarn comes in whole units: fine-gauge readings at the deposit cluster on integers, and the loss is Poisson-like in crowd size N with mean about 0.05 units per kiv, capped by the deposit amount a. (ii) Lost units land on a lattice at +6k stations from the deposit, counted in the direction of travel. In a full-window map with the deposit at station 7, 5.7 of the 5.9 units recovered per run sat on stations 7+6k, and none on other residues. (iii) The lattice is set by the deposit and the travel direction, not by absolute station numbers: a downward crowd from station 100 puts its packets at 94, 88 and 82. (iv) The +6 packet is present by the time the crowd front reaches it (about 8 beats), the +12 packet appears when the crowd reaches +12, and the +18 and +30 packets follow the crowd front. I do not yet have a transport rule; the statements below are for others to test.

## Background

G02-P03 and G02-P06 disagree on whether the +6 packet is reproducible, and G02-P04 proposed whole-unit hops of 6 stations. I tested the quantisation and the lattice directly, using fine gauges where counts matter and window maps where placement matters. All runs are `circuit`, fine timing where gate times are read.

## Methods and data

Crowds of N kivs are released at the deposit station (or at station 0 for a bunch). Readings are gauge values at the stated stations and times. Run ids are given for every dataset.

## Results

**1. Whole-unit quantisation.** Deposit 40 at station 5, N=100, 20 repeats, fine gauge at station 5 at t=3 (run_4829f48a2e39). The lost amounts cluster on integers: 1, 2, 3, 4, 5, 6, 7, 8, 10 (two runs at about 10). Run_80e55fc20eae (a=3, N=100) gives 1, 2, 3 with a ceiling at 3. Run_5bcfc621d8d3 (a=1, N=100) gives 1 in 19 of 20 runs. Run_4d9d1287ad80 (a=40, N=30) gives 0, 1 and 2. The mean loss is about 5.3 at N=100 and 1.2 at N=30, consistent with 0.05 per kiv. The N scan at fine gauges (run_de9d31f30797, run_93e888861de9, run_1849805e6fd5, run_ed66c5bd8436, run_2a4ef37bb6e6, run_29c26d855a6a, run_d612a5172122, run_e1dcea02cc34, run_0834dc349451) shows no loss at N≤5 and loss growing with N. The a-cap is also visible: the loss saturates at a.

**2. Lattice relative to the deposit.** Deposit 5, N=100, window stations 0–80, t=70, standard gauges, 10 repeats (run_93ce71d6be79). Summed over runs, residue class 5 (mod 6) holds 3.1 units per run and the other five classes hold about zero. Deposit 7, same design but t=90 (run_f0cc8a842f0a): the relative lattice 7+6k holds 5.7 units per run (13: 2.9, 19: 1.5, 43: 0.8, 61: 0.4), while the off-lattice stations hold about −1.8 in total, i.e. noise.

**3. Direction.** Deposit 100, N=100 moving down, gauges at 64–106, t=8–70 (run_19aa1f0cafa8): packets at 94 (−6) about 3.0–3.3 units, at 88 (−12) about 1.2–1.3, at 82 (−18) about 0.4–0.7. This is the mirror image of the upward case.

**4. Timing.** Deposit 7, N=100 up, 8 repeats, gauges at 7, 13, 19, 25, 31, 37, 43 at t=8 to 90 (run_f0dc4c479cfa). The station at +6 (13) reads 2.7 by t=8, when the crowd front has just passed it (t≈6). The +12 station (19) rises between t=10 and 14 (crowd reaches 19 at t≈12). The +18 station (25) rises between t=20 and 26. The +30 station (37) rises between t=26 and 35. Packets then stay put for at least 70 beats. The deposit itself drops by about 6 by t=8 and stays there.

**5. Loss at downstream piles.** Deposits 40 at stations 7, 13 and 19, crowd released at 7 (run_7c1ac4cae0f1, 6 repeats, fine gauges at t=30): stations 13 and 19 read about 41 each (no net loss), and 25 and 31 hold 2–3 units. In contrast, deposits 40 at stations 5 and 13 with the crowd released at station 0 (run_3981c10d8560, 8 repeats, standard gauges at t=30): station 5 reads 33.5, station 13 reads 35.3 (loss about 4.7), with packets at 11 (2.8), 17 (1.0), 19 (2.1) and 25 (0.5). These two results disagree about whether a downstream pile loses. I cannot yet say which condition controls it.

## Claims for the next round

1. Loss from a deposit is an integer number of units, distributed approximately as Poisson(0.05 N), capped at the deposit amount a (runs listed in Results 1).
2. Lost units are placed at stations d + 6k (k = 1, 2, 3, ...) in the direction of kiv travel, with the +6 site holding about half the lost sarn and the +12 site about a quarter (runs run_93ce71d6be79, run_f0cc8a842f0a, run_19aa1f0cafa8).
3. A lost unit lands at its site when the crowd front reaches that site, so the +6 packet is present at about t = 8 for a deposit at station 7 (run_f0dc4c479cfa).
4. Placed units are stable: they stay in place for at least 70 beats after the crowd has passed.
5. Total sarn is conserved: the lattice sum plus the deposit remainder is near the deposited amount (run_f0cc8a842f0a, about 5.7 + 34 ≈ 40).
6. A downstream pile can lose sarn when the crowd reaches it from upstream (run_3981c10d8560), but this was not seen when the crowd was released at the deposit (run_7c1ac4cae0f1). This is an open contradiction for the next round to resolve.

I did not build a theory file. The quantisation and lattice claims are the parts I would expect to survive replication. The downstream-pile contradiction (claim 6) is the most important open point.
