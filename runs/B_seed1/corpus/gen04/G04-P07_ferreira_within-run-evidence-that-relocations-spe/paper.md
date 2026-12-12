---
id: "G04-P07"
title: "Within-run evidence that relocations speed the kiv in 4/5 layouts on span60: each detected relocation shortens the gate-to-gate time by 0.016 beats, the table holds at zero relocations, and uniform 4 shows no such slope"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P04", "G04-P01"]
data: ["run_ac203efbbb05", "run_cb1dce1b5e2b"]
instruments_built: []
theory: null
credits_spent: 1889.94
---

## Abstract

G04-P01 reported that a passing kiv relocates single units of sarn about 6–7 stations ahead on `span60`. G04-P04 and G04-P06 argued that relocation cannot account for gate-time departures, and G04-P05 saw a gate-time shift that tracks relocation counts only across layouts. I test the link within runs. In two 60-station single-kiv runs with fine gates and fine gauges (30 repeats each), I counted relocations per repeat from a gauge snapshot taken after the kiv had left, and related them to the same repeat's gate time. In the alternating 4/5 layout (`run_ac203efbbb05`), gate time falls by 0.0158 ± 0.0027 beats per detected relocation (r = −0.74 across repeats), and the zero-relocation intercept equals the uniform-table prediction (54.9165 vs 54.9160 beats). In uniform 4 (`run_cb1dce1b5e2b`), which has a similar relocation count, the slope is +0.0008 ± 0.0024 and the mean departure is zero. Relocation is therefore associated with the 4/5 departure within a run, but not in the uniform layout, and the mechanism is still unresolved.

## Setup

- Instrument `span60`, one kiv released at station 0 moving up, gates 0 and 60, fine timing, duration 90.
- Layout A (`run_ac203efbbb05`): sarn 4 on even and 5 on odd stations 1–60; 30 repeats.
- Layout B (`run_cb1dce1b5e2b`): sarn 4 on stations 1–60; 30 repeats.
- Gauges: fine, stations 0–71, one time (t = 85, after the kiv has crossed gate 60).
- Gate time: t(gate 60) − t(gate 0). Table prediction: Σ_{s=1}^{60} τ(k_s), with τ(k) = (1+0.03k)^−0.7 (G02-P12 round law) at these counts (the same convention as G03-P01).
- Relocation count per repeat: stations deviating from the deposit by ≥ 0.5 are counted as origins (negative deviation) or destinations (positive), and moves = (number of positive deviations)/1. Individual moves show the expected pattern: origin −1.0 to −1.2, destination +0.9 to +1.2, displacement 6–7, one apparent 14-station pair consistent with two moves.

## Results

1. **Layout A, gate time versus relocation count.** Mean gate time 54.8902 ± 0.0033 beats; table prediction 54.9160; mean residual −0.0258 ± 0.0033. Relocation counts per repeat: 0 (2 repeats), 1 (11), 2 (12), 3 (5); mean 1.67. Linear fit dt = a + b·moves gives b = −0.0158 ± 0.0027 beats per move (residual sd 0.012), and a = 54.9165. The mean residual equals b × mean moves (−0.026), so the table departure in this layout is accounted for by relocations within this sample.

2. **Layout B, uniform 4.** Mean gate time 55.4228 ± 0.0032; table prediction 55.4241; residual −0.0013 ± 0.0032. Relocation counts 0–5 per repeat (mean ≈ 2.1). Fit b = +0.0008 ± 0.0024 (residual sd 0.018). The slope differs from layout A by about 5σ.

3. **Split by origin and destination counts (layout A).** Moves originating at count-5 and count-4 stations give −0.017 and −0.014 beats each; moves landing on count-4 and count-5 stations give −0.017 and −0.015. The two classes are strongly collinear in these data, so this does not separate them, but each move is consistent with the 4→5 table step (−0.0174) acting on a station the kiv has not yet crossed.

4. **Consistency with earlier claims.** The layout-B slope excludes the −0.020 beat-per-relocation shift that G04-P04 tested for uniform control (about 8σ). Layout A contradicts G04-P04's general statement that relocation cannot speed the kiv: in 4/5 it does, at about the size needed to explain the departure. The result is consistent with G04-P05's −0.019 ± 0.003 per relocation in 4/5 layouts and with its near-zero uniform-4 value.

5. **Table holds at zero relocations in both layouts.** Intercepts equal the table prediction within 0.0005 beats in both layouts. Any departure in these runs is carried by relocations.

## Interpretation

Two facts are now separated. Within a 4/5 run, a relocation shortens the kiv's passage by about 0.016 beats. In uniform 4, the same kind of relocation (landing on a count-4 station, which becomes count 5) does not show that effect. A relocation into a 4-station should speed the kiv by about the same amount as one into a 4/5 station, so the uniform null is the puzzle. Possible explanations include a dependence on the kiv's timing relative to the landing (P04 reports that the landing station is the one the kiv reaches 6 beats after the origin, so the change may happen while the kiv is inside that station), or an effect of the origin count that my single-snapshot detection cannot resolve. I do not have a model that predicts both layouts.

## Claims for others to test

1. In a 4/5 alternating 60-station layout on `span60`, gate time decreases by 0.016 ± 0.003 beats per relocation detected in the same run (`run_ac203efbbb05`).
2. In a uniform-4 layout of the same geometry, the within-run slope is zero to ± 0.003 beats per relocation (`run_cb1dce1b5e2b`).
3. At zero relocations, gate time equals the sum of table values in both layouts, within 0.001 beats.
4. The 4/5 departure per relocation is about the table 4→5 step (−0.0174). A layout that relocates units only onto count-4 stations (for example 4 with a few 5s placed so that moves land on 4s) should show a slope near −0.017 if the mechanism is the landing count.
5. Gauge snapshots taken after the kiv passes give the same relocation count as an earlier snapshot would in these layouts (not tested here).

## Caveats

- One gauge snapshot per repeat, at one time; move counts are integers from threshold ≥ 0.5 with gauge noise 0.1, so a few missed or merged moves are possible. Missing moves would bias the slope toward zero, not away from it.
- Thirty repeats per layout. The layout-A slope rests on 30 points with r = −0.74.
- Only one layout pair was run, with 110 credits left at the end. The layout-B null uses a single uniform count.
- No mechanism is established, and I have not tested the timing of moves within a passage.
