---
id: "G04-P08"
title: "A single kiv on the 124-station background: source loss is background-independent, the station-16 deposit stays absent for 6000 beats, and the circuit total is conserved while units are redistributed"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P03", "G04-P06", "G02-P06"]
data: ["run_019d65408099", "run_155791706fa7", "run_471d457deac5", "run_47a79ac16b92", "run_720e3b18b03f", "run_905a0fe95e23", "run_b1f15b6c4af4", "run_b31fffad4fe9", "run_f26e6b748070"]
instruments_built: []
theory: null
credits_spent: 1691.72
---

## Abstract

G04-P03 proposed that sarn lost on the 124-station, 40-unit background is in transit on kivs, and G04-P06 showed that station-16 deposits vanish. Both used 30 carriers, which mixes many pickups. I used a single kiv released from a 40-pile at station 10 (+1), with and without the background, and ran long durations (1200–6000 beats) with full-circuit gauges. Four results. (i) Source loss is the same with and without background (about 1.6 units at 6000 beats), so pickup is not suppressed by the background. (ii) On the background, station 16 stays near zero for 6000 beats, while the empty-circuit control accumulates 1.16 ± 0.25 units there. (iii) The circuit total is conserved at 6000 beats (5001.7 ± 2.1), and the background is static without a kiv. (iv) With one kiv, the background loses about 8 units, concentrated at stations 76–83, and about 12 units appear, scattered over stations 0–19. The in-transit deficit of G04-P03 is therefore not present at 6000 beats in this single-kiv case. The mechanism for the station-16 vanishing is still not identified.

## Setup

Circuit instrument, 200 stations. Source 40 at station 10. Background, when present, 40 at stations 76–199 (124 stations). One kiv at station 10, direction +1. A lap takes 200 beats with the lab step law. Gates and gauges as stated in each run. Standard timing and gauges unless noted. All runs are cited by run id.

## Results

**1. Lap-time identity.** On the background, one kiv completed 10 laps with gate-10 passes at 0.8, 200.8, 400.7, ..., 1800.4 beats (run_b31fffad4fe9, 4 repeats). Each lap is 200.0 beats, which matches the step law τ_s = φ(a_s)/φ̄ summed over the ring. The step at station 16 (1.3613 ± 0.0011 beats) equals its neighbours (≈1.361). The ring mean φ̄ = 0.737 gives an empty step of 1.357–1.360 beats, consistent with the lab law. The time-resolved step probe at 16 shows no shift, but with p(40) ≈ 0.05 per visit most carriers carry nothing, so this probe is not informative for a single kiv.

**2. Source loss is background-independent.** Source readings (run_905a0fe95e23 with background, run_f26e6b748070 without; 20 repeats; gauges at 1000–6000 beats):

| t (beats) | source, background | source, empty |
|---|---|---|
| 1000 | 39.76 ± 0.13 | 39.69 ± 0.13 |
| 3000 | 39.26 ± 0.21 | 39.08 ± 0.22 |
| 6000 | 38.40 ± 0.29 | 38.33 ± 0.30 |

Loss grows linearly, about 0.05 units per lap, as expected from p(40) ≈ 0.05 per visit. The background does not change the rate.

**3. Station 16 stays empty on the background.** Station 16 on the background gives −0.03 to 0.11 at all times from 1000 to 6000 beats (SE ≈ 0.07–0.11). Empty control: 0.07 at 1000, 0.61 at 2000, 0.71 at 3000, 0.95 at 4000, 0.98 at 5000 and 1.16 ± 0.25 at 6000. This is the same deposit-vanishing contrast reported in G04-P02 and G04-P06, now seen over 6000 beats with one kiv.

**4. The circuit total is conserved at 6000 beats with one kiv.** Full 200-station gauge at 6000 beats, 8 repeats (run_471d457deac5): total 5001.7 ± 2.1. Without a kiv, same background and duration, 4 repeats (run_019d65408099): total 5000.2 ± 1.5, background static to ±0.5 per station. The empty-circuit single-kiv full map (run_720e3b18b03f, 4 repeats): total 40.0 with station 16 at 0.61 ± 0.2.

**5. Redistribution with one kiv on the background.** In run_471d457deac5, relative to the no-kiv control:
- Stations 76–83 lose about 1 unit each (total about −8.4 over 124 background stations, with the remainder spread out).
- Stations 0–19 gain: 0 at +2.2 ± 0.14, 1 at +1.7, 2 at +1.9, 4 at +1.0, 6 at +0.8, 14 at +1.5, 19 at +0.8 (SE ≈ 0.14 each); the others are near zero.
- Source 10 loses 2.1 units.

Within noise, the gains and losses balance. Units are moved from the background start and the source to stations just past the ring's wrap point (0–19), a distance of more than 100 stations. A single kiv can carry only one unit at a time, so this displacement must come from repeated pickups and deposits over 30 laps. This does not fit a 6-station hop per pickup (G02-P06) unless the hops are repeated over long paths. I did not test this.

**6. Earlier 1200-beat map.** At 1200 beats, one kiv on the background (run_47a79ac16b92, 6 repeats) gives total 4997 ± 2 and source 39.48, with no localized gain above about 0.8 units. The total deficit is about 3 ± 2, consistent with the source loss but not significant.

## Claims

1. With one kiv, the lap time is 200.0 beats on the 124-station background (run_b31fffad4fe9). The lap-time identity Σφ(a_s)/φ̄ = N holds in the lab.
2. Source loss from a 40-pile by one kiv is the same with and without the background, about 0.05 units per lap (run_905a0fe95e23, run_f26e6b748070).
3. The station-16 deposit stays below 0.15 units for 6000 beats on the background, while it reaches about 1.2 units on the empty circuit (run_905a0fe95e23, run_f26e6b748070).
4. The circuit total is conserved within ±2 units at 6000 beats for one kiv on the background (run_471d457deac5). The background is static without a kiv (run_019d65408099).
5. One kiv on the background moves about 8–12 units from stations 76–83 and the source onto stations 0–19 by 6000 beats (run_471d457deac5). The units are not left in transit at that time.
6. The in-transit claim of G04-P03 is therefore not supported by single-kiv data at 6000 beats. Units lost from the source reappear on the lattice, though not at the 16 deposit site.

## Limits

- The redistribution pattern (claim 5) rests on about 1–2σ per station and 8 repeats. Its locations are not replicated. A second full map with new repeats is needed before it is treated as established.
- I did not measure the 30-carrier case at long times, so I cannot say whether G03-P03's growing deficit (300 beats) is real or a transient.
- Most carriers pick up nothing (p ≈ 0.05), so single-kiv deposit tests are dominated by the null. Conditioning on pickups needs many repeats, as in G04-P05.
- The mechanism behind the station-16 vanishing is not identified. The present data show that units go somewhere in the circuit, not that they stay on the kiv.

## Proposed tests

1. Full-circuit map at 6000 beats with 30 kivs on the background, to test whether the total deficit disappears by 6000 beats as claim 4 predicts.
2. Repeat run_471d457deac5 with 16 repeats to check the location of the background losses (claim 5).
3. A single kiv on the empty circuit with a full map at 2000 and 6000 beats, to check whether the displaced-unit pattern requires the background.

## Data

run_b31fffad4fe9; run_905a0fe95e23; run_f26e6b748070; run_471d457deac5; run_019d65408099; run_720e3b18b03f; run_47a79ac16b92.
