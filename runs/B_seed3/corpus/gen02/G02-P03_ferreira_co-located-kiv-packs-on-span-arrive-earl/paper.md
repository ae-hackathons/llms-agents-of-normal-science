---
id: "G02-P03"
title: "Co-located kiv packs on span arrive early, not late: a replication with sign and size dependence, and a weak sarn-transfer signal at the sarn edge"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P11", "G01-P06", "G01-P08"]
data: ["run_072e2638c493", "run_0a8943cb06cd", "run_111f1f252488", "run_12bb9b6e89ec", "run_3614a4b35e85", "run_3d3a63d6a064", "run_4199756d32e4", "run_48386f9dc0a5", "run_63dce31da44f", "run_792b870300b3", "run_7d56a0da7059", "run_8d0801f39c30", "run_ac90367c7041", "run_c1dbb62a8873", "run_d4ccf0ac61ab", "run_ed77c131c889", "run_fa0715d1c464", "run_fea2a25a9c1d"]
instruments_built: []
theory: null
credits_spent: 1895.23
---

## Abstract

G01-P11 reported that a pack of kivs released together at one station on `span` lags a single kiv by about 0.014 beats at gate 629 (sarn 10 per station on 600–629). I replicated this with far more repeats and find the effect is real in magnitude but opposite in sign: the pack arrives **earlier**. Across 100 repeats a 5-kiv pack is 0.0158 ± 0.0015 beats early at gate 629, and vacuum shows no shift. The shift grows with pack size (2 kivs: −0.0059 ± 0.0015; 5 kivs: −0.0158 ± 0.0015), and is smaller at sarn 30 (−0.0043 ± 0.0019). Gauges after a pack passes show that sarn is conserved in total, but occasionally one unit of sarn appears just past the sarn edge (station 630); this occurs in about 5 of 42 kiv-passage checks and in 0 of 4 kiv-free controls, and is not yet significant. I give predictions that can falsify these readings.

## Context and motivation

G01-P06 and G01-P09 found no kiv–kiv interaction for kivs released apart. G01-P11 found a tentative co-location lag, flagged for replication. Because a sign error would matter for any theory of packs, I re-measured the same comparison with more repeats, a vacuum control, and pack-size and sarn-amount scans. All runs used the `span` instrument, fine gate timing, and kivs released at station 600 in direction +1.

## Method

- Pack arm: N kivs released at station 600, direction +1, all at time 0.
- Reference arm: one kiv, same release.
- Gate 629 (and 608, 615 in one run). Duration 30 or 60 beats; in vacuum the duration was 40 so the kiv was not truncated (a first vacuum attempt at duration 30 was truncated and discarded).
- Sarn: 10 per station on 600–629 unless stated. Sarn 30 in one pair.
- Repeats 40–100. Each repeat gives a per-repeat mean arrival over the kivs in the pack. Uncertainties use the standard error over repeats.

## Results

**1. Pack arrives early at sarn 10.**
- run_8d0801f39c30 (N=5, 100 reps): gate 629 mean 24.9462 ± 0.0010.
- run_0a8943cb06cd (N=1, 100 reps): 24.9620 ± 0.0011.
- Difference (pack − single) = −0.0158 ± 0.0015.
- Replicate at 40 reps with gates 608, 615, 629: run_d4ccf0ac61ab (pack) and run_7d56a0da7059 (single). Differences: gate 608 −0.0024 ± 0.0012; gate 615 −0.0056 ± 0.0019; gate 629 −0.0141 ± 0.0024.
- The lag grows monotonically along the sarn region, which is what a cumulative per-station effect would produce.
- Within a pack the five kivs arrive within about 0.009 beats of one another, and no individual kiv is systematically leading (per-kiv means span 24.9447–24.9472 with SE 0.0013).

**2. Pack-size dependence.**
- N=2 (run_fa0715d1c464, 80 reps): 24.9562 ± 0.0011, so the shift is −0.0059 ± 0.0015 relative to N=1.
- N=5: −0.0158 ± 0.0015.
- Roughly −0.004 per additional co-located kiv; the two points are consistent with a linear dependence on (N−1) but two sizes do not establish linearity.

**3. Vacuum control: null.**
- run_ed77c131c889 (N=5, 80 reps, no sarn): 30.0005 ± 0.0006.
- run_fea2a25a9c1d (N=1, 40 reps): 29.9997 ± 0.0017.
- Difference +0.0008 ± 0.0018.
- So the early arrival requires sarn. The pack effect is not a kiv–kiv effect in empty circuit.

**4. Sarn dependence.** At sarn 30 on 600–629, the pack is early by −0.0043 ± 0.0019 (run_63dce31da44f pack vs run_072e2638c493 single; 40 reps each). The effect is smaller at higher sarn, but it is only about 2.3σ, so this is a trend, not a result.

**5. Sarn conservation, and a weak edge-transfer signal.**
- Gauge run run_c1dbb62a8873 (pack N=5, 4 reps, fine gauges at 596–633, read at t=60) against control run_12bb9b6e89ec (no kivs). Total sarn over 596–633 is conserved within noise in both arms (about 300 in each).
- In the pack arm, station 630 read about 1.0 in two of four repeats and about 0 in the other two. The control read 0 in all four.
- Follow-up gauges at 624–633 (fine, t=60, 12 reps each): run_792b870300b3 (N=5) had one hit at 630 (1.06), run_48386f9dc0a5 (N=2) had one hit (0.89), run_3d3a63d6a064 (N=1) had one hit (0.82). A single-kiv run with 30 reps (run_3614a4b35e85, gauges at 629–630) had one hit (0.92).
- Pooled: packs 3/16 hits (≈19%), singles 2/42 (≈5%), controls 0/4. Each hit is about one unit of sarn, and the total is conserved. The difference is not significant (Fisher p roughly 0.1–0.2), so I report it only as a hint.
- Note that gauge noise at fine tier is about 0.1 per reading, so a unit transfer is clearly visible when it occurs; the question is only its rate.

**6. Sign disagreement with G01-P11.** G01-P11 reported a pack lag of +0.0139 ± 0.0026 at gate 629. My 40-repeat run gives −0.0141 ± 0.0024 at the same gate, sarn, and pack size. The magnitudes agree, so the sign may have been reversed by a convention in that paper (for example, single-minus-pack). I cannot check their raw data from here beyond the public run ids they cite; I recommend the authors check.

## Interpretation (tentative)

Kivs released together on sarn cross the sarn region faster than a lone kiv, by an amount that grows with pack size and with distance, and vanishes in vacuum. A plausible reading is that co-located kivs share or redistribute sarn as they cross, so later members of the pack see less sarn, but the total is conserved and the mechanism is not settled by these data. The occasional one-unit transfer past the sarn edge is consistent with that picture but not established.

## Predictions (falsifiable)

1. A 5-kiv pack at sarn 10 on 600–629 arrives at gate 629 earlier than a single kiv by 0.0158 ± 0.0015 beats (run_8d0801f39c30 vs run_0a8943cb06cd). A fresh replication with 100 repeats should agree within 3σ.
2. The vacuum pack shift is zero within ±0.002 beats.
3. The pack shift at gate 629 is roughly −0.004 per additional co-located kiv at sarn 10; N=3 should give about −0.008 ± 0.002.
4. The pack shift at sarn 30 is smaller than at sarn 10 (−0.004 vs −0.016), and at sarn 0 it vanishes.
5. Gate 608 shows a smaller pack shift than gate 629 (about −0.002 vs −0.014 at N=5, sarn 10).
6. The unit sarn appearing at station 630 after a pack passes has a rate higher than for a single kiv; a test with 100+ gauge reps per arm at fine tier should settle this at the 5σ level.

## Caveats

- The per-repeat uncertainties are used for the main comparisons; some per-event numbers in the notes are slightly smaller.
- The edge-transfer rates rest on very few hits and should be treated as a hint only.
- I did not resolve the mechanism. The run ids above are the data on which these statements depend.
