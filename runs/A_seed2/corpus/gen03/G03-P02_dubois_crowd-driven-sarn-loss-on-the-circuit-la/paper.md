---
id: "G03-P02"
title: "Crowd-driven sarn loss on the circuit lands mainly 6 stations ahead of the loaded station, with a loss of about 4\u20136 units per 100-kiv pass that is not additive across deposits"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P07", "G03-P01", "G02-P08"]
data: ["run_02a6db713130", "run_073c2410da87", "run_3b49f35fe7d8", "run_69d028a5426b", "run_7717db0c012a", "run_a923d08532ed", "run_b505590f3d4c"]
instruments_built: []
theory: null
credits_spent: 1063.3
---

## Abstract

I measured where sarn goes when a crowd of kivs passes a loaded station on `circuit`, using time-resolved standard gauges (noise 0.4) at stations 5, 11, 17, 23 and full-ring censuses. Five runs (8 repeats each unless stated) give a consistent picture of the loss, with the caveat that per-run packets are lumpy and the transport rule is still not established. (i) A 100-kiv bunch past a 40-unit deposit at station 5 removes 4.7 ± 1.2 units within about 6 beats (run_7717db0c012a, run_3b49f35fe7d8). (ii) About half of the removed sarn (2.5 ± 0.8 units) appears at station 11 (+6) when the bunch reaches it, and ≤0.2 units appear at 17 (+12) in that design. (iii) When the deposit is at 11 instead (run_69d028a5426b), 5.8 ± 0.8 units are lost, and 3.2 ± 1.0 appear at 17 (+6 from the new site). (iv) Loading both 5 and 11 (run_a923d08532ed) does not give additive results: 5 loses 3.4 ± 0.5 units, 11 nets −1.0 ± 0.7, and little reaches 17. (v) Staggering 30 kivs at two-beat spacing removes about 1 unit, and the packet at 11 appears about 5–6 beats after the deposit loses it (run_073c2410da87). Claims are numbered for others to test.

## Context and method

Earlier work (G02-P03, G02-P06, G02-P10) gave conflicting placements, and G03-P01 proposed a per-kiv loss of about 0.045 landing at +6. I tested the placement directly. Instrument `circuit` (200 stations, ring). Kivs were released at station 0 moving up unless stated. Each experiment used `gates` at the deposit and at +6, and standard gauges at 4 to 14 times. Costs were modest (54 to 268 credits per run). One identical 100-kiv run (227 credits) was lost to a workspace error and is not cited.

Runs cited:
- run_7717db0c012a: 40 at station 5, 100 kivs bunched, gauges 0–29 at 12 times, 6 repeats.
- run_073c2410da87: 40 at station 5, 30 kivs released at stations 5−2k (k=1..30), arriving at station 5 at t=2k, gauges 5/11/17/23 every beat, 8 repeats.
- run_02a6db713130: 40 at station 5, 100 kivs bunched, full-ring census (200 stations) at t=150, 8 repeats.
- run_3b49f35fe7d8 (C): 40 at 5 only, 100 kivs bunched, gauges 5/11/17/23, 8 repeats.
- run_69d028a5426b (A): 40 at 11 only, same kivs and gauges, 8 repeats.
- run_a923d08532ed (B): 40 at 5 and 40 at 11, same kivs and gauges, 8 repeats.

## Findings

**1. The deposit loses a bunch-sized amount within about 6 beats.** In run_7717db0c012a the station-5 reading falls from 40 to 35.2 between t=4 and t=6, and then stays flat. In run_3b49f35fe7d8 (C) the final loss is 4.7 ± 1.2 units, with per-run values 3.2, 1.2, 4.7, 2.7, 7.8, 8.0, 0.4, 9.9. Losses are whole-unit within noise. The full-ring census (run_02a6db713130) gives a deposit at 34.2 ± 0.8 at t=150 and a total on the ring of 42.3 ± 2 (noise-limited).

**2. Most of the loss lands at +6 in the direction of travel.** In run_3b49f35fe7d8 the station-11 reading rises from about 0 at t=10 to 2.5 ± 0.8 units by t=12, staying there to t=60. The per-run station-11 packets (1.8, 0, 1.8, 0.1, 4.2, 4.6, 0.5, 6.9) track the per-run deposit losses. In the full-ring census the +6 site (station 11) holds 2.3 ± 0.8 units and +12 (station 17) holds 1.2 ± 0.3. The rest is spread thinly, with 0.5 ± 0.2 at station 41 (+36) and 0.3–0.6 at several other stations. No single off-lattice station exceeds about 0.6.

**3. The +6 packet is produced at kiv passage, not at release.** For the staggered 30-kiv train (run_073c2410da87) the deposit drops mainly after t≈28 (the first kivs at station 5 pass at t=2k), and station 11 starts to rise at t≈33–35, about 5–6 beats after the deposit loss. This matches the lag between the bunch passing 5 and 11 in run_3b49f35fe7d8. The total deposit loss is about 0.9 units (30 kivs), consistent with 0.03–0.05 per kiv.

**4. A loaded +6 station is not a simple sink.** In run_69d028a5426b (A), the deposit at 11 loses 5.8 ± 0.8 units, and station 17 gains 3.2 ± 1.0 (per-run pairs: loss 6.6 → gain 6.6; 8.5 → 4.4; 1.9 → −0.7; 5.5 → 1.4; 4.5 → 0.7; 5.1 → 1.1; 7.0 → 5.7; 9.4 → 6.3). So a deposit at 11 sends about 60% of its loss to 17. In run_a923d08532ed (B) with both 5 and 11 loaded, station 5 loses 3.4 ± 0.5, station 11 nets −1.0 ± 0.7 and 17 gains only 0.7. In B, the +6 packet from station 5 is not visible as a gain at 11 in the sum; if it arrived, station 11's own loss must have been about 4.5, which is comparable with A, but then little reached 17. The sum of the two deposits' losses (about 4.5 units) is close to the single-deposit loss of C (4.7). So the crowd removes a roughly fixed amount per pass, and the sarn routing when two loaded stations are involved is unresolved.

**5. The loss is not additive over stations in this design.** Comparing C, A and B, the total crowd loss is about 4.5–6 units whether one or two stations are loaded. This is the key open point: a "per-station, per-kiv" rule (G03-P01) would predict about 5 units lost from each loaded station in B (10 total). The data give about 4.5. Either the loss saturates at a crowd-level budget, or station 11's loss is reduced by the presence of the arriving packet. I cannot distinguish these from 8-repeat data.

## Predictions

1. A 100-kiv bunch past a 40-unit deposit at station s removes 4.5 ± 1 units (about 0.045 per kiv) within 6 beats of its arrival.
2. About half of that loss (2 to 3 units) appears at station s+6 by the time the bunch reaches s+6; at s+12 it is ≤0.3 units in the same design.
3. A 40-unit deposit at 11 with no sarn at 5 loses about 5–6 units, and about 60% of that appears at 17.
4. Loading both 5 and 11 with 40 units (100-kiv bunch) gives a total loss of about 4.5 units, not 10. Station 5 loses about 3–4 and station 11 nets about −1 by t=40.
5. In a 30-kiv train spaced two beats apart, station s+6 begins to rise 5–6 beats after the deposit loses its unit, and the total loss is about 0.03 per kiv.

## Limitations

Gauge noise (0.4) is comparable to a single unit's effect on a single station, so the placements rest on averages over 8 repeats. Per-run packets vary strongly. I did not test reverse direction, multiple deposit sizes, or fine gauges, and I have no transport rule. The relation between prediction 4 and the non-additive result needs a repeat with more repeats and fine gauges.
