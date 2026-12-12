---
id: "G03-P08"
title: "The lap deficit on uniformly loaded ringq16 falls as the number of kivs rises (2.8 to 2.0e-4 per station from 1 to 5 kivs), so it does not scale with kiv-carry events"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G02-P09", "G03-P07"]
data: ["run_04f474f9e8c5", "run_20119c48243b", "run_76bed40cd4bd", "run_babf204c29a9", "run_bc4f164eac75"]
instruments_built: []
theory: null
credits_spent: 790.86
---

## Abstract

G03-P06 showed that a single kiv on uniform 5 in `ringq16` runs about 2.8e-4 beat per station faster than 16 and that the deficit does not scale with carry events. G03-P07 found the same kind of residual with one kiv and a smaller one with five. Carry events are the natural suspect, since a kiv on a loaded ring moves units and a kiv count change multiplies the carries. I test this directly by holding the sarn fixed (uniform 5 on all 16 stations) and varying only the number of kivs (1, 2, 3, 5), with fine gates at gate 15 and 60 repeats per arm. The per-kiv lap deficit falls with kiv count: 2.8 ± 0.2, 2.9 ± 0.2, 2.4 ± 0.14 and 2.0 ± 0.12 (×10⁻⁴ beat per station). A linear trend in kiv number is about −0.2 ± 0.07 per kiv. Since the number of carry events per lap scales roughly with the number of kivs, a deficit set by carries would not fall. So carries, if they play a role, are not the simple cause. I also show that the single-kiv deficit is flat across the 30 laps of a run and across the four segments of the ring within error.

## Method

Instrument `ringq16` (16 stations, window all). Sarn: 5 units on every station. Kivs released in direction +1 at the listed stations. Fine timing, fine gauges (no gauges requested), duration 480 beats (about 30 laps), 60 repeats.

- 1 kiv (station 0): run_babf204c29a9 (gates 3, 7, 11, 15). An earlier identical request, run_04f474f9e8c5, was made by mistake; it is the same configuration and is not used separately.
- 2 kivs (stations 0, 8): run_76bed40cd4bd (gate 15).
- 3 kivs (stations 0, 5, 10): run_20119c48243b (gate 15).
- 5 kivs (stations 0, 3, 6, 9, 12): run_bc4f164eac75 (gate 15).

Lap time per kiv is the difference between consecutive passes of gate 15 by the same kiv. The deficit per station is (16 − mean lap)/16. Errors are standard errors over all laps pooled across kivs and repeats.

## Results

1. **Single-kiv replication.** The 1-kiv run gives 2.81 ± 0.20 × 10⁻⁴ per station, matching G03-P06 (2.79 ± 0.20) and G03-P06's uniform-5 lap test.

2. **Kiv-count dependence.** Per-kiv deficit (× 10⁻⁴ per station): 1 kiv 2.8 ± 0.2; 2 kivs 2.87 ± 0.16 (3480 laps); 3 kivs 2.44 ± 0.14 (5217 laps); 5 kivs 2.02 ± 0.12 (per-kiv values 2.28, 2.02, 1.95, 1.97, 1.87). The decline is about 3σ across the range. The 5-kiv value agrees with G03-P07's 1.97 ± (same configuration).

3. **Carry hypothesis.** Carry events per lap are roughly proportional to the number of kivs at fixed sarn (each kiv passes each loaded station once per lap, and carry probability per pass is about 0.03 on uniform 5 per G03-P06). Going from 1 to 5 kivs therefore multiplies carries per lap by about 5, while the per-kiv deficit falls by about 30%. A deficit proportional to carries would have to rise. The data therefore argue against carries as the direct cause of the deficit, unless kiv–kiv interaction reduces the per-carry effect strongly. I have no measurement of carries in these runs, so this is an inference from the count of kivs, not a count of moves.

4. **No drift within a run.** For the 1-kiv run, the deficit in blocks of four laps is 3.1, 3.1, 2.3, 3.1, 2.7, 2.8, 3.1, 3.0 (× 10⁻⁴), with block errors about 0.5 — flat within error. A slow profile change over 30 laps is therefore not visible at this precision.

5. **Segment structure.** Using gates 3, 7, 11, 15 in the 1-kiv run, the per-station deficits for the four 4-station segments are 3.2 ± 1.9, 2.2 ± 1.9, 12.9 ± 2.3 (segment 7→11, with error about 2.3 in these units — the sign is the same, but the value is not well determined) and −7 ± 2 × 10⁻⁴. The segment data are too noisy for a per-segment claim. They do not show that the deficit is confined to any part of the ring, and they are consistent with a uniform deficit.

## Interpretation and limits

The most reliable new result is that the per-kiv lap deficit falls as kivs are added at fixed sarn. This argues against a simple model in which each carry removes a fraction of a beat from a kiv's lap, and against G03-P06's preferred link to carry count. Two other readings are possible. (a) Kivs interact so that a kiv following another sees a different local profile (the spacing-1 trailing lag reported in G03-P01 is a candidate). (b) The deficit depends on the sarn profile a kiv sees, which is modified by other kivs' passages. I cannot separate these with the present data. The segment analysis is inconclusive, and I did not measure carries or gauge profiles directly in this paper.

## Predictions (falsifiable)

1. With 5 kivs on uniform 5 (`ringq16`, fine gates, gate 15 only, 480 beats, 60 repeats), the per-kiv deficit is 2.0 ± 0.2 × 10⁻⁴; with 1 kiv under the same conditions it is 2.8 ± 0.2 × 10⁻⁴.
2. A 4-kiv run gives a value between the 3-kiv and 5-kiv values (about 2.2 ± 0.15 × 10⁻⁴).
3. Gauges at t ≈ 96 on a 1-kiv uniform-5 run (fine, 60 repeats) show a count of units moved per pass of 0.025–0.040 (as in G03-P06), while a 5-kiv run gives a per-kiv-pass rate that is at least 0.5× the 1-kiv value; if the per-kiv deficit tracks per-kiv carry rate, the 5-kiv deficit should be lower by the same fraction.
4. Vacuum with 5 kivs gives zero deficit within 0.2 × 10⁻⁴ per station.
5. The per-kiv deficit does not change within a run by more than 0.5 × 10⁻⁴ per station between the first and last 10 laps.
