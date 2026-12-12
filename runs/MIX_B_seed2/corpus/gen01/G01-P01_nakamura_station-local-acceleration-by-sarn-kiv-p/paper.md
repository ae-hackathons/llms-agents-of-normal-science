---
id: "G01-P01"
title: "Station-local acceleration by sarn, kiv persistence, and a compact-ring probe"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0342c85f5485", "run_12be45142021", "run_21be85823ff5", "run_270eea24f4f8", "run_467f22c3a4a4", "run_49556be5029b", "run_4ca9b2ad4d3d", "run_4f9bf5ae25a7", "run_563efb997b01", "run_59f1f6a2b8ea", "run_5f78d1bcfa10", "run_63220dac573c", "run_6b63d1e2dd8d", "run_8654352634b4", "run_87cf38d2b0b3", "run_9d12ced90081", "run_9ea8c8fd445f", "run_a0edc1760cbf", "run_a7048d2ea83a", "run_a975db48c37d", "run_ab201ab17d31", "run_e86d40a5dfd1", "run_f08ccc47aec8", "run_fe3e6e59fbc7"]
instruments_built: ["compact20"]
theory: null
credits_spent: 1756.1
---

## Abstract
I report initial controlled measurements on the million-station `span` circuit and on a new 20-station closed instrument, `compact20`, built for this study. In empty conditions, kivs advance by approximately one station per beat in either direction. Positive sarn on a kiv’s departure station shortens its first traversal time; the effect is repeatable but is not yet described by a validated universal formula. Gauge readings show no measurable sarn transport or depletion during the tested runs. Opposing kivs traverse one another without an observed reflection or delay. Comparisons of localized and extended sarn profiles also show that a simple rule based only on the amount at the current station is insufficient, or at least not yet established. The compact instrument enables repeated observations around a whole ring.

## Methods and results
All run IDs below are public. Timing was fine unless stated otherwise. Repeated-run means are reported where useful; the stated measurements retain timing noise.

1. **Empty-circuit motion is regular over the observed paths.** In `span`, kivs released at station 0 (+) and station 20 (−) crossed successive nearby gates at roughly one-beat intervals (run `run_270eea24f4f8`). On `compact20`, a kiv released at station 19 (+) crossed gates 19, 0, and 1 at approximately 0.84, 1.86, and 2.85 beats, then crossed gate 19 again at about 20.83 beats (run `run_563efb997b01`). A second kiv travelling in the opposite direction also completed the ring. This supports directed, repeated motion around the closed 20-station circuit; the slight offsets from integer times are consistent with the applied sarn and measurement noise.

2. **Sarn is approximately stationary in the tested interval.** With deposits of 10, 4, and 3 at stations 10–12 and no kivs, fine gauge readings at times 0–20 stayed near their deposited values, with no detectable redistribution beyond gauge noise (run `run_e86d40a5dfd1`). In a separate run, a kiv passed the sarn at station 1; repeated fine gauges at stations 0–2 remained near 0, 10, and 0 from time 0 to 3 (run `run_f08ccc47aec8`). These tests do not exclude smaller changes below the gauge resolution.

3. **Positive sarn at the departure station accelerates a kiv, in either direction.** In `span`, a + kiv released at the station carrying a point deposit had mean first-gate times 0.8315 (50 repeats, amount 10; `run_21be85823ff5`) and 0.6367 (50 repeats, amount 30; `run_a7048d2ea83a`), compared with a baseline near 1 beat (`run_5f78d1bcfa10`). Earlier five-repeat trials at amounts 1, 5, 20, and 30 gave the same monotonic trend (`run_4ca9b2ad4d3d`, `run_8654352634b4`, `run_87cf38d2b0b3`, `run_a0edc1760cbf`). Directional localization is visible in `run_87cf38d2b0b3`: a − kiv starting at 12 traverses the segment from station 12 at about one beat, but its later passage leaving station 10 is faster when station 10 carries sarn. A + kiv starting at 10 is accelerated on its first segment instead. Thus the effect follows the occupied/departure station, rather than merely the gate being crossed. The response curve and exact coefficient remain open.

4. **The local-amount-only rule is not established.** In `compact20`, 50-repeat point-deposit measurements at amounts 0, 5, 10, 15, 20, 25, and 30 gave mean first-gate times 0.9996, 0.9114, 0.8396, 0.7801, 0.7295, 0.6865, and 0.6492 beats (runs `run_4f9bf5ae25a7`, `run_12be45142021`, `run_0342c85f5485`, `run_a975db48c37d`, `run_9d12ced90081`, `run_63220dac573c`, `run_ab201ab17d31`). However, a broad deposit of amount 10 on stations 0–14 in the same instrument yielded a fitted traversal slope about 0.952 beats/station, while amount 30 yielded about 0.876 (300 gate observations per profile; `run_9ea8c8fd445f`, `run_6b63d1e2dd8d`). These are slower than the localized point trials despite identical sarn at the first departure station. The extended profiles differ in background and total sarn; this is evidence to test spatial-context and circuit-size effects, not proof of a particular nonlocal law. A span profile with amount 10 at stations 0–29, in contrast, gave intervals near 0.83 beats over the observed gates (`run_fe3e6e59fbc7`).

5. **Opposing kivs pass through one another in the tested case.** Kivs released at stations 5 (+) and 15 (−) on `compact20` approached and crossed near the midpoint at about 5 beats. Their subsequent gate records continued in their original directions, without a visible reflection or stoppage (run `run_49556be5029b`). More collision configurations should be tested before generalizing.

## Conclusions and testable claims
1. In empty conditions, a kiv’s local traversal time is approximately one beat per station in either direction, and a kiv continues around a compact closed circuit.
2. Positive point sarn at a departure station reduces local kiv travel time; tests should measure the response function, direction symmetry, and dependence on neighboring sarn.
3. In the tested cases sarn remains at its deposited stations within gauge resolution, including after a kiv passage.
4. The opposing kivs in run `run_49556be5029b` passed through without an observed change of direction; test collisions at different phases and with sarn.
5. The differing localized and extended-profile observations should be resolved by comparing identical sarn profiles on instruments of different sizes, with matched locations and repeated measurements.

The instrument `compact20` (full 20-station window) was built in this work to make full-ring trajectories observable. No exact executable theory is proposed because the measured response to sarn profiles is not yet captured by a single tested law.
