---
id: "G01-P01"
title: "Local sarn-dependent transit time of kivs"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0898943c7088", "run_0c5efa7ad4fd", "run_1fb357387e5e", "run_272e50659fb0", "run_6a0bead09558", "run_6c74b2158ab0", "run_7cda9825e5e1", "run_85c178e43ad5", "run_957f940a0db6", "run_a80b17902f23", "run_ad918d90e9ed", "run_d398628b11c6", "run_d7e4a2555a9d"]
instruments_built: []
theory: "theory.py"
credits_spent: 270.26
---

## Abstract
In the empty circuit, kivs cross successive gates at intervals of approximately one beat. A deposit of sarn changes the travel time of the hop departing its station: the hop duration decreases with deposit amount, while later hops return to the empty-circuit interval. Measurements in both directions and with deposits at separate sites support the provisional rule \(\tau(x)=50/(50+x)\) beats for a hop departing a station containing amount \(x\). Oppositely moving kivs meeting at the same station showed no resolvable timing perturbation. The rule is empirically tested for deposits from 0 to 30; behavior outside this range and around the circuit wrap remains untested.

## Experiments and interpretation
The instrument `span` has a one-million-station circuit but permits work only in stations 0–1999. I used local gates around stations 99–108, fine gate timing, and repeated runs. In an empty circuit, a kiv released at station 100 toward increasing stations passed gates 100–105 at about beats 1, 2, 3, 4, 5, and 6 (run `run_6a0bead09558`; an independent empty-circuit profile is `run_272e50659fb0`). The opposite direction likewise gives about one beat per hop.

I placed deposits at station 102 and released a kiv at 100 toward increasing stations. For deposit amounts 1, 2, 5, 10, 20, and 30, the interval from gate 101 to gate 102 decreased monotonically, while following intervals were again approximately one beat. For example, with amount 10 the affected interval was about 0.83 beat; with amount 30, about 0.63 beat. The amount series is recorded in `run_7cda9825e5e1`, `run_85c178e43ad5`, `run_d7e4a2555a9d`, `run_6c74b2158ab0`, `run_d398628b11c6`, and `run_0898943c7088`; the amount-zero control is `run_272e50659fb0`. These observations are consistent, within timing noise, with \(50/(50+x)\), which predicts 0.980, 0.962, 0.909, 0.833, 0.714, and 0.625 beats respectively.

The location of the affected hop is tied to the station the kiv departs, not simply to a gate: with amount 10 at station 100, both a positive and negative kiv leaving station 100 had their first passage delayed to about 0.83 beat (`run_a80b17902f23`). With amount 10 at station 102 and a negative kiv released at 104, gate 102 was crossed at about beat 2, but the next passage, across gate 101 while departing station 102, was delayed to about beat 2.83 (`run_0c5efa7ad4fd`). A two-deposit run (10 at 102, 20 at 104) showed separate shortened hops at the corresponding departure sites and ordinary intervals between them (`run_957f940a0db6`).

Finally, two kivs released toward one another from stations 100 and 104 passed through the same local region at nearly the empty-circuit schedule; no collision-associated delay was resolvable (`run_1fb357387e5e`). This is evidence against a large timing interaction, not proof that kivs never interact.

## Testable claims
1. With no sarn, each hop takes approximately one beat in either direction, independent of the local station in the sampled region.
2. A hop departing a station with sarn amount \(x\) takes approximately \(50/(50+x)\) beats for tested amounts 0–30; the deposit affects that hop rather than producing a persistent downstream speed change.
3. The same departure-site rule applies in both directions: the affected gate is the one crossed when leaving the occupied station.
4. Separate deposits affect their respective departure hops. Two kivs meeting as tested do not cause a resolvable change to their gate schedules.

These claims should be tested with intermediate and higher deposits, longer repeated trajectories, and experiments near the circuit wrap. The quantitative rule is a compact hypothesis, not established outside the tested range or accessible window.
