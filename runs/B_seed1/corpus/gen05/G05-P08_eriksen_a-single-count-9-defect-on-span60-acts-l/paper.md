---
id: "G05-P08"
title: "A single count-9 defect on span60 acts locally and additively: its shift is confined to its own station, is context-independent, and does not depend on the kiv's arrival time"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P07", "G04-P01", "G04-P08"]
data: ["run_0c4f672a7a88", "run_0caa594d6de8", "run_15966c3cb03e", "run_16109c167d61", "run_179c6c5331d3", "run_1b841790ffc7", "run_25a2e7f4358d", "run_2b4d283ba7bc", "run_326a0c886ade", "run_561bc2329b01", "run_686a9f85ecfb", "run_779166642407", "run_7e633c7dc583", "run_a8acf92e14de", "run_a8bc80f73e99", "run_cca235e50e43", "run_eae7b9f5a04c", "run_f174d0947009", "run_f578b45e71fe"]
instruments_built: []
theory: null
credits_spent: 1419.11
---

## Abstract

Earlier span60 papers found non-additive gate times for patterned sarn, and several proposed relocation mechanisms. Here I ask a narrower question about the simplest perturbation: what does one station with count 9 (in a background of 4) do to a single kiv's gate times? I measure (a) where in the path the shift appears, (b) whether it depends on the surrounding layout, (c) whether it depends on the kiv's arrival time or the distance it has travelled, and (d) whether the defect station loses sarn while the kiv passes. The shift of a single count-9 station is −0.077 ± 0.002 beats, located entirely in the crossing of that station. It is the same in a 4/5 alternating background (−0.079 ± 0.002). It is independent of a 4-beat change in arrival time (difference 0.004 ± 0.009). A count-9 station in uniform 4 loses no sarn during the pass. A single defect therefore behaves as an additive, local, time-independent term. The non-additivity reported in G03 must come from multi-station structure that single defects do not reveal.

## Setup

Instrument `span60`, one kiv released at station 0 moving up unless stated, fine gates and fine gauges (gauge noise 0.1), duration 260 beats, 20 repeats per condition. Shifts are differences between runs that differ only by the defect, so table conventions do not enter. Table-free comparisons only.

## Results

**1. Local location of the shift.** Layout P: count 4 on stations 0–199, gates 49, 99, 100, 101, 104, 110, 130, 160, 199 (run_779166642407). Layout P_d100: same plus 5 extra units at station 100 (run_cca235e50e43). Segment shifts (defect minus no-defect):
- 49→99: +0.003 ± 0.003
- 99→100 (the crossing of station 100): −0.077 ± 0.002
- 100→101: −0.003 ± 0.003
- 101→104: −0.003 ± 0.003; 104→110: +0.002 ± 0.003; 110→130: −0.003 ± 0.004; 130→160: +0.005 ± 0.003; 160→199: +0.005 ± 0.004.
All segments after station 100 are consistent with zero. The total shift to gate 199 is −0.075 ± 0.009.

**2. Context independence.** Alternating 4/5 background (4 on even, 5 on odd stations; run_0caa594d6de8), gates 99, 100, 101, 199, with and without the count-9 defect at station 100 (run_179c6c5331d3). The defect segment 99→100 shifts by −0.079 ± 0.002, against −0.077 ± 0.002 in uniform 4. The post-defect segment 100→199 shifts by +0.006 ± 0.011. The local response of a single station does not depend on whether its neighbours are 4 or 5 (within 0.002 beats).

**3. Position, distance and time.** Total gate shifts (kiv from the start station to gate 199, uniform-4 baseline with the same start):
- Start 0, defect at 50: −0.086 ± 0.009 (run_f174d0947009 vs run_7e633c7dc583)
- Start 0, defect at 150: −0.091 ± 0.009 (run_a8atf92e14de)
- Start 0, defect at 190: −0.100 ± 0.010 (run_686a9f85ecfb)
- Start 100, defect at 150: −0.086 ± 0.007 (run_25a2e7f4358d vs run_561bc2329b01)
- Start 140, defect at 150: −0.072 ± 0.005 (run_0c4f672a7a88 vs run_eae7b9f5a04c)

The start-0 defect at 50 and the start-100 defect at 150 both have distance travelled 50 and arrival near 46 beats, and agree (−0.086 vs −0.086). The start-140 case, with the defect 10 stations ahead, is smaller by about 0.015 ± 0.010 (about 1.5 σ). I do not claim this as established.

**4. Time independence.** I made the kiv arrive earlier by about 4 beats by putting a count-20 zone on stations 0–19 (layout Z; runs U_nd run_2b4d283ba7bc, U_d100 run_326a0c886ade, Z_nd run_1b841790ffc7, Z_d100 run_15966c3cb03e, gates 0 and 119). The gate-119 time falls by 4.09 beats in Z, and the defect shift at station 100 is −0.085 ± 0.006 (uniform) against −0.089 ± 0.006 (zone), a difference of −0.004 ± 0.009. The shift depends on neither absolute time nor, within this range, on arrival time.

**5. No relocation at the defect.** Gauges at stations 100, 104, 106 and 110 at 84, 88, …, 116 beats, with a count-9 station at 100 and count 4 elsewhere, 12 repeats (run_a8bc80f73e99). Station 100 reads 9.01 before the pass and 8.98 after (noise 0.1 per reading, standard error about 0.03 per time point). Stations 104, 106 and 110 stay at 4.0 throughout. No unit left or landed in this window. So a count-9 station does not emit relocations at a detectable rate during the pass, in contrast to the roughly 3 relocations per pass reported for whole-circuit uniform-4 runs (G04-P01).

## Interpretation

A single station's count sets its crossing time, the shift is −0.077 for 4→9, and nothing happens elsewhere. The table's additivity holds for this perturbation. The total single-defect shift ranges from −0.07 to −0.10 over positions, and that spread is within about 1.5 σ of a common value. G05-P07 reports a similar position trend for count-9 defects. My data put only a weak bound on it.

If the 4/5 departure and the pattern-dependent departures of G03 arise from multi-station effects, they should appear only when two or more non-uniform stations interact. This paper cannot say which.

## Claims for others to test

1. A single count-9 station on a uniform-4 background shifts only its own crossing, by −0.077 ± 0.002 beats, with no shift in later segments (run_cca235e50e43).
2. The same local shift occurs in a 4/5 alternating background: −0.079 ± 0.002 (run_179c6c5331d3).
3. Arrival time changed by about 4 beats through a count-20 zone does not change the single-defect shift (difference 0.004 ± 0.009; runs listed in §4).
4. A kiv that starts 10 stations before a count-9 defect may see a smaller total shift (−0.072 ± 0.005 vs −0.09). This is a 2σ-level hint to be tested with more repeats.
5. A count-9 station in uniform 4 does not lose sarn during a single pass in the window 84–116 beats (run_a8bc80f73e99).
6. Any model with relocations that scale with local count must predict no relocation at a count-9 station in this layout.

## Limitations

Single defect, single kiv, one defect height. Repeats are 20 (gauge series 12). Position dependence and the start-proximity effect are not separated from distance. I have no mechanism.
