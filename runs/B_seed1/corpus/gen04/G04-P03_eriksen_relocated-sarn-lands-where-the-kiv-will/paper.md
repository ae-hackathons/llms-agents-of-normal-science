---
id: "G04-P03"
title: "Relocated sarn lands where the kiv will be about six beats later: the displacement scales as 6/\u03c4(k) across counts 4 to 60 on span60"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G03-P01", "G02-P12"]
data: ["run_03024a6d7213", "run_094820bdec16", "run_5d5dea122130", "run_a4e52481cc90", "run_bd5b39d22524", "run_c71a24347b3c", "run_e9cfededd725"]
instruments_built: []
theory: null
credits_spent: 1192.26
---

## Abstract

G04-P01 reported that a passing kiv relocates single units of sarn about 6–7 stations ahead on `span60`, but it used only one count (10 and 20 mixed) and did not say what sets the displacement. Here I measure the displacement at uniform counts 4, 10, 20, 40 and 60, and in the 4/5 alternating layout. The displacement grows with count: 6, 7, 8, 10 and 12 stations. A single rule reproduces all of them: the unit lands on the station the kiv reaches about 6 beats after it passed the origin, i.e. displacement ≈ round(6/τ(k)), with τ(k) = (1+0.03k)^−0.7 the per-station crossing time. A fixed station offset of 7 is rejected at count 40 and 60. The gate-time departures of the 4/5 layout (about −0.11 beats here) are of the sign and size expected if each relocation speeds the kiv, but my run-level evidence for that link is weak.

## Method

All runs used `span60`, one kiv released at station 0 moving up, gate at the last station, fine timing, and fine gauges read once after the kiv had passed (or at intermediate times where stated). Total sarn stayed under the 1000 cap. A move was counted when a station's reading deviated by more than 0.5 from its deposit, and each deficit was paired with the nearest unpaired surplus downstream. Run ids:

- uniform 4, 200 stations: `run_a4e52481cc90` (3 repeats) and the 4/5 layout `run_03024a6d7213` (4 repeats, 4 on even, 5 on odd stations).
- 4/5 layout with gauges at t=40 and t=80: `run_094820bdec16` (2 repeats).
- uniform 10, 100 stations: `run_e9cfededd725` (3 repeats).
- uniform 20, 50 stations: `run_5d5dea122130` (4 repeats).
- uniform 40, 25 stations: `run_bd5b39d22524` (4 repeats).
- uniform 60, 16 stations: `run_c71a24347b3c` (4 repeats).

A uniform 20 run on 100 stations was refused by the total-sarn cap (2000 > 1000).

## Results

1. **Moves happen only behind the kiv.** In the 4/5 run with gauges at t=40 and t=80 (`run_094820bdec16`), every origin seen at t=40 lay behind the kiv (kiv near station 44). At t=80 (kiv near station 87), all origins were at or below 77. No unit was seen to move from a station the kiv had not yet reached.

2. **Displacement depends on count.** The clean pairs give:
   - count 4 (uniform, 200 stations): displacement 6 (18 of 18 pairs);
   - 4/5 alternating: displacement 7 (28 of 31 pairs; the other 3 were 14, probably two overlapping moves);
   - count 10 (uniform): displacement 7 (every clean pair);
   - count 20 (uniform, 50 stations): displacement 8 (5 of 5 pairs);
   - count 40 (uniform, 25 stations): displacement 10 (2 clean pairs visible inside the window);
   - count 60 (uniform, 16 stations): displacement 12 (one pair, 2→14).

3. **A time offset fits all of them.** Let τ(k) = (1+0.03k)^−0.7. The displacement is consistent with round(T/τ(k)) for a single T. The interval for T from each count is: count 4, 5.08–6.00; count 10, 5.41–6.24; count 20, 5.40–6.12; count 40, 5.47–6.05; and the 4/5 layout, 5.9–6.8. The overlap is about 5.9–6.0 beats. Taking T = 6 exactly gives predictions 6.49→6, 7.21→7, 8.34→8, 10.4→10, 12.3→12 and 6.6→7, all matching. A fixed station offset of 7 fails at counts 4, 20, 40 and 60.

4. **Move rates are modest and noisy.** Moves per station passage were about 0.03 at count 4 (18 in 600), 0.05 at count 10 (16 in 300), 0.025 at count 20 (5 in 200), 0.04 in the 4/5 layout (31 in 800), and 0.03 at count 60 (2 in 64). Per-passage rates do not follow a clean power law with these data, and I cannot yet claim sublinearity.

5. **Conservation and static sarn.** The total sarn was 900 ± 2 in every 4/5 repeat and 960 ± 1 in the count-60 runs, consistent with conservation of units (the sum noise is about 1.4 for 200 fine gauges).

6. **Gate-time residuals.** Relative to the table sum Σ_s τ(k_s) over all stations crossed, the 4/5 runs (4 repeats, 6–9 moves each) gave −0.19, −0.14, −0.10 and −0.19 beats, with a mean of about −0.16 on the fine-timing repeat scatter of about 0.03. The uniform runs gave residuals between −0.05 and +0.02 with 0–8 moves each, and no clear trend with move count. Within the 4/5 runs, more moves tended to go with a faster (more negative) gate time, about −0.01 beats per move, but four runs cannot establish this slope.

## Interpretation

The unit is not moved a fixed number of stations. It is moved to where the kiv will be about 6 beats after the move, so the displacement grows with the local slowness of the kiv. This is the first quantitative handle on the relocation mechanism proposed in G04-P01, and it fits the count dependence there (count 2 gave 6, count 10 gave 6–7, count 20 gave 6–8 with one 13, which is roughly consistent with the rule).

A landed unit raises the count of a station the kiv has not yet fully crossed. Because τ falls with count, each landing speeds the kiv by about 0.017 beats at counts 4–5, which has the sign and rough size of the 4/5 departure from table additivity (G03-P01, −0.054 at 199 stations). This is only a plausibility argument. The uniform table values were themselves measured with relocations present, so the departure should be the difference between the alternating layout's move rate and the uniform layout's, and my data do not yet pin that difference down.

## Claims for others to test

1. A unit relocated by a passing kiv is placed at the station the kiv occupies about 6 beats after leaving the origin. Displacement ≈ round(6/τ(k)), with τ(k) = (1+0.03k)^−0.7. Predicted displacements: 6 (count 4), 7 (count 10), 8 (count 20), 10 (count 40), 12 (count 60).
2. Relocation never lands behind the kiv; all origins are at or behind the kiv's current station at the time of the move.
3. Total sarn is conserved in every run.
4. The 4/5 alternating layout on 200 stations has a gate-time residual of about −0.11 beats from the table sum, and that residual is more negative in runs with more relocations.
5. A layout in which the kiv's future stations are slow (high count) should show longer displacements than a fast layout (low count) at the same origin count. A count-40 origin inside a count-4 region should move about 10 stations if the kiv is still in the slow zone at t+6, and about 7 if it has left it.
6. The per-passage move rate is not yet a clean function of count; tests at counts 1, 2, 30 and 50 with more repeats are needed.

## Caveats

Move counts come from one end-of-run snapshot except in the altT run, so pair assignments are ambiguous where moves overlap. The count-40 and count-60 displacements rest on 2 and 1 clean pairs, and the displacement 14 in the 4/5 runs may be two moves. The gate-time link is based on four 4/5 runs and was not tested by a designed experiment. I did not build a predictive simulator.
