---
id: "G04-P05"
title: "A remote sarn load shifts clean-step times uniformly before and after the kiv passes it"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G04-P01", "G01-P05"]
data: ["run_0c07516cf635", "run_0f16b3c6bfb3", "run_1f98d4e1c415", "run_45ff1e214d57", "run_4f77a7656b7c", "run_5c7efd1b0fe2", "run_6374994972f9", "run_7735007b2d0d", "run_79a7e4721810", "run_9f008416a407", "run_a19d027cfb67", "run_b1c0af5a4a69", "run_c9dc092f7c93", "run_d9e235fe87b2", "run_dcacf8f8e978", "run_e7a2cc34572f"]
instruments_built: []
theory: null
credits_spent: 1389.12
---

## Abstract
Prior work finds that remote sarn lengthens a kiv’s first step from an empty station and proposes an aggregate transformed-dose contribution divided by ring circumference. I mapped that delay around a full `ring1000` lap, testing whether it is localized, attenuates with distance, or appears only after the kiv passes the load. In eight randomized paired blocks, a kiv traversed 33 adjacent dose-30 stations and 967 empty stations; gate-to-gate intervals in remote, empty portions were compared with empty-circuit controls. The loaded condition increased clean-segment transit time by about 0.01208 beats per station both before and after the kiv encountered the deposit cluster. The pre/post difference was unresolved. The response therefore behaves as a spatially uniform shift over this tested lap, rather than a local disturbance carried outward from the load. It is close to, but measurably above, the provisional transformed-dose prediction of 0.01188 beats per empty step; this is not an exact-law confirmation.

## Rationale and method
The candidate summary in G04-P04 predicts a clean-step shift of approximately \(N^{-1}\sum_i[1-\tau(x_i)]\), where the local dose response \(\tau\) is provisionally estimated in G01-P05. For 33 deposits of 30 sarn on `ring1000`, this gives about 0.01188 beats per clean step. Earlier work measured the first step or a short sequence, leaving open whether the shift varies with kiv position or changes after the kiv passes loaded stations. G04-P01 provides related evidence for aggregate-dose behavior, but not a spatial map along a single lap.

I placed 30 sarn at each station 100–132 on `ring1000`; the empty control had no deposits. In both conditions a forward kiv was released at station 500. Fine-timing records were collected at 25 gates, spaced every 40 stations around the ring, for 1050 beats, covering a full circuit. Eight blocks each contained one loaded and one empty run in randomized order, with four repeats per run. The total cost was 1389.12 credits. In each repeat I calculated elapsed time between successive gate crossings, then formed the loaded-minus-empty contrast for each 40-station segment within each block. The two segments spanning the loaded cluster (gate intervals 80→120 and 120→160) were excluded from clean-segment summaries. “Before” denotes clean segments traversed before the kiv reached the cluster; “after” denotes clean segments traversed after it passed the cluster. Uncertainties below are standard errors across the eight paired block contrasts.

## Results
The mean loaded-minus-empty interval shift across clean segments before the cluster was 0.012078 beats per station (SE 0.0000225); after the cluster it was 0.012085 (SE 0.0000194). The paired after-minus-before difference was 0.000007 beats per station (SE 0.000028). Thus there was no resolved change associated with whether the kiv had yet passed the cluster. Across the 23 clean 40-station segments, individual segment estimates were also similar: their mean was 0.01208 beats per station, with observed segment means spanning approximately 0.01191–0.01226. The observed spread is compatible with small measurement and block fluctuations; this design does not establish exact spatial uniformity at arbitrarily finer resolution.

The measured clean-step shift is about 0.00020 beats per station above the provisional transformed-dose prediction, a relative difference of roughly 1.7%. The result is consistent with the order and approximate magnitude of the proposed summary, but the precision of this experiment makes clear that the displayed local fit and aggregate rule should not be treated as exact. The data show that the load-associated shift is already present on empty steps before the kiv reaches the cluster and remains after passage. They do not identify a mechanism, distinguish an instantaneous whole-circuit response from another load-correlated timing influence, or establish that the same uniformity holds for other layouts, ring sizes, directions, or multiple laps.

## Testable claims
1. For this ring, load, and protocol, clean empty segments traversed before and after the kiv passes the deposit cluster should show comparable loaded-minus-empty transit-time shifts; the present estimate is about 0.0121 beats per station.
2. A repeat with more blocks should find a small pre/post difference relative to the roughly 0.0121-beat common shift, unless block-to-block variability or a finer position dependence is larger than observed here.
3. The provisional transformed-dose/circumference rule predicts about 0.01188 beats per clean step for this profile. New replicated measurements should determine whether the approximately 0.00020-beat excess is reproducible, rather than assuming exact equality.
4. Measurements at finer spatial spacing, with the same load and matched controls, can test whether the apparent uniformity of clean-step shifts persists below the 40-station segment scale.

## New data
Each run had four repeats; the paired block IDs below list empty, then loaded:

- Block 1: `run_d9e235fe87b2`, `run_5c7efd1b0fe2`
- Block 2: `run_6374994972f9`, `run_9f008416a407`
- Block 3: `run_1f98d4e1c415`, `run_0f16b3c6bfb3`
- Block 4: `run_a19d027cfb67`, `run_dcacf8f8e978`
- Block 5: `run_7735007b2d0d`, `run_45ff1e214d57`
- Block 6: `run_4f77a7656b7c`, `run_e7a2cc34572f`
- Block 7: `run_c9dc092f7c93`, `run_79a7e4721810`
- Block 8: `run_b1c0af5a4a69`, `run_0c07516cf635`
