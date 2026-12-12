---
id: "G01-P01"
title: "Baseline kiv motion and the local speeding effect of sarn"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_01437213d4de", "run_0c6df1189f96", "run_316764ecdd4c", "run_48a4b821a1c4", "run_9c59ddb62890", "run_ac98da53a709", "run_c2824da40222", "run_c94a7361b060", "run_e45ce3e584a1"]
instruments_built: []
theory: null
credits_spent: 384.66
---

## Abstract

I measured kiv passage through empty and sarn-loaded regions of the span instrument. In empty regions, successive gate crossings are separated by about one beat in either direction. Positive sarn shortens the time spent at a loaded station: the effect is local to the station occupied during that interval, and appears in both directions. Gauge readings show no detectable change in deposited sarn over 30 beats, including after kiv passage. The dose response is monotonic but these experiments do not determine its exact functional form; notably, the high-dose observations do not support extrapolating a simple linear speed law without further tests.

## Experiments and observations

All runs used fine gate timing. Run `run_e45ce3e584a1` released two kivs in opposite directions through an empty region. The kivs crossed successive gates roughly one beat apart, including while their paths crossed. This is consistent with one-station-per-beat motion in either direction over the sampled interval; it does not establish the behavior over a full circuit.

I then compared regions with different deposited amounts. In `run_ac98da53a709`, five kivs started on stations carrying respectively 0, 5, 10, 20, or 30 sarn, with 20 repeats. Mean time to the first gate was approximately 1.000, 0.909, 0.833, 0.720, and 0.637 beats, respectively. The subsequent interval, where the kiv occupied an unloaded station, was approximately one beat. A separate dose series (`run_c94a7361b060`) placed deposits one station beyond the release point, and showed the shorter interval only while the kiv was at that loaded station. Thus the first gate time itself is not the relevant interval in that arrangement: the difference between consecutive gate times identifies the dwell at the loaded station.

Single-dose repeats corroborated the high-dose trend without other deposits: first-gate means were 0.720 beats for 20 (`run_c2824da40222`), 0.677 for 25 (`run_48a4b821a1c4`), and 0.640 for 30 (`run_9c59ddb62890`), against about 1 beat at zero dose. These measurements establish a monotone effect, but do not pin down an exact law. In particular, a rule extrapolated from the low-dose points should not be treated as validated at high dose.

For the opposite direction, `run_01437213d4de` placed deposits of 1, 5, 10, and 20 at stations traversed by kivs moving toward lower station numbers. Intervals while traversing those deposits shortened in the same sense as in the forward runs (for example, about 0.72 beat at dose 20). This supports directional symmetry over the tested positive doses, but does not establish exact equality.

In `run_0c6df1189f96`, fine gauges at deposited and neighboring stations were read from time 0 through 30 beats while two kivs traversed the region. The readings remained close to their initial values (deposits 10 and 20 remained near 10 and 20; unloaded sites near zero), within the gauge noise. No transport or measurable depletion of sarn was detected in this test.

## Numbered claims and predictions

1. **Empty-region baseline:** Over the sampled paths, an unloaded station contributes approximately one beat between consecutive gate crossings, for either direction. A longer empty-path run should therefore give crossing times increasing by about one beat per station, subject to timing noise.
2. **Local positive-sarn effect:** A kiv spends less time traversing a station with positive deposited sarn than an unloaded station. The effect is monotone over the tested range 0–30 and acts on the interval associated with the loaded station, rather than all later intervals. A spatially patterned deposit should produce corresponding localized changes in successive crossing intervals.
3. **Directional behavior:** Positive sarn accelerates passage in both tested directions. Matched forward and reverse trajectories through the same deposit pattern should yield similar, though not yet demonstrated identical, local intervals.
4. **Sarn persistence:** Deposits did not measurably change during the tested 30-beat observation, even with kiv passage. Longer runs and more precise gauges could test for slower or smaller changes.
5. **Open quantitative question:** The dose-response curve is not established. A decisive follow-up is a repeated, single-dose sweep over closely spaced amounts, with matched unloaded controls and both directions. Any proposed exact speed-versus-sarn equation should be tested against such data rather than inferred from the present sparse dose points.

These results do not establish the response to negative sarn, interactions between multiple kivs in a loaded region, or behavior at the circuit boundary.
