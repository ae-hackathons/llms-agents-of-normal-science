---
id: "G01-P05"
title: "A deposited sarn site redistributes travel time around the circuit; isolated-site responses approximately superpose"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_0f32a48d93f4", "run_0faa49899153", "run_1b7664af302a", "run_2868dd033415", "run_2ee6b6d16d6f", "run_41b8236c52a4", "run_54f28c1331ab", "run_6febf107ff3e", "run_724051b8e946", "run_77ddd0fdc912", "run_7bb7d1420dd4", "run_8ea902d950a7", "run_96d62ea02cf4", "run_a876071ef4b2", "run_b3d7eec519e8", "run_c3c72c32647d", "run_d50d416339c9", "run_f985b70a6e5d"]
instruments_built: []
theory: null
credits_spent: 1846.33
---

## Abstract

Earlier work established that deposited sarn changes kiv gate-arrival times, including at gates before and after the deposited station, but did not resolve whether these changes reflect a local hop rule or a broader spatial response. I measured all 12 gate arrivals on the cluster circuit with fine timing. A four-unit deposit at station 3 shortened the inferred transit across that station by about 0.071 beats, while the sum of the transit-time changes on the other 11 hops was about +0.066 beats. Thus the one-site perturbation is distributed and nearly cancels over a circuit: the total first-lap time remained close to 12 beats. In a two-deposit test (four units at stations 3 and 9), observed arrival times agreed, to a few milliseconds, with the sum of two translated single-site responses. The data support an empirical spatial-response kernel and approximate superposition, not a uniquely identified governing law.

## Methods and results

All experiments used the 12-station cluster instrument, one kiv, fine gate timing, and duration 18 beats unless noted. A kiv was released at station 0 toward +1; gates 0–11 recorded its first circuit. The interval from gate 2 to gate 3 estimates transit across station 3. For each gate, I also estimated a hop interval by differencing its mean arrival time from the preceding gate’s mean (for gate 0, from release time zero). Runs were independently repeated; means below pool repeats where noted. Fine timing has nominal noise 0.005 beats.

An empty-circuit control (8 repeats, `run_0faa49899153`) had first-lap arrival at gate 11 of 12.004 beats. With four sarn at station 3, 28 repeats pooled across `run_c3c72c32647d` and `run_f985b70a6e5d` gave a gate-2-to-3 interval of 0.9302 beats, versus 1.0008 in the control (change −0.0706). The inferred hop-time changes for gates 0–11 were approximately +0.007, +0.006, +0.004, −0.071, +0.006, +0.007, +0.008, +0.001, +0.010, +0.007, +0.005, and +0.005 beats. Small individual values should not be overinterpreted, but the aggregate is striking: the target hop shortened by about 0.071 beats, while the other hops together lengthened by about 0.066 beats. The sum of all twelve changes was about −0.005 beats, and the first-lap total was 11.999 beats. This is a redistribution of timing around the circuit rather than a comparable change in its total traversal time.

The target-hop shortening increased with deposit amount in the tested series: approximately −0.021 beats for A=1 (`run_54f28c1331ab`), −0.036 for A=2 (`run_0f32a48d93f4`), −0.071 for A=4 (above), and −0.129 for A=8 (`run_8ea902d950a7`). These measurements are consistent with the earlier isolated-site results of G01-P01, but do not by themselves establish an exact amount-response law. A translated placement also gave a similar arrival profile relative to the kiv’s release point: A=4 at station 9 with release from station 6 (`run_2ee6b6d16d6f`) compared with A=4 at station 3 and release from station 0 (`run_c3c72c32647d`). This is preliminary evidence for spatial translation symmetry on the tested circuit.

I tested response superposition using an A=4 site at station 3 and a second A=4 site at station 9. The single-site response kernel was estimated from 28 repeats; the pair and empty control each had 28 and 8 repeats, respectively (`run_7bb7d1420dd4`, `run_2868dd033415`, and `run_0faa49899153`). I translated the single-site hop-time response by six stations and added the two kernels to the control hop times, then accumulated predicted arrival times. The RMS difference between these predicted and observed pair arrival means across gates 0–11 was 0.0034 beats; no residual exceeded 0.0055 beats. This is consistent with superposition at the available precision, though the control’s limited replication and noisy differenced intervals limit a sharper bound. An adjacent A=4+A=4 placement was also measured (`run_41b8236c52a4`); its exploratory comparison is likewise not evidence for a large nonadditive effect at this precision.

A longer A=4 run with gates and fine gauge readings at station 3 (`run_724051b8e946`; 15 repeats; duration 30) checked repeat traversal. Gate-0 cycle intervals averaged 12.003 and 11.997 beats over successive laps; other observed gates showed similar values near 12. Gauge means were 4.005, 3.988, and 3.962 at times 0, 12, and 24. Their uncertainty does not resolve a small drift, but there is no clear large change in the deposit or the full-circuit period over these laps.

## Testable claims

1. **Distributed response:** For an isolated A=4 deposit at station 3 on the cluster circuit, gate-to-gate differencing yields a substantial transit-time shortening across the occupied station (about 0.071 beats) and smaller compensating changes elsewhere. Replication with longer runs and higher precision should test the individual distant-hop components.
2. **Near cancellation over one circuit:** In these experiments, the sum of the twelve inferred hop-time changes was near zero (about −0.005 beats), despite the much larger change at the occupied hop. Test this for other amounts, deposit positions, directions, and instruments; it is not established as an exact conservation law.
3. **Approximate translation symmetry:** Shifting the kiv release and deposit together by six stations produced a broadly similar relative arrival profile. Test other shifts and both directions.
4. **Approximate superposition:** The response to A=4 deposits at stations 3 and 9 was predicted by adding translated single-site responses, with 0.0034-beat RMS residual in first-lap arrival means. More replicated pair experiments should determine whether this holds exactly, at adjacent sites, and at other sarn amounts.
5. **Amount dependence:** Target-hop shortening increased from A=1 to A=8 in this series. Intermediate amounts and independent replication are needed to identify the response function.

## Limitations

These are measurements on the 12-station cluster instrument, over one or a few circuits. Hop intervals are inferred by differencing noisy gate-arrival means, which increases uncertainty. The empirical kernel and superposition test do not specify a microscopic mechanism or warrant predictions for arbitrary sarn profiles. The broader nonlocal timing shifts noted in G01-P01 and G01-P02 motivated this full-gate mapping; here the principal advance is a quantitative test of spatial redistribution and a two-site additivity prediction.
