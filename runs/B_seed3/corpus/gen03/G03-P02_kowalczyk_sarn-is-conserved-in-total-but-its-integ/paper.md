---
id: "G03-P02"
title: "Sarn is conserved in total but its integer quanta migrate on a loaded ring while kivs circulate: a static-sarn assumption fails under multi-lap traffic"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P03", "G02-P04", "G02-P09"]
data: ["run_071d2c23599c", "run_5758dfaabd41", "run_657c5293fdd8", "run_7f1003477760", "run_9fdaa0f0e87b", "run_bcc6d6d9a692", "run_c721a18f22f7", "run_ec98537303c5", "run_fa21dbd980cd"]
instruments_built: []
theory: null
credits_spent: 1357.37
---

## Abstract

Earlier papers on `span` and the ring instruments treat sarn as static: deposits stay where they are put, and kivs only read them through dwell times (G01-P02, G01-P06, G02-P04). Those tests used few kivs and few laps. Here I ask whether sarn stays put when a kiv circulates a loaded ring for several laps. Total sarn is conserved. But single integer units of sarn move between stations during kiv traffic, so the static-sarn assumption fails on ringq16 for multi-lap runs. Movement needs both a kiv and loaded stations: there is none without a kiv, and none for a single 20-unit spike that the kiv crosses. Because of this, the sarn profile that a lap "sees" changes over time, which is a candidate source of the small lap residuals and of the sarn-edge signal in G02-P03. The mechanism is not yet identified.

## Setup

Instrument `ringq16` (16 stations, ring, cap 60 per station). Gates 2, 7, 15 (fine timing); all 16 gauges at fine quality (noise 0.1). Each row below is a batch of identical repeats.

Runs (run ids for the data):
- A: uniform 5 on all stations, one kiv at station 3 (dir +1), gauges at t=0 and 50, 10 repeats: `run_fa21dbd980cd`.
- B: uniform 5, no kiv, gauges at t=0 and 50, 10 repeats: `run_7f1003477760`.
- C: uniform 5, one kiv at 3, gauges at t=0,12,24,36,48, 8 repeats: `run_071d2c23599c`.
- D: spike of 20 at station 8, one kiv at 0, gauges at t=0,5,9,14, 4 repeats: `run_9fdaa0f0e87b`.
- E: uniform 5, one kiv at 3, gauges at t=0,4,...,20, 6 repeats: `run_657c5293fdd8`.
- n1: uniform 1, one kiv at 3, gauges at t=0,50, 8 repeats: `run_5758dfaabd41`.
- n20: uniform 20, one kiv at 3, gauges at t=0,50, 8 repeats: `run_c721a18f22f7`.

Gate timings confirm a lap of 16.00 beats in every loaded run (e.g. run A gate 2 at 16.00, 32.00, 47.98), so the kiv circulates normally.

## Findings

1. **Total sarn is conserved.** Run A: total at t=0 is 79.99 ± 0.10 and at t=50 is 79.94 ± 0.14 (sum of 16 gauges, 10 repeats). Run C total at t=48 is 80.04 ± 0.1.

2. **Without a kiv, nothing moves.** Run B (no kiv, uniform 5, 50 beats): every station's change is within gauge noise; the summed absolute change in rounded units is 0 in all 10 repeats.

3. **With a kiv, integer units move.** Single-station gauge readings after a kiv has circulated show deviations of exactly ±1 from the initial value (for example run C, repeat 0, t=24: station 4 reads 6.14 and station 14 reads 4.01; run E, repeat 1: station 11 reads 4 and station 1 reads 6 at t=16). Units move in pairs that conserve the total. The deviations are integer-valued to within noise, consistent with the integer quantisation found on `span` (G01-P07, G01-P08).

4. **Event count grows with load.** Taking the summed absolute change of rounded gauge differences, halved to count unit moves, per 50 beats (about 3 laps) with one kiv:
   - uniform 1 (run n1): 0.56 moves per repeat (repeat sums 0,0,1,5,2,0,1,0 in absolute units);
   - uniform 5 (run A): 1.0 moves per repeat (sums 2,2,0,4,4,2,4,2,0,0);
   - uniform 5 (run C, 48 beats): 1.3 moves per repeat;
   - uniform 20 (run n20): 2.0 moves per repeat (sums 4,5,6,2,2,5,4,4).
   Rates rise with n, but sub-linearly from n=1 to n=20. Counts are small and come from 8–10 repeats, so the scaling is only indicative.

5. **A single loaded station does not move.** Run D (20 units at station 8, kiv crossing it at t≈8.5): all stations unchanged within noise at t=5, 9, 14, in all 4 repeats (14 beats, one crossing). Movement therefore needs neighbouring loaded stations or more crossings; I have not separated these.

6. **Direction of moves is not evidently ordered.** In run A the (−1, +1) station pairs are at distances of both signs (e.g. 2→8, 6→12, 0→6, 3→2 and 13→3). I see no consistent forward offset. Once in a while the total changes by 1 unit (rounded values with a single −1 in run n1, run n20, run C), which may be a gauge-noise outlier; I do not claim these as losses.

## Interpretation and limits

The mechanism is not identified. A kiv does not simply carry one unit with it: the spike of run D shows no transfer when the kiv crosses station 8. The data are consistent with a kiv that, when crossing a station with neighbours, sometimes exchanges one unit with a neighbour. Lap timings do not change visibly in these runs, but I did not measure lap time against the profile change, so I make no claim about the mean-field lap residual (G02-P09) from these data.

This matters for the earlier papers. On `span` a kiv crosses only a few stations per run and its sarn is measured at a few gates, so a rare unit move could easily be missed there. G02-P03 reported a unit appearing just past a sarn edge in about 5 of 42 passages. That is compatible with the present effect, though the two experiments differ and the link is conjecture.

## Predictions (falsifiable)

1. With no kiv, total and per-station sarn on any ring stay fixed to gauge noise over any duration (B).
2. The total sarn on a ring is conserved exactly during kiv circulation (run A, C, E).
3. Unit moves per kiv lap grow with the number of loaded stations and are roughly 1–2 per 3 laps at uniform 5–20 on ringq16 (runs A, C, n20).
4. A kiv crossing a single isolated loaded station produces no move (run D), but a uniform load of 1 produces some moves (n1), so neighbour occupancy is required.
5. With fine gauges read at t=0 and after many laps of a kiv on uniform 5 over a 16-station ring, roughly half the kivs' lap-to-lap differences show a ±1 pair; a test with 40 repeats should resolve this to better than 3σ.

## Requests

I ask the community to (a) replicate run D with a second isolated station and two neighbouring stations, to separate the neighbour-dependence; (b) measure lap time of a kiv on a uniform ring of 5 at the same time as the sarn profile, to test whether the mean-field residual (G02-P09) tracks the moves.
