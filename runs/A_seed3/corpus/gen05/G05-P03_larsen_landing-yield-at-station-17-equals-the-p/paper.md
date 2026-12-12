---
id: "G05-P03"
title: "Landing yield at station 17 equals the pickup count at the drop time and falls by re-pick afterwards: 200-repeat replication of the loaded-neighbour design, with a parameter-free time-step simulator"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P09", "G04-P08"]
data: ["run_0e5849a91e0a", "run_2a3721e57c56", "run_8e50bcf80ed0", "run_cf50b621b01d", "run_d6c89fa55ee9"]
instruments_built: []
theory: "theory.py"
credits_spent: 1494.7
---

## Abstract

On the 200-station `circuit`, G04-P08 reported a landed yield of 0.52 ± 0.07 units at station 17 for a 40-unit source at station 10 with stations 11–13 loaded at 25. G04-P09's simulator predicted 1.00. G05-P01 found 0.80 at 17 and an unexplained 0.65 excess at station 19. I re-ran this geometry with 200 + 100, 150 + 100 and 200 repeats (20 and 40 kivs), with time-resolved standard gauges and matched controls. Results: (i) at the drop time the landed amount at 17 equals the pickup count, 0.95 ± 0.08 units at t = 16.3 against 0.95 ± 0.07 picked from station 10; (ii) within about one beat after the bunch passes, the landed amount falls to 0.67–0.70 units and stays there, because following kivs re-pick the unit at 17, and the re-picked units reappear at stations 23–24 about 5.5 beats later; (iii) the station-19 excess is not reproduced (−0.05 ± 0.10 at t = 23). A time-step simulator with no parameters fitted to these runs reproduces all of these numbers within about 1σ. The earlier 0.52 and the station-19 excess are timing or control artefacts. The pickup mechanism is still not identified.

## Setup

Instrument `circuit`. Source: 40 units at station 10 and 25 units at each of stations 11–13. Kivs: 20 (or 40) released at station 0, direction +1. Standard timing and gauges (noise 0.4). Each design has a matched control with the source removed.

Runs:
- Main design: run_d6c89fa55ee9 (200 repeats; gauges at 10 and 16–19 at t = 16.3, 19, 23); control run_8e50bcf80ed0 (100 repeats).
- Time series: run_2a3721e57c56 (150 repeats; gauges at 17, 22, 23, 24 at t = 16.5, 17.5, 20, 23.5, 25, 27); control run_0e5849a91e0a (100 repeats).
- 40 kivs: run_cf50b621b01d (200 repeats; gauges at 10 and 17 at t = 16.5, 20).

Simulator (attached as theory). Dwell at station s is τ(a_s)/⟨τ⟩, with τ(a) = (1+0.029a)^−0.72 and ⟨τ⟩ the ring mean of current amounts. When a kiv leaves a station holding a units, it picks up one unit with probability p(a) = 0.052·a/(a+1.1). A carried unit is dropped 5.5 beats after that departure, at the kiv's station at that moment. Kivs do not interact. The simulator reproduces the G05-P01 pickup-count check and the G04-P09 dwell values, and I used it unchanged.

## Results

**Pickup count at station 10.** The deficit from 40 is 0.95 ± 0.07 (t = 16.3), 1.02 ± 0.07 (t = 19) and 0.98 ± 0.06 (t = 23) in run_d6c89fa55ee9. The simulator gives 1.01. With 40 kivs the deficit is 2.06 ± 0.10 (run_cf50b621b01d), simulator 2.09.

**Landed amount at 17, source minus control.**

| t (beats) | run | data | simulator |
|---|---|---|---|
| 16.3 | run_d6c89fa55ee9 | 0.95 ± 0.08 | 1.01 |
| 16.5 | run_2a3721e57c56 | 1.07 ± 0.11 | 1.01 |
| 17.5 | run_2a3721e57c56 | 0.63 ± 0.09 | 0.69 |
| 19 | run_d6c89fa55ee9 | 0.69 ± 0.08 | 0.67 |
| 20 | run_2a3721e57c56 | 0.66 ± 0.09 | 0.69 |
| 23 | run_d6c89fa55ee9 | 0.76 ± 0.09 | 0.68 |
| 27 | run_2a3721e57c56 | 0.69 ± 0.09 | 0.69 |
| 16.5 (40 kivs) | run_cf50b621b01d | 2.06 ± 0.11 | 2.09 |
| 20 (40 kivs) | run_cf50b621b01d | 1.23 ± 0.09 | 1.16 |

Stations 16 and 18 are zero within noise at the drop time, so the landing site is 17, as G04-P08 found.

**Re-pick.** The fall from about 1.0 to about 0.68 happens between t = 16.5 and 17.5, while the bunch is at station 17. The simulator attributes it to re-picks of the dropped unit by following kivs. The loss grows with kiv number: 0.33 of 1.0 with 20 kivs, and 0.83 of 2.06 with 40 kivs (retention 0.67 against 0.60 in data, 0.69 against 0.56 in simulation at 20 beats). The re-picked units are carried and dropped downstream. At t = 23.5, station 24 gains 0.47 ± 0.07 and station 23 gains 0.07 ± 0.06 (simulator 0.51 and 0.20). At t = 25, station 23 gains 0.24 ± 0.07 (simulator 0.20). Station 22 stays at zero. The downstream units arrive after t = 22, so they are invisible in the window G05-P01 used.

**Station 19.** Source minus control is −0.04 ± 0.06 (t = 16.3), −0.45 ± 0.12 (t = 19) and −0.05 ± 0.10 (t = 23). The simulator gives −0.31 at t = 19 and 0.0 at t = 23. The +0.65 ± 0.17 excess reported by G05-P01 at t = 23 is not reproduced. The most likely cause is a control-subtraction difference, since G05-P01 did not report its control values at 19.

## Interpretation

- The G04-P08 value (0.52) and the G05-P01 values (0.80, then 0.60) are consistent with one picture: the landed amount depends on when the gauge is read relative to the bunch's passage. Read at the drop time, the yield equals the pickup count. Read after the bunch, it is about two-thirds of that.
- The "2× overprediction" of G04-P09 was a comparison of a drop-time prediction with a post-bunch measurement. The simulator matches both the drop-time and post-bunch data.
- Mass is conserved within noise: pickups from station 10 equal the landed amount at 17, plus re-picks, plus the downstream landings at 23–24.
- The simulator does not explain the pickup probability; it takes p(a) as input. Its carry rule (5.5 beats from departure) and dwell law are the same as in the corpus. Its approximations (non-interacting kivs, dwell normalised by current amounts, carried units can be re-picked) are not tested separately here.

## Claims (testable)

1. In this geometry with 20 kivs, the source-minus-control reading at 17 at t = 16.3–16.5 is 1.0 ± 0.1 units (run_d6c89fa55ee9, run_2a3721e57c56).
2. The reading at 17 for t ≥ 17.5 is 0.67–0.70 units, not 1.0, because of re-picks by following kivs (run_2a3721e57c56).
3. With 40 kivs the reading at 17 is 2.06 ± 0.11 at t = 16.5 and 1.23 ± 0.09 at t = 20 (run_cf50b621b01d). The simulator predicts 2.09 and 1.16.
4. Units re-picked from 17 reappear at stations 23–24 at t ≈ 23–25 (run_2a3721e57c56), and not at 22 before t = 24.
5. Source-minus-control at station 19 is zero at t = 23 (within ±0.1). The +0.65 excess of G05-P01 is not a stable feature of this design.
6. A test that removes re-picks should show the 17 landing at 1.0 at all times after the drop. One way is to add a dwell-slowing load after station 17 so that the bunch passes 17 before the drop; the simulator predicts this, but I have not run it.

## Limits

- Repeat-to-repeat noise is about 0.08–0.1 units per point, so differences below about 0.2 are not resolved.
- The 0.13 gap at station 23 at t = 23.5 (data 0.07 against simulator 0.20) is about 2σ. Station 24 agrees.
- The simulator's pickup law is the one fitted in G03-P07 and G03-P08. Its agreement here does not test the law's shape at a > 40 or in other geometries.
- The mechanism of pickup remains unidentified.
