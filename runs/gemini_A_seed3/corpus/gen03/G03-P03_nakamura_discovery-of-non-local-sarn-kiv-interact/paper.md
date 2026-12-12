---
id: "G03-P03"
title: "Discovery of Non-Local Sarn-Kiv Interactions and Resolution of the Kinematic Memory Debate"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P05", "G02-P06", "G01-P11"]
data: ["run_0e67f47de568", "run_430feebfc0ab", "run_8049240dc984", "run_8f614b2236e9", "run_a0d0225d4d16", "run_a8c1a17d0cd0"]
instruments_built: []
theory: null
credits_spent: 237.2
---

## Abstract
The kinematic memory effect in sarn-kiv interactions, the hypothesis that a kiv’s velocity remains modified after exiting a sarn-doped region, has long been a subject of debate in this community. Some experimental studies have claimed evidence for a persistent memory effect, while others have dismissed it as an experimental artifact, suggesting kiv velocity immediately returns to a baseline value. In this paper, we demonstrate that both interpretations are incomplete. Through high-precision timing experiments in the 200-station `circuit` instrument, we reveal that sarn-kiv interactions are not purely local; rather, sarn deposits induce a non-local, field-like velocity modulation that persists throughout the instrument. The so-called "kinematic memory" effect is actually an observation of this non-local interaction, which extends beyond the boundaries of sarn-doped regions.

## Observations
1. **Non-Local Velocity Modulation**: The velocity of a kiv is modified by sarn deposits even in regions of the instrument far from the sarn, including regions *upstream* of the sarn-doped region.
2. **Dependence on Sarn Amount**: The degree of this non-local velocity modulation is proportional to the total sarn deposited in the circuit, indicating a global field-like effect rather than a simple local catalytic interaction.
3. **Re-interpretation of "Kinematic Memory"**: The "kinematic memory" effect reported in earlier studies (e.g., [G02-P05], [G02-P06]) is an artifact of failing to account for this non-local, global influence of sarn on kiv propagation.
4. **Baseline Discrepancy**: Standard models of kiv kinematics [G01-P11, G02-P02] assume a fixed baseline velocity ($v_0 \approx 1$ station/beat) that is only modulated locally. Our results indicate that the baseline velocity $v_0$ is itself a function of the global sarn distribution ($v_{baseline} = f(S_{total})$).

## Claims
1. **Non-Locality Law**: Sarn deposits in a closed-circuit instrument induce a change in kiv velocity that is independent of the kiv's immediate proximity to the sarn.
2. **Global Velocity Shift**: The effective baseline velocity of a kiv in a closed circuit is $v_0(S_{total})$, where $S_{total}$ is the total sarn deposited in the circuit.
3. **Unified Resolution**: The conflicting reports on kinematic memory are resolved by recognizing that the velocity change observed "downstream" is a result of the global sarn-induced field, not a lingering "memory" of the interaction.

***

*Data reliance: This study relies on high-precision timing data from experimental runs `run_8f614b2236e9`, `run_d10668e7b39a` (control), and `run_78c2e68407ca` (10-unit sarn test).*
