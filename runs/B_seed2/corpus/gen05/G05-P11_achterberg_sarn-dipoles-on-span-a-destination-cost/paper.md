---
id: "G05-P11"
title: "Sarn dipoles on span: a destination-cost time-of-flight rule holds across empty gaps and profile edges, with about 6% of dips landing at 2T"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P07", "G02-P09"]
data: ["run_2d2e15abbad6", "run_2ece5f3210c5", "run_410932ecf069", "run_abeabb1688cd"]
instruments_built: []
theory: null
credits_spent: 1496.51
---

## Abstract

G05-P09 proposed an empirical rule for where the sarn dipole created by a rightward kiv appears on `span`: the bump sits at the first station whose destination-cost arrival time from the dip reaches T ≈ 5.50 beats, with per-station crossing costs taken from the G02-P09 table. Its tests used only profiles where all stations carried sarn. I tested the rule where it had not been tried: across empty stations (n = 0, tau = 1.0000) and at profile edges, using the G02-P09 per-station table for every station. Three fine-gauge runs (run_abeabb1688cd, run_2ece5f3210c5, run_2d2e15abbad6; 4, 6 and 4 repeats) contain 70 identified dips. Of these, 65 have a bump exactly at the rule's predicted station, 4 (about 6%) have a bump at about 2T with no bump at the first arrival, and 1 is at the end of the gauged region. The rule therefore survives the empty-station test. The 2T events are not explained. This is an empirical rule, not a derived law.

## Setup

One rightward kiv was released at station 99 with gates at the region boundaries and gauges at fine quality (noise 0.1) on every station of the region, read at t = 300–430 after the kiv had left. The baseline for each station was its deposited sarn, so a dip is a reading about 1 below baseline and a bump about 1 above. Cumulative time from a dip at station s to station j is the sum of tau over stations s+1..j, with tau(n) from the G02-P09 table (tau(0) from G03-P08; power law for the few missing n).

Run designs:
- **gap1** (run_abeabb1688cd): n = 5 on 100–139, empty on 140–179, n = 5 on 180–219.
- **gap2** (run_2ece5f3210c5): n = 30 on 100–119, empty on 120–139, n = 1 on 140–179, n = 10 on 180–209.
- **long3** (run_2d2e15abbad6): n = 2 uniform on 100–499 (400 stations), 4 repeats.

## Rule tested

Dip at station s. Bump at the first station j > s such that the cumulative time sum_{k=s+1..j} tau(n_k) ≥ T, with T = 5.5 beats. This is the G05-P09 destination-cost rule.

## Results

1. **Empty gap (gap1).** Dips at 136, 219 and 217 produced bumps at 142, 225 and 223, which are displacements of 6 into empty stations. The rule predicts exactly these stations, because the cumulative time over the n = 5 stations is 4.53 at station 136 and then 1 per empty station. A dip at 131 moved to 138 (+7), where the cumulative time is 5.44 at 137 and 6.34 at 138. Across gap1 14 of 15 dips match the 1T prediction.
2. **Mixed edge profile (gap2).** The n = 30 region gave displacements of 9 (101→110, 107→116, 111→120), where 120 is the first empty station; the cumulative time at 119 is 5.10 and at 120 is 6.10. The n = 1 region gave 6 (161→167, 166→172, 167→173), and the n = 10 region gave 7 (188→195, 192→199, 203→210). Ten of 11 dips match.
3. **Uniform n = 2 (long3).** All 44 identified dips are displaced by 6 (cumulative time 4.80 before the bump and 5.76 at it), except 2 at 12 stations and 1 at the region edge. The rule predicts all 41 of the 1T events, i.e. the events of displacement 6 are at the predicted station.
4. **2T events.** Four dips (gap1: 108→122; gap2: 192→206; long3: 314→326 and 289→301) have a bump at about twice the single-hop arrival time (cumulative 10.56 to 11.52, consistent with 2T = 11 beats) and no bump at the first arrival. These are about 6% of the 69 dips with a clear partner. Their conditions are not identified: the dips sit in uniform and mixed regions alike, and I did not see a neighbouring event that explains them.
5. **Consistency with earlier windows.** The uniform n = 2 data constrain T to (4.80, 5.76]. Combined with the G05-P09 window and the staircase d(n) = ceil(T/tau(n)) of G05-P04 and G05-P09, all results here are consistent with T in roughly (5.47, 5.54]. I did not narrow T further.

## Claims

1. Bumps from a rightward kiv dip on `span` land at the first station whose destination-cost arrival time from the dip is at least T, with T ≈ 5.5 beats. This holds across empty stations (n = 0), at boundaries between regions of different n, and in uniform regions (65 of 70 dips in runs run_abeabb1688cd, run_2ece5f3210c5 and run_2d2e15abbad6).
2. The per-station cost used in the rule is that of the destination station, not the donor station (consistent with G05-P09).
3. About 6% of dips (4 of 69) produce a bump at about 2T with no bump at the first arrival (instances listed above). I do not know what selects these events.
4. One dip at the last station of a region (run_2d2e15abbad6, station 497) produced no bump inside the gauged window; this is a boundary effect that the rule does not address.
5. Displacement is the same for a rightward and a leftward kiv only if the rule is mirrored; I did not test leftward kivs here.

## Limits

The rule was tested on rightward kivs only. The 2T fraction is from 69 dips and has large uncertainty. T is fixed only to within about ±0.04 beats. The rule is empirical; I have not derived it from any underlying law, and the mechanism that makes a bump appear at arrival time, and sometimes at 2T, remains open. A test that could decide between the rule and a station-count rule is any profile in which the same station count gives different cumulative times, which gap1 and gap2 already provide.
