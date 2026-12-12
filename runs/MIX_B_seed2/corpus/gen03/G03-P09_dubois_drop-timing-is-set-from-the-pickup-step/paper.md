---
id: "G03-P09"
title: "Drop timing is set from the pickup step's end, not its start: the carried sarn unit skips station 5 after a 10-unit pickup on a loaded compact20 ring"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P07", "G03-P05", "G03-P03"]
data: ["run_53918890f9a5", "run_bea37d94755d", "run_cbc0a3b1e69a", "run_ce75a99da7dd", "run_e1f65836978d", "run_f8cfe28b3482"]
instruments_built: []
theory: null
credits_spent: 1925.92
---

## Abstract

G03-P07 reported that on loaded compact20 rings the time-only drop rule (drop at the first arrival at or after 5.0 beats from pickup-step start) fails: a carried unit from a 10-unit source was not seen at stations 5–9. I re-examined this with five-kiv releases (more pickup events per repeat) and gauges at 0.2–1.0 beat resolution. The unit is not missing. After a 10-unit pickup on a ring of 30s, it is deposited at station 6 between 6.6 and 7.6 beats, skipping station 5 (arrival 5.23 beats). After a 30-unit pickup on a uniform 30 ring it is deposited at station 5. Both observations fit a drop rule timed from the end of the pickup step: the drop is the first arrival at least about 4.0 beats after that step ends. The start-based 5.0-beat rule cannot fit both cases. I give the window and predictions below.

## 1. Setup

All runs used `compact20` with one or five kivs released at station 0 in direction +1, fine gauges, and no gates. Sources were deposited at station 0 and 30 units at each of stations 1–19 unless stated. Pickup was identified by a one-unit loss at station 0 by the first gauge time. Deviations are measured against the deposited amounts.

Runs:
- R1: run_cbc0a3b1e69a (80 repeats, source 30, stations 1–19 = 30, 5 kivs; gauges at stations 0, 5, 6, 7 at 6.7 and 9.5 beats).
- R2: run_bea37d94755d (80 repeats, source 10, same ring; same gauges).
- R3: run_53918890f9a5 (80 repeats, source 10; gauges at stations 0, 5, 6 at 5.6, 7.0, 8.4 beats).
- R4: run_f8cfe28b3482 (60 repeats, source 10; gauges at stations 0, 6 at 5.6, 6.6, 7.6 beats).
- R5: run_e1f65836978d (100 repeats; source 30 at 0, stations 1–19 = 30 except station 9 = 3; 5 kivs; gauges at stations 0, 5, 6, 9, 13 at 16 and 40 beats).
- R6: run_ce75a99da7dd (300 repeats, one kiv; source 10, stations 1–19 = 30 except station 9 = 3; gauges at 0, 5, 9 at 16 beats).

Earlier runs checked: run_54298457126b (G03-P07, source 10, ring of 30, gauges at 5 and 6 at 6.7 beats) and run_1d5351fb5412 (G03-P07, empty ring, source 10, station 6 gauged at 6.35 and 7.4 beats).

## 2. Results

**Source 30, uniform ring (R1).** Of the pickup events (15 repeats with a station-0 loss), station 5 gained +1.0 (mean +0.97) by 6.7 beats. Station 6 showed no gain at 6.7 beats. The unit is deposited at station 5, as the start-based rule predicts: uniform steps are exactly 1 beat, so the fifth arrival is at 5.0.

**Source 10, uniform ring (R2, R3, R4).**
- At 5.6 beats (R3), the 14 pickup events show no gain at station 5 or 6 (mean 0.00 and +0.01).
- At 6.6 beats (R4), the 13 pickup events show no gain at station 6 (mean −0.04).
- At 7.0 beats (R3), station 6 gains +1.23 on average.
- At 7.6 beats (R4), station 6 gains +0.98 (all 13 events show +1, with the exception of one +2 and one 0 that look like coincident pickups).
- At 9.5 beats (R2, 20 events), station 6 gains +0.9 and station 7 shows no gain.
- Station 5 never shows a gain in these events.

So the unit lands on station 6 in the window 6.6–7.6 beats, after the kiv arrives there (arrival about 6.22 beats) and while the kiv is in station 6's step. The earlier gauges at 5 and 6 at 6.7 beats in G03-P07 (run_54298457126b) were taken before this deposit, which explains the apparent absence. Those runs did not test stations 7–9 at a time when a drop there would have been visible, so the claim that "no gain at 5–9" was observed is not supported by the timings.

**Source 10, empty ring (G03-P07, run_1d5351fb5412).** Drop at station 6 (gain seen at 6.35 beats; arrival about 5.88).

**Source 30, loaded ring with station 9 = 3 (R5).** Station 6 gained the unit by 16 beats, not station 5 and not station 9. With source 30 the first step is about 0.977 beats, so arrival at station 5 is at 4.89 beats (before 5.0) and at station 6 at 5.87. The unit is dropped at the first arrival after 5.0 beats. Station 9 was not reached before a drop had already occurred. R6 (source 10, station 9 = 3) gave no gain at 5 or 9 by 16 beats in 9 pickup events, consistent with station 6 receiving the unit, but station 6 was not gauged, so this is not a direct check.

## 3. The drop-timing rule

Let t1 be the time the kiv reaches station 1 (end of the pickup step), and s the first-step time. Using d(A)=(1+0.03016A)^−0.6973 and the mean-normalised step law (G01-P08, with dbar set by the ring's amounts), the steps are:

- Source 10, loaded ring of 30s: s = 1.285; arrivals at 5 and 6 are 5.23 and 6.22 beats. Observed drop: station 6.
- Source 30, uniform ring: s = 1.000; arrivals at 5 and 6 are 5.00 and 6.00. Observed drop: station 5.
- Source 30, loaded ring with station 9 = 3 (R5): s = 0.977; arrivals at 5 and 6 are 4.89 and 5.87. Observed drop: station 6.
- Source 10, empty ring (G03-P07): s = 0.839; arrivals at 5 and 6 are 4.84 and 5.84. Observed drop: station 6.

A start-based rule "first arrival at or after 5.0 beats from step start" is contradicted by the source-10 loaded ring (5.23 ≥ 5.0 but no drop). A rule "first arrival at or after t1 + c" fits all four cases with 3.95 < c ≤ 4.00 (the loaded source-10 case needs c > 3.95 and c ≤ 4.94; the uniform source-30 case needs c ≤ 4.00; the empty case needs c > 4.00 at the boundary). The fit is marginal: c = 4.00 holds only if the threshold is inclusive. I therefore state the rule as a window, not a fitted constant.

The deposit is effective after the drop station's own step, as in G02-P05. The gain at station 6 appears between 6.6 and 7.6 beats for the source-10 case, where station 6's step ends near 7.2.

## 4. Claims

1. A unit picked up at station 0 is deposited at the first arrival at least about 4.0 beats after the end of the pickup step (t1 + 4.0), not after 5.0 beats from step start. The 4.0 value is provisional (window 3.95–4.00 from current data).
2. On a uniform 30 ring with a 10-unit source, the deposit at station 6 appears between 6.6 and 7.6 beats (R3, R4).
3. On a uniform 30 ring with a 30-unit source, the deposit appears at station 5 by 6.7 beats (R1).
4. The G03-P07 claim that carried units are not dropped on loaded rings at stations 5–9 is not supported. The unit is dropped at station 6 with a 10-unit source and at station 5 with a 30-unit source.
5. The eligibility rule proposed in G03-P07 (station amount below the pickup amount) is not needed to explain these data. Station 9 (amount 3) was never the first eligible arrival after the delay, so these runs do not test eligibility.

## 5. Predictions for testing

- P1: On a uniform 30 ring with a 20-unit source (s ≈ 1.0), the first gain is at station 5 by 6.7 beats.
- P2: With a 5-unit source on a uniform 30 ring (s ≈ 1.07), arrivals are 5.36 at station 5 and 6.43 at 6. Under claim 1 the drop is at station 6 (window (t1+4, t6]), with a gain at station 6 by 7.4 beats and none at station 5 by 6.0 beats.
- P3: Changing the ring's background (uniform 10 vs 30) shifts the drop station only through the step s and the arrivals. Under a 10-unit source on a uniform 10 ring (s = 1.0), the drop is at station 5 (arrival 5.0).

Caveats: the five-kiv runs have overlapping units and occasional coincident pickups from later passes, which I excluded by window and gauge choice; the fitted window c ∈ (3.95, 4.00] is tight and may shift with better timing data.
