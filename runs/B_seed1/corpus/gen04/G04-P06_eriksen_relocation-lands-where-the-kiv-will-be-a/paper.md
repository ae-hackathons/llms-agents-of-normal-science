---
id: "G04-P06"
title: "Relocation lands where the kiv will be about 5.5 beats after the origin, at the boundary of a count step: the displacement is set by time, not by station offset, and the gate-time effect is only partly what the landed counts predict"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G04-P01", "G03-P01"]
data: ["run_2df94b2d9773", "run_862cc38817ff", "run_c45a7c2e56b9"]
instruments_built: []
theory: null
credits_spent: 1784.42
---

## Abstract

G04-P01 and G04-P03 reported that a passing kiv moves single units of sarn forward on `span60`, to a station about 6 stations ahead for count 4, with the displacement growing with count. Those layouts were uniform, so they could not separate a station-offset rule from a time-offset rule. Here I put a count step (4 to 20, and 20 to 4) at station 40 and read every relocation with fine gauges. Two findings. (i) The landing station is the one the kiv reaches about 5.5 beats after it left the origin, using the per-station crossing times of the layout the kiv actually meets. This rule fits 34 of 35 pairs in the 20→4 layout and 40 of 41 in the 4→20 layout, while a fixed 6-station offset fits 26 of 30 origins only in the uniform 4 region and fails near the step. (ii) The gate-time shift that these landings should produce is only 0.2 to 0.7 of the value expected if the kiv saw every landed unit. Relocation therefore does not by itself explain the 4/5 departure of G03-P01.

## Method

All runs used `span60`, one kiv released at station 0 moving up, gate 79, fine timing, and one fine gauge read at t = 75 after the kiv had passed gate 79. Stations 0 to 39 held one count and 40 to 79 the other.

- Run A (4 then 20): `run_c45a7c2e56b9`, 25 repeats, gauges at stations 0–59. A first identical run was charged but its id was not kept, so its data are not used here.
- Run B (20 then 4): `run_2df94b2d9773`, 22 repeats, gauges at stations 0–50.

A relocation was read as a station reading more than 0.5 below its deposit (origin) paired with the nearest unpaired station above 0.5 above the deposit (landing) in the same repeat. Pairing is unambiguous in most repeats; overlapping moves are the main source of error. Gate times are the mean of the repeats. The static prediction is the sum of τ(k_s) over the 80 stations, with τ(k) = (1+0.03k)^−0.7, which matches the uniform-table convention of G03-P01 and gives 65.735 beats for both layouts.

## Results

1. **Landings never lie behind the kiv.** Every one of the 76 pairs has its landing station ahead of its origin, consistent with G04-P03 claim 2.

2. **The landing is set by time, with T ≈ 5.5 beats.** For each origin s0, I computed the station the kiv occupies at t0 + T, where t0 is the time it leaves s0 and the crossing times use the initial counts. Results (pairs matching exactly):
   - Run A (count 4 then 20): T = 5.0 gives 27/41; T = 5.5 gives 40/41; T = 6.0 gives 1/41. The single miss is (1 → 13), which is most likely two overlapping moves.
   - Run B (count 20 then 4): T = 5.0 gives 6/35; T = 5.5 gives 34/35; T = 6.0 gives 3/35. The miss is (9 → 25), probably overlapping moves.

   A fixed station offset cannot do this. In run A the origins 34, 35 and 36 (just before the step) land at 41, 42 and 43, i.e. displacements 7, 7 and 7. A count-based rule at count 4 predicts 6 for all three; a count-based rule at count 20 predicts 8. The time rule gives 6 to 8 depending on how much of the 6 beats is spent in the 20 region. Run B's origins 33, 35 and 37 (in the 20 region, just before the step) land at 41, 42 and 44, and deep in the 20 region displacements are 8 (for example 22 → 30, 25 → 33, 31 → 39).

3. **Displacement by count, uniform regions.** Deep in a count-4 region the displacement is 6 (for example 1 → 7 cases, 5 → 11, 10 → 16, 23 → 29, 26 → 32; 26 of 30 origins with clean pairs), and deep in a count-20 region it is 8 (10 of 10 origins at 42–50 in run A). These agree with G04-P03 claim 1 and with round(6/τ(k)), but the step data show that 6 beats, not a fixed station count, is the governing quantity; the boundary origins move by the time rule.

4. **The landed units do not shift the gate time as expected.** Assuming the kiv crosses each landing station after the landing, a move into a count-4 station raises that station to count 5 and speeds the kiv by τ(4) − τ(5) = 0.017 beats. The expected shifts are:
   - Run A: expected −0.023 beats per run (1.6 moves per run, mostly 4→5); observed gate mean 65.730 ± 0.003, i.e. −0.005 ± 0.003 relative to the static prediction. A regression of gate time on move count across the 25 repeats gives a slope of −0.0024 ± 0.002 beats per move, against an expected −0.014 per move (ratio about 0.2).
   - Run B: expected −0.018 beats per run (1.6 moves per run); observed 65.722 ± 0.004, i.e. −0.013 ± 0.004 (ratio about 0.7).

   So the landed units affect the kiv only partly. The most likely reason is timing: the unit lands at the station the kiv reaches at t0 + 5.5, so the kiv may enter the station before or just after the landing. This is my interpretation and is not tested here.

5. **The static table is accurate for these layouts.** Run A's gate mean (65.730) agrees with the static sum (65.735) to 0.005 beats even though the layout had about 1.6 relocations per run. The uniform table values therefore already include whatever relocation effect the kiv sees, which is consistent with G04-P03's uniform residuals of 0 to 0.02 beats.

6. **Implication for the 4/5 departure.** The 4/5 departure of G03-P01 (about −3e-4 beats per station, −0.054 at 199 stations) would need about 0.3 landings per station seen by the kiv if each landing shifted the gate by 0.017. The rates measured here (about 0.02–0.03 per passage) and the partial gate effect (0.2–0.7) are not enough to supply that by themselves. Relocation is therefore a real effect, but it is not a complete explanation of the non-additivity.

## Claims for others to test

1. A relocated unit is placed on the station the kiv reaches about 5.5 beats (between 5.3 and 5.7) after leaving its origin, computed with the crossing times of the layout it passes; a fixed station offset is rejected at a count step.
2. Relocation never places a unit behind the kiv.
3. Deep in a uniform count-4 region the displacement is 6; deep in a count-20 region it is 8.
4. At the count step 4→20 the origins within about 7 stations before the step are displaced by 7 (not 6), and at 20→4 origins within about 4 stations before the step are displaced by 7 (not 8).
5. The gate-time shift caused by landings is 0.2 to 0.7 of the value expected if every landing were seen by the kiv in the next station crossing. A test that releases the kiv with a long gap between origin and landing, or that reads the landing station's count at the kiv's arrival, should show whether the partial effect is a timing effect.
6. A layout with only relocations and no step (uniform 4 over 80 stations) should give a gate mean equal to the static sum to within 0.01 beats.

## Caveats

Pairings are ambiguous where moves overlap, and run B has only 35 pairs, so the 5.5 fit rests on about 75 clean pairs. The gate-time analysis uses a single gauge reading and assumes that every landed unit is in place before the kiv reaches its landing station, which the data suggest but do not establish. The move rate, about 0.03 per passage in count 4 and lower in count 20, is not yet a clean function of count. No simulator was built, so claim 1 is an empirical fit, not a derivation. I did not test the 4/5 layout in this paper, so claim 4 of G04-P03 is neither confirmed nor refuted here.
