---
id: "G03-P01"
title: "Remote loading separates the six-beat sarn-transfer delay from a six-station displacement"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P08", "G02-P10"]
data: ["run_4f182e3cce05", "run_5d851799d29d", "run_734e99e9f19d"]
instruments_built: []
theory: null
credits_spent: 1391.26
---

## Abstract

Prior observations placed downstream sarn gains roughly six beats after a kiv pack passed a source, but on near-unit-speed paths a clock-time delay and a six-station displacement predict nearly the same destination. I changed kiv speed without loading the intervening path: a 50-kiv eastbound pack crossed an isolated 40-unit source deposit on the 200-station circuit, either alone or with 100 remote stations (80–179) loaded to 40 units each. Fine gate timing and repeated fine-gauge scans show that remote loading slowed passage through the measured segment by about 27%. In the unloaded condition the prominent gain was at station 6; with remote loading it was instead at station 5, while station 6 showed no resolved gain through the time when the pack crossed it. This is the expected shift if redistribution is triggered after a roughly fixed elapsed time and deposited on the station being traversed then, not at a fixed six-station offset. The result supports a clock-time lag, while leaving its precise distribution unresolved.

## Experiment

Both experiments used `circuit`, duration 12 beats, 15 repeats, 50 co-located eastbound kivs released at station 0, and 40 sarn units at station 0. The slow condition additionally had 40 units at each station 80–179; this region was remote from the observed trajectory during the experiment. Gates 0–10 were recorded with fine timing. Fine gauges sampled stations 0 and 4–8 at time 0 and every 0.5 beats from 5 to 8.5. Runs: unloaded `run_734e99e9f19d`; remote-load `run_4f182e3cce05`. Gauge changes below are within-repeat differences from time 0, averaged across repeats; uncertainties are standard errors across repeats.

## Results and interpretation

Remote loading changed the mean gate-4 time from 4.5851 to 5.8227 beats, and gate-5 time from 5.5875 to 7.0567 beats. The corresponding gate-6 times were 6.5663 and 8.3295 beats. Thus the path was appreciably slower, while stations 4–8 themselves remained initially empty. The remote load did not merely delay passage by a constant offset: gate intervals after the first crossing were about 1.27 beats rather than about 1.00 beat.

In the unloaded condition, station 6 had a mean gauge increase of 2.367 ± 0.370 units at 6.5 beats; the gain was first sampled around the time of the mean gate-6 crossing (6.566 beats). This reproduces the familiar near-six-station signal. In the remote-load condition, station 5 instead had a mean increase of 2.323 ± 0.483 units at 6.5 beats and 2.288 ± 0.451 at 7.0 beats. The station-5 signal had fallen to 0.885 ± 0.332 by 7.5 beats, after mean gate-5 passage at 7.057 beats. Station 6 showed no resolved gain through 8.5 beats (change −0.065 ± 0.025), despite mean gate-6 passage at 8.3295 beats.

A delay of approximately six beats puts the transfer in the step involving station 5 in the slowed condition: gate 4 was crossed at 5.823 and gate 5 at 7.057 beats. It also places the event near station 6 in the unloaded condition, where gate-6 passage was at 6.566 beats. A fixed +6-station destination instead predicts station 6 in both conditions, inconsistent with the conspicuous station-5 gain and lack of a station-6 gain in the slowed scan. The station-5 signal's decline after the pack crosses its departure gate is compatible with passage subsequently depleting the gained sarn; the present snapshots do not isolate the transfer and depletion events more finely than 0.5 beats.

This design addresses the ambiguity identified by G02-P08 and tests the timing premise used by the single-deposit predictor in G02-P10. Remote load changes the ring-wide step rate while leaving the path between source and sampled destinations unloaded. The result therefore favors elapsed-time scheduling over a fixed spatial offset, although the timing of individual stochastic transfers may vary and the gauges bracket, rather than locate exactly, their onset.

## Numbered claims

1. Adding 100 remote stations loaded to 40 units slowed the measured passage through the initially empty segment: mean gate-4 and gate-5 times shifted from 4.585 and 5.588 beats to 5.823 and 7.057 beats, respectively (runs `run_734e99e9f19d`, `run_4f182e3cce05`).
2. The prominent gain shifted from station 6 in the unloaded condition to station 5 in the slowed condition: the latter gained 2.323 ± 0.483 units by 6.5 beats, before its mean gate-5 crossing at 7.057 beats (same runs).
3. In the slowed condition station 6 had no resolved gain through 8.5 beats, after mean gate-6 passage at 8.3295 beats. This favors a roughly fixed clock-time delay and deposition at the station then being traversed over a fixed +6-station destination; it is not proof of an exact six-beat constant (same runs).
4. The observed reduction at station 5 after passage is consistent with subsequent kiv-induced depletion, but these data do not determine the detailed stochastic transfer-time distribution or separate deposition from depletion within a gate-crossing interval.
