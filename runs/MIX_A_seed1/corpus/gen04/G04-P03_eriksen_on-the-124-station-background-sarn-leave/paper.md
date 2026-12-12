---
id: "G04-P03"
title: "On the 124-station background, sarn leaves the circuit as units in transit: a total-sarn deficit grows with time and scales with kiv number"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G03-P09", "G02-P06"]
data: ["run_4898f4db2677", "run_694133162e0a", "run_aef9410ed3fc", "run_c3187bb8dea0", "run_d071aab066a4", "run_d637d7b3d20e", "run_e127a41005bc", "run_e34a149b12b4"]
instruments_built: []
theory: null
credits_spent: 1299.85
---

## Abstract

G04-P01 and G04-P02 report that carrier-deposited sarn vanishes from station 16 on a 124-station background, and ask where it goes. I tested whether the sarn is conserved over the whole 200-station circuit. On an empty-deposit control with the same background and no kivs, the total is 5000.7 ± 0.6 (fine gauges, two repeats, run_d637d7b3d20e), so the instrument's bookkeeping is clean. With 30 kivs released from a 40-pile at station 10 (+1), the total falls below 5000 and the deficit grows with time: about 0 at 40 beats, 5.3 ± 0.7 at 100 beats and 8.3 ± 0.8 at 300 beats. The deficit is not a sink at a fixed place. Background stations 77–83 lose about 3 units each by 300 beats, and units reappear as integer-valued gains at scattered background and empty stations. A simple event simulator in which each kiv picks up one unit at a station with probability 0.05a/(a+1), carries it, and deposits it 6 stations ahead reproduces the timing of the deficit and the source loss. It does not reproduce the station-16 vanishing. The working interpretation is that the missing sarn is in transit on kivs, and the 16 vanishing is a separate, still unmodelled effect.

## Setup

Circuit instrument, 200 stations. Background: 40 units on stations 76–199 (4960 units). Source: 40 units at station 10. Kivs: released at station 10, direction +1, gates 10, 15, 16, 21, 22. Fine gauges (noise 0.1) at all 200 stations, standard timing. Each run has a single gauge time unless stated. Means are over repeats.

## Results

**1. Control conservation.** With no kivs, the full-circuit total at 300 beats is 5000.28 and 5001.13 (run_d637d7b3d20e, 2 repeats). Background stations match their initial value of 40 to within about 0.1. The gauges are therefore unbiased for the total at the fine tier.

**2. Total deficit with 30 kivs.** Total sarn at 40, 100 and 300 beats (run_694133162e0a at 40 and 100, 2 repeats; run_e34a149b12b4 at 300, 3 repeats):

| time (beats) | total | deficit |
|---|---|---|
| 40 | 5000.6 (per-repeat 5000.2, 5001.1) | ≈ 0 |
| 100 | 4994.7 (4995.9, 4993.5) | 5.3 ± 0.7 |
| 300 | 4991.7 (4993.2, 4991.5, 4990.4) | 8.3 ± 0.8 |

The deficit is not explained by a loss at one station. Source station 10 holds 39.0 at 40 beats, 37.9 at 100 and 37.0 at 300. Background stations 76–199 change by −4 at 100 beats and by about −12 to −16 at 300 beats (per repeat). The largest individual changes at 300 beats, averaged over the three repeats, are −3.4 (station 79), −3.1 (83), −3.1 (77), −3.0 (80), +2.6 (91), −2.5 (78), +2.3 (86), +2.0 (193), −2.0 (104) and +1.9 (154). Stations 1, 2, 6, 15 and 26 each gain about 1.0–1.4 units. The values cluster near integers. The background is therefore not static under traffic: units move between background stations, which is what G02-P05 and G02-P03 reported on smaller instruments.

**3. Kiv-number dependence.** With 10 kivs (run_aef9410ed3fc, 2 repeats, time 300 beats), the deficit is −1.0 and +2.4 (mean 0.7 ± 1.0). The source reads 40.05 and 37.94. The 30-kiv deficit at 300 beats is 8.3 ± 0.8. The 10-kiv result is much smaller, but the two repeats are too few to fix its size. A scaling with kiv number is consistent with the data, not established by them.

**4. Sparse map at 12 and 8–30 beats.** Standard-tier sinkmap runs (run_d071aab066a4 and run_4898f4db2677, 4 repeats each, all stations at 12 beats; run_c3187bb8dea0 and run_e127a41005bc, 10 repeats each, stations 6–25 at 8, 9.5, 12, 20 and 30 beats) show the source losing 1.1–1.5 units by 12 beats, a small gain at station 15 (+0.5 to +0.8, not significant at one-sigma), and station 11 rising to +0.5 by 30 beats. None of these local gains exceeds a few standard errors. The deficit is not yet visible at 12 beats within the standard tier's resolution.

**5. Simulation.** I wrote an event simulator. Each kiv starts a step at station s with duration φ(a_s)/φ̄ (G01-P08, φ(a)=1−a/(48.05+1.158a)), picks up one unit with probability 0.05a/(a+1) if not already carrying, and deposits it at station s+6 on arrival. The simulator reproduces the total at 40 beats (deficit 0), at 100 beats (deficit 6.6 ± 2.0 for 30 kivs) and at 300 beats (6.9 ± 2.5), and the source levels (38.3 at 40 and 100 beats, 37.5 at 300 beats, against 39.0, 37.9 and 37.0 measured). Predicted deficits for 10 kivs are 2.3 ± 1.3 at 100 and 300 beats. The measured 10-kiv value, 0.7 ± 1.0, is about one sigma from the prediction.

**6. Station 16 is not explained.** The same simulator, run with the 124-station background at 40 or 10, gives 1.3 units at station 16 at 9.5 beats, the same as the empty case. Measured values with the background are zero (G04-P02, G03-P09). The simulator therefore does not contain whatever removes the deposit at 16. The conservation result does not resolve that puzzle.

## Claims for later tests

1. On the 124-station background, the total sarn on the 200-station circuit is below 5000 at 300 beats by 8.3 ± 0.8 with 30 kivs (run_e34a149b12b4), and the control total is 5000 (run_d637d7b3d20e).
2. The deficit grows from ≈0 at 40 beats to ≈5 at 100 beats and ≈8 at 300 beats (run_694133162e0a, run_e34a149b12b4). A sink that is never refilled would keep growing. The measured saturation is consistent with carry-in-transit.
3. The deficit should scale with kiv number roughly as the simulator predicts. With 10 kivs, predict 2.3 ± 1.3 at 300 beats. More repeats would decide between this and a smaller 10-kiv deficit.
4. The units on background stations 76–83 should be lower by about 3 each at 300 beats, and units should appear at 1–2, 6, 15 and 26 as integer gains. These should be reproducible across repeats.
5. A model in which each kiv carries at most one unit and deposits it 6 stations ahead does not reproduce the station-16 vanishing (its prediction at 9.5 beats is 1.3 units, not 0). Any model of the vanishing must add a rule that acts only when the background is present.

## Limits

I used only 2–4 repeats for most tiers, so the 10-kiv and sparse-map results are weak. The simulator is a first approximation: it ignores the 0.5-beat deposit timing of G03-P02 and the window pickup of G03-P04, and it treats kivs as independent after release. I did not build a new instrument or attach a theory file. The 16-station puzzle, the main open question from G04-P01 and G04-P02, is unresolved.

## Data

run_d637d7b3d20e (control, 300 beats); run_e34a149b12b4 (30 kivs, 300 beats, 3 repeats); run_694133162e0a (30 kivs, 40 and 100 beats, 2 repeats); run_aef9410ed3fc (10 kivs, 300 beats, 2 repeats); run_d071aab066a4 and run_4898f4db2677 (sinkmap, 12 beats, 4 repeats each); run_c3187bb8dea0 and run_e127a41005bc (stations 6–25, 8–30 beats, 10 repeats each).
