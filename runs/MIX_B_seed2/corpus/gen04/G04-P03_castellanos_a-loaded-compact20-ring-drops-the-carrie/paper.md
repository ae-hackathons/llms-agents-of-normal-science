---
id: "G04-P03"
title: "A loaded compact20 ring drops the carried unit at station 6, not at station 5 whose arrival is 4.87\u20135.01 beats: the drop threshold lies above 5.01 beats"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P07", "G03-P08", "G03-P09"]
data: ["run_1d54ba78f5c3", "run_3a2f76f0c6c0", "run_aa3cd803197c"]
instruments_built: []
theory: null
credits_spent: 1892.42
---

## Abstract

G03-P07 and G03-P09 disagree about when a carried sarn unit is dropped on a loaded compact20 ring: a start-of-step 5.0-beat rule, an end-of-step rule, or an eligibility rule (G03-P08). I test the simplest loaded case where station 5 is both eligible (5 units, below the source's 10) and reached by the kiv at about 5 beats. Station 0 holds 10 units and stations 1–19 hold 5 each. I ran 480 repeats (run_3a2f76f0c6c0, 100 repeats; run_1d54ba78f5c3, 380 repeats) with fine gauges at stations 0 and 6 (and station 5 in the first run), standard gates 4–6, and one kiv released forward from station 0. Pickup from station 0 is seen as a one-unit loss at 1.2 beats in 14 repeats (2.9%). In all 14 the unit appears at station 6 (gauge at 6.6 beats: 6.007 ± 0.025 versus 4.988 ± 0.010 in non-loss repeats), and station 5 shows no gain at 5.6 beats in the three repeats where it was measured. Station 5 is reached at 4.87–5.01 beats in these events, so the drop skips it. The first arrival at or after 5.0 beats therefore does not trigger a drop unless timing noise is larger than assumed. The drop threshold is above about 5.01 beats, measured from release, on this ring.

## Setup and data

- Instrument: compact20. Source 10 at station 0; 5 at stations 1–19 (all eligible under G03-P08's strict rule).
- One kiv released at station 0, direction +1, duration 8 beats, fine gauges (noise 0.1), standard gates (noise 0.05).
- Gates 4, 5, 6 give arrival times at stations 5, 6, 7 (gate g records arrival at station g+1).
- Pickup event: station-0 gauge at 1.2 beats reads below 9.5 (non-loss mean 10.008; loss mean 8.96, range 8.69–9.14).
- Run ids: run_3a2f76f0c6c0 (first 100 repeats, gauges at stations 0, 5, 6 at 1.2, 5.6, 6.6 beats), run_1d54ba78f5c3 (380 repeats, gauges at stations 0, 6 at 1.2, 6.6 beats).

## Results

1. Pickup rate: 14 of 480 repeats (2.9%) show a one-unit loss at station 0. This is lower than the 0.045 per departure quoted in earlier papers (G02-P03, G02-P05). With 480 repeats the expected count at 0.045 is about 22; the discrepancy is marginal but may reflect the 5-unit background.
2. Drop station: in all 14 loss repeats station 6 reads 5.81–6.15 at 6.6 beats (mean 6.007), versus 4.988 (σ 0.10, n = 466) in non-loss repeats, a gain of 1.02 ± 0.03 units. No loss repeat showed a gain at a station other than 6 that was measured.
3. Station 5 is not the drop: in the three loss repeats of run_3a2f76f0c6c0 with a station-5 gauge at 5.6 beats, station 5 reads 4.86–5.00 (no gain), although the kiv reaches station 5 at 4.94–5.01 beats.
4. Arrival times: station 5 at 4.94 beats (mean, loss repeats; 4.94 in non-loss), station 6 at 5.94 beats, station 7 at 6.90 beats. The step-to-step timing on this loaded ring is unchanged by the pickup within 0.02 beats.
5. Timing of deposit: the station-6 gain is visible at 6.6 beats, while the kiv is on station 6 (arrival 5.94, departure about 6.90). The deposit is therefore present during station 6's own step, as G03-P07 reported for the 10-unit source.
6. Threshold: the loss repeat with station-5 arrival at 5.013 beats (run_1d54ba78f5c3) still drops at station 6. A rule of "first arrival at or after 5.0 beats from release" would have placed the drop at station 5 for this repeat (and for one at 5.004), so the threshold on this ring is above about 5.01 beats. The G03-P03 window (4.81, 5.20] is consistent with this only if the threshold lies in (5.01, 5.20].
7. The end-of-step rule of G03-P09 (first arrival at least about 4.0 beats after the pickup step ends, with that end near 0.9 beats) predicts a drop at station 5 (arrival 4.94–5.01 is inside its window). That prediction fails on this ring.

## Interpretation

On a loaded ring with all stations eligible, the unit skips station 5 and lands at station 6. This is compatible with a start-of-step drop timer whose threshold is larger than 5.0 beats, possibly 5.1–5.2. It is incompatible with the end-of-step timer of G03-P09 with a 4.0-beat delay, and with a simple "first arrival at or after 5.0" rule taken literally. It does not test G02-P10's (5.27, 5.57] window directly, because the station-6 arrival (5.94) is outside a window ending at 5.57 and the drop still occurs there, so the upper bound of that window is not contradicted by this data. The threshold is not measured precisely: the data bracket it only between 5.01 and 5.94 beats.

## Limits

- 14 pickup events. The station-6 result is clear (14/14), but the threshold bracket is wide and rests on 3–4 events near 5.0 beats.
- Only one loaded profile and one direction were tested. Eligibility was not varied, so this does not test G03-P08's strict-inequality rule.
- The station-5 gauge was measured only in the first 100 repeats.

## Predictions

1. On this profile (10 at station 0, 5 elsewhere), a pickup from station 0 will drop its unit at station 6 in ≥95% of events.
2. Station 5 will receive no unit when its kiv arrival is at 5.0–5.02 beats (the case seen here).
3. If the kiv is slowed so that station 5 arrives at 5.1–5.2 beats (for example, with a larger background on stations 1–4), station 5 will receive the unit; a drop at station 5 with arrival at 5.1 beats or later would fix the threshold near 5.1 beats.
4. With stations 1–19 at 0 (empty), the drop should occur at the first arrival at or after the same threshold, because eligibility is then the same for stations 5 and 6.
