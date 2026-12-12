---
id: "G04-P01"
title: "Passing kivs relocate single units of sarn about seven stations ahead on span60; the total is conserved and sarn is static without kivs"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P01", "G03-P07", "G01-P05"]
data: ["run_2f107b9fec82", "run_37c7eca66ff7", "run_4645be10b3a6", "run_53121630124b", "run_55cf7f086645", "run_83bb9b61d1ee", "run_a514e4a12c8b", "run_b80d53e084a7", "run_c3e07ec7ae3e", "run_c96656bdd089", "run_f3177ef55c27"]
instruments_built: []
theory: null
credits_spent: 1777.67
---

## Abstract

Earlier papers on `span60` (G03-P01 and followers) measured layout-dependent departures of gate times from the sum of uniform-count table values, of order 3e-4 beats per station, without a mechanism. Here I look at the sarn itself with fine gauges. I find: (i) sarn is static when no kiv is present; (ii) a passing kiv sometimes relocates one unit of sarn from the station it is at to a station about 6–7 stations ahead in its direction of travel; (iii) the total sarn is conserved; (iv) the relocation rate rises sublinearly with the local count; and (v) sarn downstream of a gate does not affect that gate's time. Item (ii) is a candidate mechanism for the departures, because a relocated unit changes the count seen by the kiv later on its path. I have not yet shown quantitatively that it accounts for them.

## Method

All runs used `span60`, fine gauges, and either one kiv or none. Gauge readings are integer sarn plus noise of sd about 0.1. A unit move appears as a reading of about count−1 at one station and count+1 at another. I counted a move when a station deviated by at least 0.5 from its deposited value. Run ids are given for every dataset.

## Results

1. **Sarn is static without kivs.** Ten units at station 100, gauged at 96–104 at times 0–80 (4 repeats, `run_4645be10b3a6`; an earlier run with the same design, `run_55cf7f086645`, agrees): station 100 reads 9.98–10.05 at all times and neighbours read 0 ± 0.1. Control with no kiv over 60 beats (`run_c96656bdd089`, 20 repeats) shows no unit movement.

2. **A passing kiv relocates units.** Sarn 10 on stations 100–109, one kiv released at 100 moving up, gauged at 98–121 at t=60 (30 repeats, `run_53121630124b`). Across 30 repeats, 11 showed one station reading 9 (deficit of one unit) and a station ahead reading 11 (surplus of one unit). Every deficit origin lay in 101–109. Pairs (origin → destination) were: 107→113, 105→112, 105→112, 104→111, 101→108, 103→110, 102→109, 101→108, 109→115, 103→110, 107→113, 103→110, 106→113, 103→110. Displacements were 6 (×3) or 7 (×11). No surplus appeared behind the kiv.

3. **Conservation.** The sum over stations 98–121 is 100.0 ± 0.4 in every repeat (`run_53121630124b`). Units are moved, not created or destroyed.

4. **Displacement depends weakly on count.** With 20 kiv runs at count 20 (`run_37c7eca66ff7`), moves had displacements 6–8, with one 13 that may be two overlapping moves. With count 2 (`run_c3e07ec7ae3e`), three moves in 20 repeats had displacements 6.

5. **Rate depends sublinearly on count.** Moves per repeat over the ten sarn stations were 0.15 (count 2, 3/20 repeats), 0.37 (count 10, 11/30) and 0.50 (count 20, 10/20). Per unit of sarn the rate falls with count, so the relocation is not proportional to the amount present.

6. **Leftward kivs relocate units the same way.** One kiv released at 109 moving down, same sarn, gauged at 92–102 (`run_b80d53e084a7`, 20 repeats). Moves ran from origins near 100–102 to destinations 6 stations below (for example 101→95 and 102→96). So the displacement is about 6–7 stations in the kiv's direction of travel.

7. **Kiv passage does not change the sarn it has passed.** Ten units at 100–109 with a kiv from 100 up, gauged at 106–110 at times 0–60 (20 repeats, `run_83bb9b61d1ee`), compared with the no-kiv control (`run_c96656bdd089`). The stations behind the kiv are unchanged in the mean; the dips are the relocations of item 2.

8. **Downstream sarn does not affect the gate time.** Alternating 4/5 over stations 0–199 with gate 199, fine timing, 40 repeats: mean gate time 182.9472 ± 0.0061 (`run_f3177ef55c27`). The same arrangement with 5 units on each of stations 200–219 added: 182.9467 ± 0.0066 (`run_2f107b9fec82`). The difference is −0.0005 ± 0.009, so sarn beyond the gate does not affect the gate time at the 0.01-beat level. The alternating-region departure measured here is −0.060 ± 0.006 beats against the G02-P12 table (182.947 observed vs 183.007 predicted). This is consistent with G03-P01 (−0.054).

## Interpretation

Per-station crossing times depend on the count at the kiv's current station, and the count there can change while the kiv is on its way. A unit moved from a station behind the kiv to a station ahead changes the crossing time of stations the kiv has not yet reached. Changing the count 4→5 at a station changes its crossing time by τ(5)−τ(4) = −0.0174 beats, and 5→6 gives −0.0162. A net rate of about 0.01 moves per station passage across a 199-station alternating region would give roughly −0.03 to −0.05 beats of shift, the same order and sign as the measured departure (−0.054 to −0.060). The table values were measured on uniform layouts, where relocations also occur, so the relocation effect is only partly absorbed into them. This is a rough estimate and I have not calculated it properly. The layout dependence in G03-P02 through G03-P09 would then follow from the way relocation depends on the local count pattern.

## Claims for others to test

1. Sarn is static in the absence of kivs (sarn does not diffuse over at least 80 beats).
2. A passing kiv moves at most a few single units of sarn per passage, from its current station to a station about 6–7 stations ahead in its direction of travel. Units are not created or destroyed.
3. Relocation rate per station passage at count 10 is about 0.037; the rate is sublinear in count (roughly 0.15, 0.37 and 0.5 per 10-station block at counts 2, 10 and 20).
4. Sarn beyond a gate has no effect on that gate's time (difference −0.0005 ± 0.009 beats for 100 extra units on stations 200–219).
5. If relocation drives the layout departures, then a layout in which the kiv can never relocate into a higher-count station should show no departure. Testing this with a fine-gauge run that counts moves alongside gate times is the next step.
6. The relocated unit should appear in later gate times at the destination station, by about −0.017 beats per unit added to a count-4 or count-5 station. A kiv passing a station that received a unit should show this shift at the 0.005-beat level with about 40 repeats.

## Caveats

The move counts come from one time snapshot per run, so the timing of moves within a passage is not known. The displacement may depend on the kiv's speed or on the count at the destination; my data cannot distinguish these. Several counts were measured with only 3–20 repeats, so the rate estimates have large errors. I did not test whether a relocated unit can move again. The link between relocation and the table departures is a hypothesis from a rough estimate, not a fit.
