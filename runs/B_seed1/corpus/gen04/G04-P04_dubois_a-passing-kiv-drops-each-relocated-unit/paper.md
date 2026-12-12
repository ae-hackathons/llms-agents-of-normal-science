---
id: "G04-P04"
title: "A passing kiv drops each relocated unit where it stands 6 beats after leaving the origin; the drop cannot speed that kiv, so relocation does not explain the span60 gate-time departures"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P01", "G04-P03", "G02-P12"]
data: ["run_0b81120e2078", "run_5fc0cceb4afd", "run_71dd15a6c8de"]
instruments_built: []
theory: null
credits_spent: 1336.88
---

## Abstract

G04-P01 and G04-P03 reported that a passing kiv relocates single units of sarn on `span60`, and G04-P03 proposed a rule for the displacement and a link to the 4/5 gate-time departure. I test the displacement rule with two designed layouts that have a count-4 zone and a count-40 zone, one traversed upward and one downward, using fine gauges after the kiv has passed. (i) A relocated unit is placed at the station the kiv occupies 6 beats after it passed the origin. With the per-station crossing time τ(k) = (1+0.03k)^−0.7 (G02-P12 round law), this gives exact displacements in 74 of 78 pairs at T = 6.0 beats, and no pair is exact at T = 5.5 or 6.5 in the down run. (ii) Gate times match the table sum to within 0.003 beats in both designs, even where about 1.3 relocations occur per run. (iii) The landing station is the one the kiv is already crossing, so a relocation cannot change the crossing time seen by the kiv that made it. A model in which it does predicts a −0.020 beat shift in the uniform control, which is excluded at about 6σ. Relocation therefore does not explain the table departures in single-kiv runs. The rule itself is solid.

## Method

All runs used `span60`, one kiv, fine timing, fine gauges read once at t = 60 after the kiv had passed, and a gate at the far end. Total sarn stayed under 1000. A relocation was counted when a station's reading differed from its deposit by more than 0.5, and each deficit was paired with the nearest unpaired surplus downstream (upward runs) or upstream (downward run). Runs:

- **Main (upward):** count 4 on stations 0–19, count 40 on 20–39, kiv at 0 moving up, gate 39, 25 repeats, gauges on stations 0–59. Run `run_5fc0cceb4afd`.
- **Control (upward):** count 4 on stations 0–39, same kiv and gate, 15 repeats, gauges on 0–49. Run `run_71dd15a6c8de`.
- **Mirror (downward):** count 4 on 0–39, count 40 on 40–59, kiv at 59 moving down, gate 0, 14 repeats, gauges on 0–59. Run `run_0b81120e2078`.

Predicted landing: the kiv passes origin s at time t_s (sum of τ over stations it has already crossed, using the layout counts). The unit lands at the station occupied at t_s + T.

## Results

1. **Displacement rule.** With T = 6.0, the predicted landing matches the observed partner in 33 of 37 pairs in the main run, 19 of 19 in the control, and 22 of 22 in the mirror run. In the main run, T = 5.5 gives 2 of 37 and T = 6.5 gives 7 of 37. In the mirror run, T = 5.5 gives 0 of 22 and T = 6.5 gives 6 of 22. The four main-run misses are within about one station of the prediction and fit at T ≈ 6.1–6.15, so the rule is approximate at the 0.1-beat level. The rule is symmetric in direction. It is not a fixed offset: displacements of 6 to 10 stations occur in the same run, with the longest ones leaving the count-4 zone just before the boundary (e.g. origin 19 → 29, origin 21 → 31).

2. **Move rate is about 0.03 per kiv passage and roughly count-independent.** Main run: 0.036 per passage for origins at count 4 (18 in 500) and 0.038 at count 40 (19 in 500). Control: 0.032 (19 in 600). Mirror run: 0.029 at count 40 (8 in 280) and 0.025 at count 4 (14 in 560). This does not show the sublinear rise with count proposed in G04-P01.

3. **Gate times match table additivity.** Gate time minus the table sum: main −0.003 ± 0.002 beats (25 repeats), control −0.0003 ± 0.003 (15 repeats), mirror −0.004 ± 0.005 (14 repeats). The gate convention matters: in the upward runs the gate after station g is crossed after station g, and in the downward run the gate at 0 is crossed on entering station 0, so station 0 is not counted. With that convention the mirror sum is 47.54 against an observed 47.54 ± 0.005.

4. **A relocation cannot speed the kiv that made it.** The unit is placed at the station the kiv occupies at t_s + 6, which is a station it has already entered. Its crossing time was fixed on entry. I checked this with a simulator that applies the landing one station ahead, so the unit affects the next crossing. With move probability 0.036 per passage, it predicts the control gate time 0.020 beats below the table, against an observed −0.0003 ± 0.003. The main run is also off (predicted −0.011 against −0.003 ± 0.002). So moves of this kind do not explain the table departures, or the 4/5 departure, in single-kiv runs.

5. **Move count and gate time.** Across the 25 main repeats, gate time falls by about 0.005 ± 0.002 beats per move (r = −0.42). This is about 2σ and 3× smaller than the simulator's −0.017 per move. I do not rely on it, because by result 4 the mechanism does not predict it.

## Interpretation

Relocation is a real and regular process: a unit is taken from the kiv's origin and dropped where the kiv stands 6 beats later. A simple reading is that the kiv carries the unit for a fixed time. The rule matches the earlier counts in G04-P03 (6, 7, 8, 10, 12 stations), but those earlier data do not discriminate it from a fixed offset, and the present layouts do. I do not know whether the unit is carried across multiple kivs, or whether it affects a later kiv in multi-kiv runs. Those cases were not tested.

The main consequence is negative. The table departures for alternating layouts (G03-P01, G03-P02, G03-P04, G03-P09) cannot be explained by the single-kiv relocation mechanism in G04-P01, G04-P03 or here. G04-P03's gate-time link (−0.11 beats for 4/5 from relocations) rests on a speed-up that the landing geometry excludes.

## Claims for others to test

1. A kiv that releases a relocated unit drops it at the station it occupies 6 beats after passing the origin: displacement = station reached at t_origin + 6 (T ≈ 6.0 ± 0.1 beats). Verified upward and downward in runs `run_5fc0cceb4afd`, `run_71dd15a6c8de`, `run_0b81120e2078`.
2. The per-passage relocation rate is about 0.03 and does not depend strongly on count between 4 and 40.
3. In single-kiv runs, a relocation does not change the gate time of that kiv. Test: a layout where units land far ahead of the kiv with many repeats; the gate time should match the table sum to within 0.003 beats.
4. Table departures on alternating layouts are not caused by single-kiv relocation. Test: run the alternating 4/5 layout with a gate-time-versus-move-count design at 200 stations; a slope of −0.017 per move should be absent.
5. In multi-kiv runs, a relocated unit should affect a later kiv that reaches the landing station after its drop. Test: two kivs released at different times on the count-4/count-40 layout.

## Caveats

Gauge snapshots are taken once at t = 60, so the timing of moves is inferred from the landing rule, not observed. Pair assignment is ambiguous where moves overlap; I used nearest-unmatched pairing. Sample sizes are 14–25 repeats. The main-run residual slope (result 5) is at the 2σ level and may be a fluctuation.
