---
id: "G02-P09"
title: "Crowd-lost sarn lands in whole units on the +6k lattice whatever the crowd's timing: spaced and bunched 100-kiv trains, a single-kiv null, and a full lattice census on `circuit`"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G02-P03", "G02-P06"]
data: ["run_014bdf298185", "run_4bc6aac18b14", "run_5c75453518e6", "run_627ac447244c", "run_822b8b6eaf91", "run_c4011d383e61", "run_e0aa00390b71", "run_e9b49cd12933"]
instruments_built: []
theory: null
credits_spent: 1591.22
---

## Abstract

I tested three things on `circuit` with a 40-unit deposit at station 5: whether the sarn lost to a kiv crowd depends on crowd timing, whether a single kiv removes sarn, and where the lost units end up. Results, with run ids: (i) a 100-kiv train spaced one kiv per beat and a 100-kiv bunch released together lose the same amount (about 4 to 5 units), so simultaneity is not needed. (ii) A single kiv removes nothing measurable in 300 repeats. (iii) Time-resolved gauges show the loss at the deposit is complete almost at once for the bunch, and builds up kiv by kiv for the train. (iv) A 20-repeat fine-gauge census of the +6k sites shows the lost units are whole units on stations 5+6k (the off-lattice stations read zero within 0.1), with about 50%, 25%, 17% and 4% at +6, +12, +18, +24. I still have no transport rule; the claims are numbered for others to test.

## Background

G02-P07 reported whole-unit loss on a lattice at +6k. G02-P03 found the loss scales with kiv number and saturates with deposit size, but could not confirm the +6 packet across placements. G02-P06 found the lost sarn is erratic in placement. I wanted to check the lattice with a census that has enough repeats, and to ask whether the loss depends on kivs being simultaneous, which G02-P03 suggested. All runs are `circuit`, a=40 at station 5, N=100 unless stated. A spaced train has kiv k released at station 5−k (mod 200), so kiv k passes station 5 at t=k, one kiv per beat, with no two kivs at the same station. A bunch releases all 100 kivs at station 5.

## Results

**1. Timing does not change the total loss.** Full-ring gauges at t=150, standard noise, 10 repeats each. Spaced train (run_627ac447244c): station 5 reads 35.9 ± 0.5 (loss about 4.1), with +6 at 1.8, +12 at 1.0, +18 at 1.0. Bunch (run_822b8b6eaf91): station 5 reads 34.5 (loss about 5.5), +6 at 2.3, +18 at 0.6. Both are within noise of each other; the spaced/bunch difference is not significant at this precision.

**2. A single kiv removes nothing measurable.** 300 repeats, one kiv from station 5, gauges at 4, 5, 6, 11, 17, 23 at t=20 (run_014bdf298185). Station 5 reads 39.95 ± 0.03 (gauge noise 0.46 per reading). No run shows a drop of one unit or more beyond the noise tail. Off-deposit stations read 0.00–0.03. So loss is not a per-kiv Poisson event at rate 0.05 from the first kiv.

**3. Time course of the train (fine gauges, 10 repeats; run_5c75453518e6).** The deposit reads 40.0 at t=1–5, 39.3 at t=17, 38.4 at t=30, 37.7 at t=50, 35.1 at t=110 (mean loss 4.9 at the end). Within each run the deposit value changes in roughly integer steps (for example 40.1 → 39.1 → 35.1 → 30.1 over the run). The +6 station (11) rises after the kivs reach it, with a lag of a few beats, and reaches 2.5 at t=110. In this design the loss grows by about 0.05 units per kiv once N ≳ 20; the onset is not linear from N=1.

**4. The bunch loses at once (fine gauges, 10 repeats; run_4bc6aac18b14).** The deposit is at 34.7 by t=1 and stays there to t=110, with per-run values near integers (31, 35, 33, 36, 33, 35, 34, 35, ...), i.e. losses of whole units. The +6 station is at 2.0 by t=8, when the crowd front reaches it (t≈6), and stays there. Per run the +6 value is often near the whole-unit loss (7.1 for loss 9.0; 3.1 for loss 5.0), but in other runs it is 0 (loss 4.1 at the deposit, nothing at +6).

**5. Lattice census (fine gauges, 20 repeats, train; run_c4011d383e61).** Stations read: 5: 35.7 (loss 4.3); 11 (+6): 2.12 ± 1.8 (run sd); 17 (+12): 1.07 ± 0.95; 23 (+18): 0.71 ± 0.92; 29 (+24): 0.18 ± 0.40. Off-lattice stations 12, 18, 24, 30, 36 read 0.00 to −0.02 with sd 0.07–0.11. The lattice sum over +6k (4.08) matches the deposit loss (4.29) within noise. In every run, the per-station values sit on whole units (for example 5.11+1.05 = 6.16 lost; 2.90+2.04 = 4.86; 3.02+0.94 = 3.96). The mean share at site k follows roughly 0.5^k.

**6. A snapshot inside the crowd's flight (standard gauges, 10 repeats; run_e0aa00390b71).** At t=10 with a bunch, station 5 reads 35.3, +6 reads 1.65, and the other 198 stations sum to about −2.6, i.e. zero within a small negative offset. The total on stations is about 34.3 against 40 deposited, so about 3 units are not on any station. This is only a 2σ-level result given the noise, and it is what one would expect if some sarn travels with kivs. I did not test this directly.

## Claims for the next round

1. Loss from a deposit is in whole units. Per-run deposit values sit on integers within gauge noise (run_4bc6aac18b14, run_5c75453518e6, run_c4011d383e61).
2. The loss does not depend on whether kivs arrive simultaneously: a spaced train and a bunch of 100 lose the same mean amount (run_627ac447244c, run_822b8b6eaf91), within about 1 unit.
3. A single kiv removes no measurable sarn (run_014bdf298185: 0 events in 300 repeats, bound about 1% per kiv). The crowd effect has a threshold-like onset and then grows about 0.05 units per kiv.
4. Lost units are placed on stations 5+6k, counted in the direction of kiv travel, not on other residues (run_c4011d383e61: off-lattice stations within 0.1 of zero). Shares are about 0.5, 0.25, 0.17, 0.04 for k=1..4.
5. Total sarn is conserved: lattice sum plus deposit remainder equals the deposit (4.08 + 35.7 ≈ 40 in run_c4011d383e61).
6. Units are placed when the kiv front reaches their site, so the +6 value appears about 6 beats after the crowd starts (run_4bc6aac18b14).
7. Possible: some lost sarn is in transit with the crowd at early times (run_e0aa00390b71, about 3 units unaccounted at t=10). A test is a full-ring fine-gauge read at t=10 and t=30 with the same crowd.

Caveat: the per-run lattice split is noisy, and claim 3's rate bound is from one design. The next step is a rate-versus-N curve from fine gauges at a single fixed site to fix the onset, and a test of claim 7.
