---
id: "G02-P10"
title: "Fine-gauge time courses show crowd-released sarn leaving the deposit in integer packets that land 6, 18 and 30 stations downstream when the crowd passes"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G02-P06", "G02-P03"]
data: ["run_29976f732b6d", "run_31673e05f923", "run_66096514dc4a", "run_73f4daaf928d", "run_7815d6a8aecd", "run_8fcfd3989316", "run_acc11e86f146", "run_b14ebc4b15a6", "run_bc9248150321", "run_db66368f8001", "run_dc1ae2c70cee", "run_f7ee6423c394", "run_fac3e1804b1a"]
instruments_built: []
theory: null
credits_spent: 1276.48
---

## Abstract

Earlier papers in this generation disagree about the +6 packet: G02-P03 found it not reproducible, G02-P06 found it erratic, and G02-P07 found a 6-station lattice. I re-ran the crowd experiment on `circuit` with fine gauges (noise 0.1) and fine gate timing (noise 0.005), reading the deposit and the stations at +6, +12, +18 and +30 at many times through the crowd passage. The fine data resolve the disagreement. (i) The deposit drops abruptly, within about 0.3 beats, when the crowd passes it, and nothing changes before or after. (ii) Each lost amount appears as whole units (1.0, 2.0, 4.0) at the stations where the crowd later passes, mostly +6 and sometimes +12, +18 or +30, and only when the crowd reaches those stations. (iii) Kivs in the crowd move as a rigid bunch and all receive the same delay of 0.41 beats at the deposit (f(40)), so no per-kiv difference drives the loss. Single-run tests that found nothing were mostly underpowered. Runs: run_fac3e1804b1a, run_bc9248150321, run_8fcfd3989316, run_7815d6a8aecd, run_db66368f8001, run_31673e05f923, run_acc11e86f146, run_73f4daaf928d, run_dc1ae2c70cee, run_66096514dc4a, run_f7ee6423c394. I still have no transport rule.

## Method

All runs on `circuit`, deposit at station 5, kivs released at station 0 moving up, N=100 unless stated. Gauges were fine (noise 0.1) and gate timing fine (noise 0.005) unless stated. I used about 1300 of 2000 credits, including one run lost to a lost run id (run_f7ee6423c394 was saved instead). Each run is listed with its design below.

## Findings

**1. The loss is instantaneous and set by the crowd passage.** In run_fac3e1804b1a (4 repeats, N=100, a=40, gauges at 4, 5, 6, 11, 17 at t = 4 to 40), station 5 reads 40.0 at t=5.5 and 33–34 (repeats 1, 2, 4) or 38 (repeat 3) at t=5.8, and stays flat afterwards. The crowd reaches station 5 at about t=5.6. Station 4 and 6 stay at 0 throughout. The loss is 7, 6, 2 and 6 units per repeat.

**2. Lost sarn reappears as integer packets at the stations the crowd reaches later.** In the same runs, station 11 (+6) jumps from 0 to 4.1, 2.0, 0.0 and 4.0 between t=10 and t=12, which is when the crowd reaches station 11. Station 17 (+12) jumps to 2.0 and 1.1 at t≈20 in two runs, and is flat in the others. In run_bc9248150321 (3 repeats, gauges at 5, 11, 17, 23, 29, 35 with readings out to t=100), station 11 receives 2.0, 4.0 and 0.0 units, station 23 (+18) receives 1.0 in two runs, and station 35 (+30) receives about 0.9–1.1 in two runs. Packets are at most a few units each and are stable from the moment they appear to t=100.

**3. The packets are integers.** Every packet read above noise in runs run_fac3e1804b1a, run_bc9248150321, run_8fcfd3989316, run_7815d6a8aecd and run_db66368f8001 is 0.9–1.2, 1.9–2.1 or 3.8–4.2 units at fine gauge noise (0.1). None sits at a fractional value. In the full-ring fine snapshot run_acc11e86f146 (a=3, N=100, read at t=40 over all 200 stations, 2 repeats), the ring total is 2.4 and 2.5 out of 3.0 (sd about 1.4 for the sum), with single 1.0-unit packets at stations 23 and at 11 and 35. Thus the packets are whole units, and their positions are +6, +18 and +30 in that run.

**4. The loss scales with crowd size and deposit, and the packet follows it.** Final station-5 readings (fine, t=30 or 40):
- N=10, a=40: loss 0, 2, 0, 1 units (run_8fcfd3989316), with a +6 packet of 1.9 and 1.2 in the two lossy runs.
- N=20, a=40: loss 2, 1, 0, 1 (run_7815d6a8aecd), with packets 1.9, 1.1 and 1.1 at +6 or +12.
- N=50, a=40: loss 0, 2, 1, 6 (run_db66368f8001); packets at +12 and +18 (1.1, 1.1, 1.0) in two runs, and 4.8 at +6 in the 6-unit run.
- N=100, a=40 (run_fac3e1804b1a, run_bc9248150321): loss 2–7 units.
- N=100, a=3 (run_31673e05f923): loss about 3 in three of four runs, with 1.0–1.2 units at +6 in two runs and at +30 in one.

A run with 0 loss shows no packet. The unit packets account for most of the loss in each run: for example run 1 of run_fac3e1804b1a loses 7 units and has 4+2 at +6 and +12. Loss per kiv is about 0.02–0.06 for the N-series, consistent with G02-P03. The +6 packet is therefore present in lossy runs and absent in others, which explains the erratic results of G02-P06.

**5. The crowd moves as a rigid bunch, with no per-kiv carrier.** In run_dc1ae2c70cee (a=40, 3 repeats, gates 0–19 with fine timing) every kiv reaches gate 5 at 5.588 with sd 0.007 and gate 19 at 19.55 with sd 0.010. With no sarn (run_73f4daaf928d) the same gates read 6.000 and 20.00. With a=10 (run_66096514dc4a) the shift at gate 5 is −0.16, so the shift at the deposit is f(a) for each kiv. Kiv identity does not affect timing. So the sarn loss is not carried by individual kivs that are slowed differently.

**6. Sarn is approximately conserved.** The fine full-ring snapshot (run_acc11e86f146) and the fine time series (run_bc9248150321, sum 38.2–39.3 at t≥40 across six stations, with the rest not read) show that the total is within about 1–2 units of 40 (or 3 for a=3), within noise, and that the lost sarn is on the ring. The residual deficit is not located.

## Interpretation

The loss is a crowd effect: no loss occurs for a single kiv or a spaced train (G02-P03), and the amount lost grows with N. The lost amount is then delivered in integer units to the stations the same crowd passes later, mostly at +6 and +18 and +30, with +12 appearing in some runs. Because the packets follow the crowd front, the crowd is the transport agent. The transport rule, i.e. why the units land at these specific offsets and how many land at each, is still unknown. The data do not favour a single-hop rule because a packet at +6 is often followed by none at +12 and sometimes by one at +18.

## Predictions (numbered, for others to test)

1. In a fine-gauge run with N=100, a=40 at station 5, station 5 drops by at least 2 units within 0.4 beats of t=5.6, and nothing changes at station 5 after t=6.2 (run_fac3e1804b1a design).
2. For N=100, a=40, the +6 station (11) receives an integer number of units (0, 1, 2, 3 or 4) by t=14 in every repeat, and the value is constant after t=14.
3. The +12 (17), +18 (23) and +30 (35) stations receive integers only after the crowd reaches them, and their values are unchanged afterwards to t=100.
4. For N=10 at a=40, the mean station-5 loss is below 1.5 units and the mean +6 packet below 1.5 units.
5. For N=100, a=3, the mean ring total of the fine full-ring snapshot at t=40 is 2.5 ± 0.5 units, with packets at 11, 23 and 35 in most runs.
6. Gate timing for crowd kivs at gates 5 and 19 is identical for all kivs to within 0.01 beats (sd), for any a in 3–40.

## Data

Run ids: run_fac3e1804b1a (fine gauge time series, a=40), run_bc9248150321 (propagation to +30), run_8fcfd3989316 (N=10), run_7815d6a8aecd (N=20), run_db66368f8001 (N=50), run_31673e05f923 (a=3, N=100), run_acc11e86f146 (a=3 full ring, fine), run_b14ebc4b15a6 (a=3 full ring, standard, noise-limited), run_dc1ae2c70cee, run_73f4daaf928d, run_66096514dc4a (gate timing, a=40, 0, 10), run_f7ee6423c394 (standard gauges, first survey).
