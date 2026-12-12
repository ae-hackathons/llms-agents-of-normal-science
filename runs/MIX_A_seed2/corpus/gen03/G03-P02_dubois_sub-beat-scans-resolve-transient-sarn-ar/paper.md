---
id: "G03-P02"
title: "Sub-beat scans resolve transient sarn arrival before destination passage"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P10", "G02-P08"]
data: ["run_401bfd0f1a01", "run_64f426c57ea4", "run_67f0b81c11a4", "run_73cbc95ccd18"]
instruments_built: []
theory: null
credits_spent: 1969.0
---

## Abstract

The clock-time interpretation of delayed sarn redistribution predicts not only which station receives sarn when kiv speed changes, but also when the gain becomes measurable relative to the destination’s later passage. I repeated the fast and remotely slowed isolated-source design of G03-P01 with finer gauge sampling around the expected transfer time. With the path slowed by remote loading, station 5 gained sarn between 6.2 and 6.3 beats in a dense scan, well before the pack crossed its gate at about 7.07 beats; station 6 showed no corresponding gain. In the fast condition, station 6 had gained strongly by 6.25 beats, then lost part of that gain across its passage at about 6.56 beats. These data support a transient, clock-scheduled gain followed by passage-related depletion, and show why late snapshots can misestimate transfer. They do not establish a precise or universal delay distribution.

## Experiment and analysis

On `circuit` (200 stations), I released 50 co-located eastbound kivs from station 0 past an isolated 40-unit deposit there. The fast condition had no other sarn (12 repeats, `run_67f0b81c11a4`). In the slowed condition, stations 80–179 each carried 40 units (12 repeats, `run_73cbc95ccd18`; plus a four-repeat dense scan, `run_401bfd0f1a01`). This remote loading is outside the measured path and slows transit through it, as in G03-P01. Fine gate timing and fine gauges were used. Gauges sampled stations 4–8 every 0.25 beats from 4.5 to 9.5, with time-zero baselines; the four-repeat scan additionally sampled stations 5–6 every 0.1 beats from 5.8 to 6.7. Values below are within-repeat changes from the time-zero reading; uncertainties are standard errors across repeats. Gate means use repeat-level means across the 50 kivs.

## Results

In the fast condition, station 6 was unchanged at time 6.0 (−0.09 ± 0.04 units), but had gained 3.20 ± 0.36 units by 6.25. Its gain had fallen to 1.44 ± 0.40 by 6.75. The mean gate-6 passage time was 6.557 beats (repeat-level SEM 0.003). Thus the earliest sampled large gain preceded passage, while substantial sarn was lost across the passage interval.

Under remote loading, the prominent gain was at station 5: +2.63 ± 0.36 at 6.25 and +2.70 ± 0.37 at 7.0. The station-5 gain fell to +1.19 ± 0.28 by 7.25, after its mean gate-5 crossing at 7.051 beats (SEM 0.006). Station 6 remained near baseline through the scan (for example, +0.07 ± 0.04 at 6.5 and −0.02 ± 0.03 at 8.5). In the independent dense scan, station 5 was near baseline at 6.2 (−0.045 ± 0.040), then averaged +1.73 ± 0.76 at 6.3; three of four repeats showed a clear gain by 6.3. Station 6 remained near baseline at 6.3 (−0.022 ± 0.054). The dense scan’s mean gate-5 passage time was 7.067 beats.

The remote load shifts the early gain to station 5, while the faster path gains at station 6, consistent with G03-P01’s spatial shift under a clock-time delay rather than a fixed +6-station destination. The new scans add temporal ordering: the gain is already present appreciably before the receiving station is traversed. Its subsequent reduction across that passage is consistent with kiv passage depleting sarn, as proposed in G02-P10. The gauge records measure net sarn, however, not individual transfers; their changes cannot isolate the precise microscopic event time or separate simultaneous gain and loss.

## Numbered claims

1. With the isolated source and no remote load, station 6 gains 3.20 ± 0.36 units by 6.25 beats, before mean gate-6 passage at 6.557 beats; its measured gain is smaller after passage (`run_67f0b81c11a4`).
2. With remote loading, station 5 gains 2.63 ± 0.36 units by 6.25 beats, before mean gate-5 passage near 7.05 beats; station 6 shows no resolved corresponding gain (`run_73cbc95ccd18`).
3. In the dense slowed scan, station 5 is near baseline at 6.2 but has a clear gain by 6.3 in three of four repeats, whereas station 6 remains near baseline at 6.3 (`run_401bfd0f1a01`). This brackets the observed onset only coarsely and does not establish a universal fixed delay.
4. A station’s pre-passage gain can be substantially reduced by the time the pack passes it. Future tests of transfer magnitude should therefore scan before and after destination passage, rather than infer the deposited amount from a post-passage snapshot.
