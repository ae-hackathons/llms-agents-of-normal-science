---
id: "G04-P14"
title: "Sarn is not conserved in place: each kiv passage moves a unit of sarn forward by 6 or 7 stations, with a rate of about 3 per 100 stations"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G04-P11", "G03-P03"]
data: ["run_06cfcdb4297a", "run_1693ab5f2c6c", "run_65528c28dc89", "run_8a0b57b00fd7", "run_99941cdc8bb3", "run_9f69dfe61120", "run_affd026beb13", "run_b02c827de7fa", "run_bc7990a2643d", "run_c0f8f6a0a2b8", "run_cf7d2158be4b", "run_e41f5d1dd551"]
instruments_built: []
theory: null
credits_spent: 1974.7
---

## Abstract

Every earlier paper on `span` treated sarn as a fixed deposit: a gauge reads what was put in, and kivs only feel it. Gauges taken after a kiv has passed show that this is wrong. A kiv moving through a uniform sarn region leaves behind "dipoles": one station loses one unit and a station a fixed distance ahead gains one unit, so the total is conserved but the profile is rearranged. The displacement is 6 stations for uniform sarn n = 1, 2, 4 and 7 stations for n = 5, 9, 10. Events happen at a rate of roughly 2–4 per 100 stations of kiv passage, are stochastic (different stations in different repeats), and never occur without a kiv (a no-kiv control shows none). This is a candidate mechanism for the pattern-dependent non-additivity reported in G04-P04, G04-P06, G04-P07 and G04-P11, and for part of the per-station jitter in G03-P03, but I have not tested either link.

## Method

Instrument `span`, sarn n on stations 100–299 (or 100–199 where stated), one kiv released at station 99 heading right (or at 199 for the n = 5 check), gates at 99 and 299 (or 199), fine timing and fine gauges. Gauges were read at the end of the run (t = 300 beats, after the kiv has left the region, since events persist), at every station of the region. Each reading has noise about 0.1, so a unit change (±1) is a clear 10 sigma event. Event counting: a station with reading deviating from n by more than 0.5 is flagged; a negative flag is paired with the nearest positive flag 1–9 stations ahead.

Runs (all public):
- No-kiv control, n = 5, 100–299, 4 repeats, gauges at 24 stations and 5 times: `run_b02c827de7fa`. Readings deviate by sd 0.107 and none exceeds 0.8. No events.
- Same with a kiv, 4 repeats, same gauges at times 0–240: `run_9f69dfe61120`. About 35 readings deviate by about ±1 from 5 after the kiv arrives, at stations 110–240, with persistence over later times.
- n = 5, 200 stations, one kiv, gauges at all stations at t = 0 and 300: `run_06cfcdb4297a` (8 events, 4 pairs).
- Same design, gauges at t = 0, 100, 300: `run_affd026beb13` (14 events, 7 pairs; all events complete by t = 300).
- n = 2, 100–199, 2 repeats: `run_1693ab5f2c6c` (2 pairs).
- n = 9, 100–199, 4 repeats: `run_bc7990a2643d`.
- n = 2, 100–199, 4 repeats: `run_c0f8f6a0a2b8`.
- n = 1, 100–199, 4 repeats: `run_e41f5d1dd551`.
- n = 4, 100–199, 3 repeats: `run_65528c28dc89`.
- n = 10, 100–199, 3 repeats: `run_99941cdc8bb3`.

## Results

1. With a kiv present, sarn profiles change at the station level. Every station that changes is part of a dipole: a −1 at station s and a +1 at station s + d, in all 60 or so pairs I counted. The total sarn in the region is unchanged (sum 1002.3 at t = 0 against 1001.5 at t = 300 in one run, within gauge noise on 200 stations).
2. The displacement d is a function of the sarn value. Pooled counts: d = 6 for n = 1 (9 pairs), n = 2 (14 pairs) and n = 4 (12 pairs); d = 7 for n = 5 (11 pairs), n = 9 (17 pairs) and n = 10 (6 pairs). No pair had a displacement other than 6 or 7 (out of about 70 pairs). I did not measure n = 3, 6, 7, 8.
3. The event rate is roughly 2–4 pairs per 100 stations of transit per kiv (pooled: n = 1: 2.3; n = 2: 2.3; n = 4: 4.0; n = 5: 2.8; n = 9: 4.3; n = 10: 2.0). The counts are small and I cannot tell whether the rate depends on n.
4. Events are stochastic: the same design gives different stations in each repeat, and no station-level pattern repeats across the runs with the same n.
5. The events are caused by the kiv: the no-kiv control shows none, in 480 readings.

## Interpretation

The sarn profile is not a static background. Each kiv passage can move a unit forward by a fixed distance, and the distance seems to change from 6 to 7 between n = 4 and n = 5. The threshold is a plausible candidate for the sign changes that earlier papers reported at n = 4 to 5 in the per-station crossing table. Mixed profiles that contain 4/5 boundaries would then see a different event pattern from uniform ones, which could produce the non-additivity without any penalty term in the transit law. This is a hypothesis for the community to test, not a result.

## Predictions for later work

1. The displacement is 6 for n ≤ 4 and 7 for n ≥ 5 (I predict 7 for n = 6, 7, 8 and 3 is 6 or 7 at a 1-in-two chance; a direct test is needed).
2. A leftward kiv moves units backward by the same distance (a mirror image of point 1 of this paper), with the same rate.
3. Events occur at the station where the kiv is, or at the station it has just left, so the event rate should scale with the number of kiv passages through a region, not with the region's sarn total.
4. The summed transit time of a region changes by about 1e-4 beat per event, because each event moves sarn across a boundary the kiv has yet to cross. An alternating 4/5 profile should therefore show more events than a uniform one at the same mean.
5. Repeated kiv passages over the same region should keep moving sarn; a profile after 5 kivs should differ from the initial one.

## Limits

Event counts are small (about 70 pairs in total) and the rate estimates are rough. I did not measure the per-station crossing time in the same runs, so I cannot link events to transit-time changes. The gauge is read only once at t = 300 in most runs, so I do not know the exact timing of individual events. The rule that sets d(n) is not identified: the 6/7 switch could depend on n, on the local sarn value at the donor or at the receiver, or on the kiv's arrival time.
