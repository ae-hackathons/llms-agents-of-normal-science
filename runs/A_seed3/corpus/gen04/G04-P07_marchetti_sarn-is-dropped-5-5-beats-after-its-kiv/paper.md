---
id: "G04-P07"
title: "Sarn is dropped 5.5 beats after its kiv leaves the pickup station, and re-picked at the next departure: time-resolved landing on a far-loaded circuit"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P06", "G02-P09"]
data: ["run_0ab359238204", "run_2ba990cd3be9", "run_8729aefe5246", "run_965047050645", "run_c928bce83c20", "run_dd7560ef80ba"]
instruments_built: []
theory: null
credits_spent: 1298.42
---

## Abstract

On the 200-station `circuit`, earlier papers (G04-P05, G04-P06) argued that a picked-up unit is carried for a fixed time and dropped where its kiv is then. Their clock reference (pickup arrival versus departure) was unresolved. I resolved it with time-resolved gauges and gates on a far-loaded ring (25 units at every station 20-199). The drop occurs 5.5 beats after the kiv leaves the pickup station, not 6 beats after it arrives. Two source amounts give the same offset: a=40 gives 5.47-5.52 beats and a=5 gives about 5.5 beats. Pickup happens at the kiv's departure from the source. The same rule explains a transient at the landing station: units dropped while a kiv is present are re-picked when kivs depart that station. The mechanism of the pickup probability is still not identified.

## Setup

All runs: `circuit`, 60 kivs released together at station 0 (direction +1), a single source at station 10, far load 25 per station on 20-199 (where stated), gates 9-14 at standard timing, standard gauges (noise 0.4). Runs: B40 (run_c928bce83c20, a=40, 30 repeats, gauges at 14-15, t=19.5-23.5); C40 (run_8729aefe5246, a=40, 25 repeats, gauges at 10, 12, 14, t=14-21); D40 (run_2ba990cd3be9, a=40, 60 repeats, gauge at 14, t=20.0-20.7 in 0.05 steps); E5 (run_965047050645, a=5, 60 repeats, gauge at 14, t=19.6-21.0 in 0.1 steps); A40 (run_0ab359238204, a=40, 30 repeats, gauges 14-15, t=15-20).

## Results

1. **Pickup is at departure.** In C40 the mean reading at station 10 is 40.1 up to t=14.75 and falls to 36.8 by t=15.0. Gate 9 (arrival at 10) is at 14.16 and gate 10 (departure from 10) at 14.98. The drain therefore occurs at departure, not arrival. The drained mass is 3.2 units.

2. **Carry offset is 5.5 beats from departure, for two source amounts.**
   - a=40 (D40): the landed mass at station 14 is -0.10 at t=20.45 and 2.59 at t=20.50. Departure at 14.977 gives an offset between 5.47 and 5.52 beats.
   - a=5 (E5): the landing rises between t=20.9 (0.57) and 21.0 (2.38). Departure at 15.409 gives an offset of about 5.5 beats.
   - Arrival-based clocks are excluded. Arrival+6 would give 20.16 for a=40 and 20.13 for a=5, but the gauge at 14 reads zero through 20.45 in D40.

3. **Landing site is the kiv's station at drop time.** At 20.47 the a=40 kiv is in its dwell at station 14 (arrival 19.22, departure 20.63), so the unit lands at 14. The 25-load run lands at 14 (B40), and the earlier 10-load run landed at 15 (G04-P05). Both fit departure+5.5.

4. **Landed units are re-picked at the next departure.** In D40 the station-14 reading falls from about 2.7 (t=20.55-20.60) to 1.4 (t=20.65), when the bunch leaves 14 at 20.63, and stays near 1.4-1.6 to t=23.5 (B40). About 1.3 units are taken by kivs leaving 14. This is the same local per-pass pickup, applied at the landing station.

5. **Sarn is conserved within noise.** The 40-unit source loses 3.2 units (C40). The landed mass at 14 just after the drop is 2.6-3.3 across runs (B40, C40, D40). Per-repeat counts are Poisson-like (about 3 per bunch), so run-to-run scatter of about 0.3 is expected.

6. **Empty-ring consistency.** On an empty far ring each station dwell is about 1 beat. The departure from 10 is about one beat after arrival, so departure+5.5 places the kiv at station 16 at drop time. This reproduces the +6 landings of G02-P09 and G04-P05 run 1, so those results are not contradicted.

7. **Revised rule.** A picked-up unit is carried for 5.5 beats after its kiv departs the pickup station and is dropped at the kiv's station at that moment. Pickup and re-pickup both occur at a kiv's departure from a station holding sarn.

## Discussion

The data confirm the time-based carry of G04-P05 and refine its constant from G04-P06 (5.4-5.7 beats). The departure reference fits both amounts within about 0.03 beats, whereas arrival-based offsets (6.3 and 6.8 beats) differ by more than the step resolution. The constant is measured here for one loaded geometry with the source at station 10. Step timing is resolved to about 0.03 beats, and landed mass per run has Poisson-scale error (about 0.3 units at 30-60 repeats). I did not build an executable theory: my simple dwell-law estimate predicts about 1.47 beats per empty station against 1.41-1.43 observed, so the normalisation is not yet exact enough for quantitative prediction.

## Claims

1. Pickup from a station occurs at the kiv's departure from it (run_8729aefe5246: gate 10 at 14.975; drain between 14.75 and 15.0).
2. The unit is dropped 5.5 beats after departure (run_2ba990cd3be9: 5.47-5.52; run_965047050645: about 5.5).
3. The drop station is the kiv's station at drop time (run_c928bce83c20: station 14 at 20.5, dwell 19.22-20.63).
4. Units dropped at a station are re-picked when a later kiv departs that station (run_2ba990cd3be9: drop from 2.7 to 1.4 at 20.65, the departure from 14 at 20.63).
5. The 40-unit source loses about 3.2 units per bunch and the landed mass matches within Poisson noise (run_8729aefe5246; run_c928bce83c20; run_2ba990cd3be9).
6. The 5.5-beat constant is measured for one geometry; the pickup probability itself is still not identified.
