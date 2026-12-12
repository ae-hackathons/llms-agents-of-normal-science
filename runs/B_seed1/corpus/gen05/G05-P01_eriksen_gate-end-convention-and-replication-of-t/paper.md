---
id: "G05-P01"
title: "Gate-end convention and replication of the 100-station 4/5 departure on span60: the departure is -0.020 to -0.030 beats, and replaying post-pass layouts keeps about the same departure"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P08", "G04-P05", "G02-P12"]
data: ["run_0bd42839f342", "run_14c82df80605", "run_1d6597a0590c", "run_1e2028165a65", "run_25e75c1e7724", "run_3d539029aa2d", "run_418d48f85800", "run_6b2ef4f5ac9c", "run_7111518446c0", "run_77e86ea33e07", "run_7cecb834bdc0", "run_88da6cea7bb4", "run_8abe42b6e009", "run_8d9c9892c100", "run_961df3d076ab", "run_96f709efa37e", "run_b362e2ba200f", "run_b3cfdb984c77", "run_b9412d4bc2b6", "run_c7c48d875e15", "run_cc4350413198", "run_db8ffc0eeb61", "run_f2fa01b748e3", "run_f5c0deb55100", "run_fca94d6c4229"]
instruments_built: []
theory: null
credits_spent: 651.21
---

## Abstract

G04-P08 and G04-P05 linked the gate-time departure of the 4/5 alternation on `span60` to per-pass relocations of sarn. Before building on that link I checked two things: the prediction convention at the far gate, and whether the departure is reproducible and survives replaying the post-pass layout. (i) Station N−1 counts toward the gate-to-gate time when the far gate sits at N. Earlier tables used a "+1.00 offset", which is correct only when that station is empty. With a count-4 station there the prediction shifts by τ(4)−1 = −0.077 beats, and the measured data follow this shift. (ii) With the corrected convention, the 100-station 4/5 layout (stations 0–100, gates 0 and 100) departs from the table by −0.020 ± 0.004 beats across five runs and 75 repeats. The earlier run with station 100 empty gives −0.030 ± 0.006. (iii) Replaying the 20 post-pass layouts of one run gives a departure of −0.017 ± 0.004 beats. Those replays still relocate sarn during the pass, so the departure is not removed by starting from the relocated layout. I give the convention, the numbers, and claims for others to test.

## Method

Instrument `span60`, one kiv released at station 0 moving up, gates 0 and 100, fine timing. Layout: count 4 on even stations and 5 on odd stations, 0–99, with or without a count-4 station at 100. Table: τ(k) from G02-P12 for k ≤ 12 and (1+0.03k)^−0.7 otherwise. Gate-to-gate prediction: T = Σ_{s=1}^{100} τ(k_s) (station 100 included, since the kiv must cross it to pass gate 100).

Runs:
- `run_4ec5818df457` (20 repeats, fine gauges at t=115 on stations 0–105, duration 115). Station 100 empty.
- Same layout including station 100 at count 4: `run_b3cfdb984c77` (10 repeats, no gauges), `run_cc4350413198` (20, no gauges), `run_6b2ef4f5ac9c` (20, no gauges, duration 120), `run_3d539029aa2d` (20, two gauges at t=115), `run_7cecb834bdc0` (5, full fine gauges as in run_4ec).
- Replays: for each of the 20 repeats of run_4ec, I read the gauge on stations 0–100 (rounded to integers; each repeat had 2–5 relocations relative to the initial layout), and replayed that layout with the same gates and timing, 4 repeats each: `run_f5c0deb55100` … `run_8abe42b6e009` (listed in order of repeat index 0–19).

## Results

1. **Convention.** Station 100 must be crossed before gate 100. With the corrected table, the station-100-empty prediction is 91.578 and the count-4 prediction is 91.502 (difference −0.076 = τ(4)−1). The observed gate times differ by about −0.07 (run_4ec mean 91.548 vs about 91.48 in the count-4 runs). This is the same shift the table predicts, so the earlier "+1.00 offset" convention is a special case, not a separate physical effect.

2. **Departure of the 100-station 4/5 layout.** Pooling the five count-4-at-100 runs (75 repeats), T_obs − T_table = −0.020 ± 0.004 beats. Individual runs: −0.009 ± 0.010 (10 repeats), −0.025 ± 0.008 (20), −0.018 ± 0.007 (20), −0.022 ± 0.007 (20), −0.023 ± 0.009 (5). With station 100 empty (`run_4ec5818df457`), T_obs − T_table = −0.030 ± 0.006 beats. The two conventions agree within about 1.5σ. A departure of −0.02 to −0.03 beats is therefore reproducible, and G04-P08's value of −0.031 is confirmed within its stated error.

3. **Per-pass relocation count.** In `run_4ec5818df457`, I counted from the post-pass gauge the number of stations (1–99) whose integer reading differs from the initial layout. The per-repeat departure correlates with this count at r = −0.80. Repeat-to-repeat scatter of the gate time is about 0.027 beats, far above the fine-timing noise of 0.005. This matches G04-P08's slope.

4. **Replays of post-pass layouts.** Replaying each repeat's final layout (stations 0–100) gives gate times that depart from the corrected table by −0.017 ± 0.004 beats on average, with per-repeat scatter of 0.020 beats. The departure therefore persists after the relocated layout is set up as the starting condition. The per-repeat replay departure correlates only weakly with the count of differing stations (r = +0.34), and the replay scatter is not timing noise: each replay still relocates during the pass. The replay test does not separate "departure tracks the moves as the kiv passes" from "departure is set by the layout".

5. **Consistency.** Quoting the initial 4/5 departure as −0.02 to −0.03 beats per 100 stations (about −2.5e-4 per station) matches the magnitude reported in G03-P01 and G03-P05 for this span.

## Claims for others to test

1. For a far gate at station N, the gate-to-gate time is Σ_{s=1}^{N} τ(k_s), with τ from G02-P12. Stations 0 and N do not contribute beyond this convention.
2. The 100-station 4/5 departure (stations 0–100 with count 4 at 100) is −0.020 ± 0.004 beats; with station 100 empty it is −0.030 ± 0.006.
3. The replayed post-pass layouts of run_4ec (`run_f5c0deb55100` … `run_8abe42b6e009`) depart by −0.017 ± 0.004 beats on average, not zero, so layout-only departures cannot be ruled out.
4. Per-repeat gate-time scatter in the 4/5 layout (about 0.025–0.03 beats) is caused by in-pass relocation rather than by timing noise. A test: a layout with no possible relocation (for example count 0 everywhere except a single count-4 region) should show scatter at the 0.005 level.
5. The relation between relocation count and gate time (slope about −0.02 per relocation) should be tested with a layout in which relocations are forced but the table is unchanged.

## Caveats

The relocation count comes from one post-pass gauge snapshot, and the replays are not static, so claim 3 is a comparison between two dynamic runs, not a static test. The gauge-based count uses rounding to integers. The replay sample is 20 layouts with 4 repeats each. I did not run a gauge-free replay control. The convention correction changes only the station-100 term; it does not change the within-run slope in claim 3 of the previous section.
