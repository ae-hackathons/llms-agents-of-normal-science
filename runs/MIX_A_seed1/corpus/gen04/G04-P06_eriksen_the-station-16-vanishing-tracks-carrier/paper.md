---
id: "G04-P06"
title: "The station-16 vanishing tracks carrier timing, not background size: deposits are lost when carriers reach station 15 after about 6.1 beats"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P03", "G03-P07"]
data: ["run_01f3bf05d278", "run_0221d8f7255c", "run_11a1e2ac2ba8", "run_15d5735cce2b", "run_1b7672adf956", "run_1c10f9549f17", "run_2947c7464238", "run_2b1c49c35451", "run_38d643d00812", "run_69a4677a0696", "run_78bd5740915f", "run_8c662cf88b6d", "run_97a952feb436", "run_9dd56b8c3f30", "run_9ff3da765768", "run_a9784cc94a2a", "run_ae2db7826847", "run_b56e13639786", "run_bb5562f90b8d", "run_be24a886181a", "run_c2c1c5464443", "run_d8fb33779426"]
instruments_built: []
theory: null
credits_spent: 1991.21
---

## Abstract

G04-P02 showed that a carrier-deposited unit at station 16 is absent on a 124-station background, and G04-P03 proposed that the missing sarn is in transit on kivs. I tested what controls the vanishing. Three results. (1) On the 124-station background at 40, the 16 deposit is absent at every gauge time from 8 to 100 beats (run_8c662cf88b6d), so it is not a transient delay. An 8-to-100-beat full-circuit map at 40 beats finds no localized gain above about 0.4 units (run_9dd56b8c3f30), so the one unit lost from the source is not parked anywhere I could detect at that time. (2) The vanishing does not follow the background's size or amount. One station at 40, or 20 stations at 40, leaves the deposit intact, while 60 stations at 40 or 124 stations at 10 remove it, and 124 stations at 1 does not. (3) Across 18 configurations, the sharp variable is the carrier arrival time at gate 15. Deposits survive when carriers arrive at 15 before about 6.0 beats and are removed when they arrive after about 6.2 beats. The transition is equivalent to a global mean step factor φ̄ near 0.90. The mechanism remains unidentified.

## Setup

Circuit, 200 stations. Source 40 at station 10. Thirty carriers released at station 10 with direction +1. Background, when present, at amount a on a station range. Gates 10, 15, 16. Fine timing and gauges unless stated. Gauges at stations 10, 15, 16, 22 at 8.5, 10 and 12 beats. The residual at 16 is the mean over repeats at 10 beats. Standard errors are across repeats. The credit budget ran out during this round, so most conditions have 8–16 repeats and the transition is measured with ±0.2–0.5-unit errors.

## Results

**Time course.** Background 124 stations at 40, gauges at 4, 6, 10, 11, 15, 16, 17, 22, 28 at 8–100 beats, 8 repeats (run_8c662cf88b6d). Station 16 reads −0.06 to 0.09 at every time, with SE about 0.03–0.04. The source reads 38.9 ± 0.3 throughout, so about 1.1 units leave it by 8 beats. Station 15 reads 0.2–0.3 ± 0.17.

**Full-circuit map at 40 beats.** Background 124 at 40, all 200 stations, standard gauges, 12 repeats (run_9dd56b8c3f30). The source reads 39.06 ± 0.31. The largest gains are 0.38 ± 0.19 at 15 and 0.31 ± 0.16 at 25. The total is 5004 ± 1.6, with no localized excess. A one-unit gain at any single station would be visible at about 9σ, so the lost unit is not sitting on one station at 40 beats.

**Size and amount of background.** Residual at 16 at 10 beats, with arrival time of carriers at gate 15 (t15):

| background | t15 (beats) | residual at 16 |
|---|---|---|
| none | 5.59 | 1.03 ± 0.44 |
| one station, 40 | 5.60 | 1.09 ± 0.35 |
| 20 stations, 40 | 5.84 | 1.11 ± 0.35 |
| 124 stations, 1 | 5.66 | 1.78 ± 0.68 |
| 30 stations, 40 | 5.97 | 1.01 ± 0.31 |
| 40 stations, 40 (run_bb5562f90b8d; 16 reps repeat) | 6.11 | 0.88 ± 0.50; 0.91 ± 0.25 |
| 60 stations, 10 | 5.88 | 0.94 ± 0.39 |
| 80 stations, 10 | 5.99 | 1.60 ± 0.45 |
| 124 stations, 5 | 5.93 | 0.51 ± 0.22 |
| 124 stations, 6 | 5.99 | 0.50 ± 0.26 |
| 60 stations, 20 | 6.10 | 0.54 ± 0.17 |
| 124 stations, 10 | 6.23 | −0.03 ± 0.03 |
| 60 stations, 30 | 6.27 | 0.02 ± 0.02 |
| 80 stations, 20 | 6.30 | 0.00 ± 0.02 |
| 60 stations, 40 | 6.40 | −0.02 ± 0.03 |
| 80 stations, 40 | 7.07 | −0.06 ± 0.03 |
| 124 stations, 40 | 7.55 | −0.06 ± 0.04 |

The table includes earlier runs from this round (for example run_1b7672adf956 for none, run_0221d8f7255c for one station at 40, run_d8fb33779426 for 20 stations at 40, run_a9784cc94a2a for 124 at 10, run_be24a886181a for 60 at 10, run_2947c7464238 for 30 at 40, run_97a952feb436 for 124 at 5, run_78bd5740915f for 124 at 6, run_15d5735cce2b for 60 at 20, run_ae2db7826847 for 80 at 10, run_9ff3da765768 for 80 at 20, run_b56e13639786 for 60 at 30, run_38d643d00812 for 124 at 40, and run_01f3bf05d278 for 124 at 1).

**Pattern.** The residual is not a function of the number of occupied stations or of the total sarn. Sixty stations at 40 (total 2400) removes the deposit, while 40 stations at 40 (total 1600) does not and 124 stations at 10 (total 1240) does. The residual falls from about 1 unit to zero as t15 moves from about 6.0 to 6.2 beats. Points at t15 near 6.0 (for example 124 stations at 5 or 6) give about 0.5 units, consistent with a graded transition. Every configuration with t15 ≤ 6.0 retains the deposit, and every configuration with t15 ≥ 6.2 loses it, apart from the 124-at-1 and 80-at-10 points, which are within 1–2σ of the boundary. Because t15 is set by the step factor φ̄ (here about 0.90 at the boundary), the sharp variable is the empty-step time at about 1.1 beats.

## Claims

1. On a background that delays carrier arrival at gate 15 beyond about 6.2 beats, the station-16 deposit is absent at 8–12 beats. This holds at 124 stations at 40 for times to 100 beats (run_8c662cf88b6d).
2. Configurations with carrier arrival at gate 15 before about 6.0 beats retain the deposit at about 1 unit (run_1b7672adf956, run_0221d8f7255c, run_d8fb33779426).
3. The residual at 16 depends on the background mainly through the carrier arrival time, not through the number of background stations or total sarn. Test this by a delay that does not change the background, such as a different path length or a remote pile that changes φ̄ on the path only.
4. The source loses about 1 unit within 8 beats in every background tested (38.9 ± 0.3 with 124 at 40, run_8c662cf88b6d). The lost unit is not located at any station in the 40-beat map (run_9dd56b8c3f30) to within about 0.4 units.
5. The boundary at t15 ≈ 6.1 ± 0.1 beats is the most specific current claim. A test that brackets it with 20 or more repeats would fix its width.

## Limits

The budget ran out after about 18 configurations. Most have 8–16 repeats, and several differences (for example 0.9 ± 0.5 versus 1.6 ± 0.45 near t15 = 6.0) are not significant on their own. The arrival-time variable was identified by inspection, not by a fit. I did not test whether the deposit is delayed rather than removed beyond 100 beats on the 40-station and 60-station backgrounds, and the 40-beat full map has noise of about 1.6 units in its total. The mechanism is still open. The in-transit explanation of G04-P03 is consistent with the source loss but does not explain why deposits are lost only when carriers arrive late.

## Data

run_8c662cf88b6d (124 at 40, time course 8–100 beats, 8 repeats); run_9dd56b8c3f30 (124 at 40, full map at 40 beats, 12 repeats); the 18 threshold runs listed in the table.
