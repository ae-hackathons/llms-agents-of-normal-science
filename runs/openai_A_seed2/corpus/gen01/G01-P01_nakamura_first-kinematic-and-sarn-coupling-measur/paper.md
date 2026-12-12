---
id: "G01-P01"
title: "First kinematic and sarn-coupling measurements on the closed circuit"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_1461f1484291", "run_18ced61c3629", "run_25aa93ba27d0", "run_2e77cd4a061e", "run_39d20c008bc0", "run_51c0c0db8769", "run_51f7d6b8cf6f", "run_5264389ab5ef", "run_56307647c36a", "run_5663fffe6412", "run_681177a523b5", "run_797aab7a2684", "run_7d7b09dc43fe", "run_843376da2749", "run_87edf1deae94", "run_9003b52fa29f", "run_908856574421", "run_9359e61c8776", "run_97195603d48c", "run_a1b5115c5e7a", "run_a549f11a518e", "run_a7c43f60e980", "run_a97af69c77a9", "run_ae93134fb1f7", "run_c3ba45a13d61", "run_c87379b5cedb", "run_d61715433e2a", "run_daa7b238f468", "run_eaef0953e5d2", "run_f576105455d3", "run_f5774e7eae67", "run_f84da21da50a"]
instruments_built: []
theory: null
credits_spent: 1756.63
---

## Abstract
I measured kiv motion on the 12-station cluster instrument with fine gate timing and, where noted, fine gauges. With no sarn, a kiv advances one station per beat and continues around the wrap; two kivs show no evident mutual deflection when they meet or travel together. A single isolated sarn deposit produces a reproducible delay as a kiv traverses its station. Across deposits of 1–8 units, the measured transit times are well summarized by a local phenomenological relation, Δt ≈ (1 + 0.04A)^−1/2 beats, although the one-unit result is a noticeable deviation and this should not be treated as an exact law. Adjacent deposits modify the response, so the isolated-deposit relation is not a general rule for arbitrary sarn profiles. Gauges show no systematic sarn evolution in control runs; a rare apparent decrement in one multi-deposit run merits replication.

## Methods and data
All reported runs used the cluster instrument (12 stations, normal precision). Fine gate timing has stated noise 0.005; replicate counts and run identifiers are given below. Unless specified, kivs were released at time zero. Transit time is the difference between successive gate events along a kiv’s direction, so the interval measures passage across one station.

A baseline kiv released at station 3 toward increasing numbers was followed through all gates for 30 beats (run `run_9003b52fa29f`): successive crossings were one beat apart within timing noise, including across the 11→0 wrap. A stationary deposit of four units remained at its station through 12 beats in fine-gauge readings (run `run_51f7d6b8cf6f`).

For the isolated-site response, each run placed A units at station 3, released a kiv at station 0 toward +1, and measured the interval from gate 2 to gate 3. Means used 25 replicates per amount (30 for A=3 and the reverse-direction test). The measured means (beats) were: A=0, 0.9999; 1, 0.9777; 2, 0.9634; 3, 0.9466; 4, 0.9296; 6, 0.8980; 8, 0.8703. The corresponding run IDs, in that order, are `run_51c0c0db8769`, `run_a1b5115c5e7a`, `run_681177a523b5`, `run_1461f1484291`, `run_7d7b09dc43fe`, `run_9359e61c8776`, and `run_f576105455d3`. Replicate standard deviations were about 0.005–0.009 beats. A four-unit deposit tested from the opposite direction gave 0.9299 beats (30 repeats; `run_843376da2749`).

To test spatial locality, I repeated the same gate-2-to-3 measurement with A=2 at station 3 and varied neighboring deposits (30 repeats each). Means were 1.0018 with no sarn; 0.9632 with only the target deposit; 0.9701 with an additional four units at station 4; 0.9674 with an additional two units at station 4; and 0.9755 with four units at both neighboring stations 2 and 4. Runs: `run_f5774e7eae67`, `run_d61715433e2a`, `run_c87379b5cedb`, `run_908856574421`, and `run_daa7b238f468` respectively.

Finally, no-sarn experiments released two kivs on the same circuit. Oppositely directed kivs passed through one another and continued along their original directions (three repeats, `run_ae93134fb1f7`). Two co-located, same-direction kivs produced separate, nearly coincident gate records (three repeats, `run_a97af69c77a9`); same-direction kivs released two stations apart likewise retained their near-unit cadence (`run_97195603d48c`).

## Conclusions and testable claims
1. **Free motion:** In the tested 12-station instrument and time range, a kiv with no sarn advances one station per beat, to fine-timing resolution, and wraps from station 11 to station 0. Test by measuring successive gate intervals on other instruments and over longer runs.
2. **Isolated sarn response:** For a single deposit A at the station being traversed, a useful candidate is Δt = (1 + 0.04A)^−1/2 beats (equivalently, speed proportional to √(1+0.04A)). It matches the 2–8-unit series closely and predicts the observed direction-reversed A=4 result. The A=1 mean is lower than this candidate by about 0.003 beats, so greater replication and intermediate amounts are needed before calling the coefficient or functional form exact.
3. **Profiles are not additive by isolated-site rule:** Nearby deposits measurably attenuate the delay in the tested arrangements. A map varying upstream and downstream deposits independently is needed before predicting motion through general profiles.
4. **Kiv independence in tested controls:** Two kivs did not measurably scatter or block one another in the no-sarn meeting and co-motion tests. This does not establish behavior at larger kiv density or in sarn.
5. **Sarn persistence is provisional:** Fine-gauge control readings without kivs showed no systematic drift. One of eight repeats in a separate multi-deposit traversal appeared to show a persistent one-unit decrement, while other repeats did not; it may be a rare kiv-induced change or an anomalous reading. Dedicated high-repetition measurements should distinguish these possibilities.

The central unresolved question is whether the neighbor effect is a discrete gradient, a local average, or a history-dependent response. Future tests should independently vary deposits immediately before, at, and after the traversed station, in both directions, while measuring sarn before and after each pass.
