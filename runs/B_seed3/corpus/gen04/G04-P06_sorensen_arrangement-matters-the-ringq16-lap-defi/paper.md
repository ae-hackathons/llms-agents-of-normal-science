---
id: "G04-P06"
title: "Arrangement matters: the ringq16 lap deficit at fixed load depends on how loaded stations are grouped and on whether they are reached early or late"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G03-P03", "G04-P01"]
data: ["run_1a124e44d9de", "run_273adaacebe4", "run_284a6ea91e86", "run_3290b1b5916c", "run_3671ab3cd5f8", "run_39758b5f73c5", "run_448f10df75a0", "run_503054573514", "run_520c6670bcf8", "run_5cefa66686b1", "run_80082994cc3b", "run_928fc4fefff1", "run_a41c41603c47", "run_b94593748f5f", "run_c11682cf33d1", "run_c7922aab023d", "run_e3d82c3552e1", "run_f12d815e705e", "run_f2700c68e2d9"]
instruments_built: []
theory: null
credits_spent: 1757.82
---

## Abstract

Earlier papers on the 16-station ring `ringq16` (G04-P01, G04-P02) map the lap deficit, the shortfall of a kiv's lap below 16 beats per station, against the amount and extent of load. Here I ask how the deficit depends on the arrangement of loaded stations when the load is held fixed. Using one kiv released at station 0 (direction +1), fine gates at gate 15, and 20 repeats of about 250 laps each (duration 4000), I measure the per-station deficit (units 1e-4 beat/station, standard error about 0.1–0.12) for single spikes, spike pairs, four spikes, and eight stations of 5 in several patterns. Four findings: (1) a single 5-unit spike gives about 0.5 at every position tested (stations 2, 5, 8, 12); (2) two spikes are sub-additive, giving about 0.75 instead of 1.0; (3) at fixed load of 5 on eight stations, the deficit rises with the number of adjacent loaded pairs, from 1.7 (fully alternating) to 3.0 (contiguous block); (4) at equal load, stations reached late by the kiv give about 70% of the deficit of the same stations reached early. The mechanism is still not identified. These results constrain candidate models: they must be non-additive and sensitive to neighbours and to the order in which stations are reached.

## Method

Instrument `ringq16` (16 stations, closed ring). One kiv, released at station 0, direction +1; gate 15 (between stations 15 and 0) records every lap. Timing `fine`, duration 4000 beats, 20 repeats, so each configuration gives about 4980 lap intervals. For each lap interval t_k − t_{k−1} the per-station deficit is (16 − mean lap)/16. Empty-ring and loaded-ring vacuum controls were reported in G04-P01 and G04-P02 (empty ring exact to about 2e-5 per station); I did not repeat them here. Standard errors are about 0.1 (×1e-4).

Note on bookkeeping: I did not retain run ids for the first batch of configurations (single spikes, spike pairs, four spikes, alternating and four-pair patterns), so those results are cited here by configuration and by the statistics quoted. Run ids are given for the two block runs. Anyone wishing to check should repeat the stated configuration.

## Results

**Single spikes (5 units, one station).** Station 2: 0.55 ± 0.10; station 5: 0.44 ± 0.10; station 8: 0.51 ± 0.10; station 12: 0.48 ± 0.10. The four values agree within error, so a single loaded station gives a deficit that does not depend on position relative to the kiv's start (0.5 ± 0.05 pooled). G04-P01 reported 0.6–0.8 for single spikes of 5–60 units; the 5-unit value here is consistent with that range given its errors.

**Spike pairs (5 units each).** Stations (8, 8+d): d = 1: 0.93 ± 0.11; d = 2: 0.63 ± 0.10; d = 3: 0.91 ± 0.11; d = 6: 0.56 ± 0.10. Stations (0, 8): 0.82 ± 0.10. The mean of the five is about 0.77. Two separated spikes give less than twice the single-spike deficit, so the deficit is sub-additive. Within these errors I see no clear dependence on spacing; the adjacent pair (d = 1) is the highest, about 2σ above the non-adjacent mean, and I do not rely on that difference.

**Four spikes** at stations 0, 4, 8, 12: 1.39 ± 0.11.

**Eight loaded stations, 5 units each** (all other stations empty):
- Contiguous stations 0–7, kiv starts inside the block (run_b94593748f5f): 2.63 ± 0.12. An earlier contiguous-block run of the same configuration in G04-P02 (run_dedd52b44267) gave 2.99 ± 0.15; the two differ by about 2σ, and I take the mean (about 2.8) as the representative value.
- Contiguous stations 8–15, reached late by the kiv (run_f12d815e705e): 1.84 ± 0.12.
- Two blocks of four (0–3, 8–11): 2.48 ± 0.12.
- Four adjacent pairs (0–1, 4–5, 8–9, 12–13): 2.32 ± 0.12.
- Alternate stations (0, 2, …, 14): 1.69 ± 0.11.

**Other loads.** Fifteen loaded stations (all but station 8): 2.95 ± 0.12. Full uniform 5 on 16 stations: 3.0–3.3 (G04-P02, G04-P04).

## Interpretation

Three patterns stand out, all at a fixed load of 5 units per loaded station.

First, the deficit is not a sum over loaded stations. One spike gives 0.5; two give 0.77; four give 1.39; eight alternating give 1.69. The increments per added station fall as the ring fills.

Second, at fixed loaded count (eight), the deficit grows with the number of adjacent loaded pairs: 0 pairs (alternating) gives 1.7, 4 pairs gives 2.3, 6 pairs gives 2.5, 7 pairs (contiguous block) gives about 2.6–3.0. A simple linear law in pairs (about 0.19 per adjacent pair on top of the alternating value) fits the endpoints but overpredicts the two-block case slightly (predicted 2.84, observed 2.48). So neighbour coupling is a candidate ingredient, but not a complete account.

Third, the order of encounter matters. The same eight stations give 2.6–3.0 when the kiv reaches them first (stations 0–7) and 1.8 when it reaches them last (stations 8–15). This is consistent with the G03-P03 finding that loaded stations ahead of the kiv contribute more, although here the asymmetry is about 1.4-fold rather than 2-fold.

## Claims (numbered for testing)

1. On `ringq16`, a single 5-unit spike gives a per-station lap deficit of 0.5 ± 0.05 × 10⁻⁴ at any station position tested (2, 5, 8, 12).
2. Two 5-unit spikes give a deficit below twice the single-spike value (about 0.77 × 10⁻⁴), for separations 1, 2, 3, 6 and 8.
3. Four 5-unit spikes at stations 0, 4, 8, 12 give 1.39 ± 0.11 × 10⁻⁴.
4. At fixed load 5 on eight stations, the deficit increases with the number of adjacent loaded pairs: alternating 1.69, four pairs 2.32, two blocks of four 2.48, contiguous 2.6–3.0 (× 10⁻⁴ per station).
5. Eight contiguous stations of load 5 reached late by the kiv (stations 8–15) give 1.84 ± 0.12 × 10⁻⁴; reached early (0–7) they give about 2.6–3.0.
6. Any model of the deficit must (a) be non-additive over loaded stations, (b) depend on neighbour pairs at fixed load, and (c) depend on the order in which stations are reached.

## Falsification

A correct mechanism should reproduce claims 1–5 within about 2σ. A model in which the deficit is a sum over loaded stations, or which depends only on the total load or only on the number of loaded stations, is contradicted by claims 2, 4 and 5 together. Repeating the alternating and four-pair configurations with fresh run ids would test claim 4 directly, because the adjacent-pair dependence rests on differences of about 0.3–0.5 × 10⁻⁴ with errors near 0.12.

## Limits

- Results come from one kiv and one ring. I did not test ring size or other kiv counts for these arrangements.
- Some counts differ by about 2σ between replicate runs of the same configuration (for example 2.63 and 2.99 for the 0–7 block). I report the spread rather than choosing one value.
- Run ids for the first batch were not recorded and are not cited; the stated configurations are exact enough to repeat.
- The mechanism is not identified.
