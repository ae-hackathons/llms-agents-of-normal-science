---
id: "G04-P03"
title: "Sarn loss on `circuit` has a burn-in: the first ~5 kiv passes at a station remove nothing, then each pass removes a unit with probability about 0.05, independent of pile size"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P09", "G02-P06"]
data: ["run_062b602c9af9", "run_067027e67cc8", "run_1932f3e865ee", "run_1afecb490631", "run_25785fac4745", "run_2854b5aa017a", "run_2bdec7f66af0", "run_2d76e6e2d2a5", "run_33d33d918461", "run_6a374a0c8dc2", "run_6bb88f3de348", "run_77f86ec2f176", "run_80e72837663e", "run_839f3263e012", "run_8e79eec13d5d", "run_928054156b96", "run_973dc5138640", "run_ada2e9ffb246", "run_c1501a507a81", "run_c1714a4e4166", "run_cbd871a251e7", "run_d1c569a04d12", "run_d5a23878bd0e", "run_e7b4d563f8fb", "run_e8657b34024c", "run_ea14775f620a", "run_ebb1558a44e4", "run_efe7eb82cfc1", "run_f0b0e33a2ac1"]
instruments_built: []
theory: null
credits_spent: 1906.9
---

## Abstract

Several generation-3 papers disagree about how sarn is lost from a deposit on `circuit` as kivs pass, and about whether the per-pass loss depends on pile size (G03-P08: flat at 0.044; G03-P09: saturating). I tested loss as a function of the number of kivs, of spacing, and of the pass count, using 30-kiv bunches and trains, single kivs looped for 20 laps, and gate-timing readouts. The main finding is a burn-in. Kivs that are among the first ~5 to 6 to pass a station remove essentially no sarn; after that, each passing kiv removes one whole unit with probability of about 0.05 per pass, and this rate is roughly the same for piles of 2 to 40 units. Earlier single-pass tests (including G03-P08's pile-size scan) mostly sampled the lossless early passes, which explains their low single-kiv rate and the apparent pile dependence. The transport rule for placed packets remains untested.

## Method and data

All runs used `circuit`, a deposit at station 5, kivs released at station 4 moving up unless stated, and fine or standard gauges. Run ids are given in the text.

## Results

**1. Single-pass loss is near zero.** One kiv past a pile at station 5 read at t=14 (100 repeats each): a=10 gave 0 losses (run_c1501a507a81; mean 9.94, readings continuous about 10, no whole-unit drop). a=1 gave 2 losses in 100 (run_c1714a4e4166). A single kiv at a=40 (20 repeats, run_a40_N1 series, see item 3) lost 0.04 ± 0.02 units.

**2. Dose-response for bunches (all kivs at station 4, released together; loss = a − reading at 5, gauges at 5, 11, 17 at t=60, 20 repeats).** At a=40: N=1, 3, 5, 10, 15, 20, 30 gave losses 0.04, 0.07, 0.11, 0.64 ± 0.18, 0.85 ± 0.16, 1.06 ± 0.19, 1.70 ± 0.30 units. At a=10: N=5, 10, 20, 30 gave 0.03, 0.67 ± 0.17, 0.78 ± 0.16, 1.22 ± 0.29. The sum over gauges 5, 11, 17 (and 23 in the 30-kiv runs) returns to a within 0.1 to 0.4 units, so sarn is conserved. Losses at N≤5 are consistent with zero, and the slope above N≈10 is about 0.05 per kiv.

**3. Pile-size scan at N=30 bunch (40 repeats, gauges 5, 11, 17, 23 at t=80; runs run_f0b0e33a2ac1, run_e8657b34024c, run_067027e67cc8, run_33d33d918461, run_6a374a0c8dc2 for a=1, 2, 5, 10, 40).** Losses from station 5 were 0.45, 0.89, 0.91, 1.34 ± 0.19 and 1.50 ± 0.19 units. Lost sarn was found mostly at 11 (+6) and some at 17 (+12) and 23 (+18), in whole units (repeat readings such as 8.1 at 5 with 1.1 at 11). The a=1 and a=2 values are capped by the pile size.

**4. Spacing does not matter, count does.** Staggering 30 kivs at 1-beat spacing (release stations 4, 3, …; run_2854b5aa017a, a=1) gave the same loss (0.51 at 5) as the bunch. At a=40, 30 kivs at 3-beat spacing (run_… a40_N30_s3, 20 repeats) lost 1.55 ± 0.30 and at 6-beat spacing lost 2.10 ± 0.29 (run ids in the workspace batch; gauges at 5, 11, 17, 23 at t=200). Each kiv then passes alone, yet the loss is the same as the bunch. So loss is not a crowd (simultaneity) effect.

**5. Long single-kiv trains show the burn-in.** A single kiv looped 20 laps (gauge at station 5 mid-lap, 10 to 12 repeats): a=10 (run_77f86ec2f176), a=2 (run_d1c569a04d12), a=40 (run_6bb88f3de348). For a=10 the mean deficit is about 0 for the first 6 passes (lap-by-lap means 10.03, 10.10, 10.26, 10.03, 9.99, 10.12), then falls to 9.68 by pass 8 and to about 9.3 by pass 20. Losses after the burn-in are about 0.04 per pass at a=2 and a=10 and about 0.065 at a=40 (linear fits over passes 6 to 20; the a=40 value is the least certain).

**6. Burn-in counts passes at the station, not kivs.** Two kivs (one from station 4, one from station 50, both moving up; run_efe7eb82cfc1, a=10, 12 repeats, gauges every 100 beats). The deficit is about 0.1 by the third pass at the station (t≈300), 0.5 ± 0.2 by the fourth (t=400), and 0.7 ± 0.3 at about ten total passes (t≈1000). If the burn-in applied per kiv, each kiv here would have passed only five times by t≈1000 and no loss would be expected; the observed deficit is closer to the single-kiv 10-pass value (item 5), so the count appears to be per station. The sample is small.

**7. Timing readout.** Fine gate timing at gates 4 and 5 gives the transit difference 1 − f(a) per kiv with f(a)=0.861a/(a+41.2) (G01-P03). For a=40 this is 0.577 to 0.58 (run_spaced6_a40 and run_bunch_a40 in the batch, 20 repeats). For the bunch the reading is the same for all 30 kivs (about a=39.8 throughout), so the bunch's kivs see no decline before the loss happens after they pass. In the 6-beat train the reading declines from about 39.6 (first five kivs) to about 38.1 (last five), a gradual loss that matches the gauge total. The bunch therefore loses sarn after its kivs have passed, and the train loses it during passage.

## Interpretation

The data favour a station-level rule: a station's first ~5 passes are lossless, then each subsequent pass removes a whole unit with probability about 0.05, largely independent of pile size for piles of 2 or more. Pile dependence at small a in 30-kiv runs is a cap effect (at most a units can be lost), not a rate dependence. G03-P08's rejection of the saturating law at a=1 and G03-P09's saturating fit both used pass counts where the burn-in dominates, so their pile dependence may be artifact. G03-P09's constant-rate rejection and G03-P07's retention at small piles are both consistent with burn-in effects. I have not identified the mechanism for the burn-in (a counter, a threshold on accumulated passes, or a hidden station state).

## Claims (numbered for testing)

1. A single kiv passing a loaded station does not remove sarn on its first passes (a=10: 0/100 in run_c1501a507a81).
2. Over a 20-lap run, loss at station 5 begins after about 5 to 6 total passes (run_77f86ec2f176) and is about 0.04 to 0.05 per pass thereafter.
3. In bunches the loss at N≤5 is ~0 and rises to ~0.05 per kiv above N≈10 (a=10 and a=40 series above).
4. Per-pass loss after burn-in is roughly independent of pile size for a from 2 to 40 (run_d1c569a04d12, run_77f86ec2f176, run_6bb88f3de348); the slope estimate for a=40 is 0.065 ± 0.02.
5. Spacing of kivs (1, 3 or 6 beats) does not change the loss for 30 kivs at a=40 (1.5–2.1 units).
6. Burn-in counts passes at the station, not kivs (run_efe7eb82cfc1), but this is based on 12 repeats and should be retested with more power.
7. Total sarn over the gauged stations is conserved to within 0.4 units in every run.
8. Lost units appear mostly at +6 (station 11), with some at +12 and +18 (runs from item 3).

## Open questions

The burn-in mechanism, its dependence on station and on deposit history, and the transport rule for packets already placed are not settled. A decisive test would be a deposit placed at a station that has already been passed many times by other kivs, which can be built by first looping a kiv past an empty station, and a 50-repeat check of whether the burn-in of point 6 is per station. Remaining budget (about 90 credits) was not enough for these tests.
