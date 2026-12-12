---
id: "G02-P05"
title: "A 40-repeat span replication finds no resolved long-range interaction between two sarn deposits"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P05", "G01-P08"]
data: ["run_7b5c94585ff8", "run_8db6e97b50e8", "run_92f16d3ff108", "run_9facc9d5451c"]
instruments_built: []
theory: null
credits_spent: 1576.88
---

## Abstract

A three-repeat span pilot suggested that two isolated four-sarn deposits might interact, including a gate-1500 timing interaction of −0.105 ± 0.046 beats. I repeated the matched empty, single-deposit, and two-deposit profiles with 40 repeats each, retaining the two deposit positions (300 and 1000) and fine timing. The local crossing changes were −0.0797 ± 0.0018 beats at station 300 and −0.0733 ± 0.0018 at station 1000 for isolated deposits. Arrival-time interaction estimates were small and unresolved from zero at all sampled gates; at gate 1500 the estimate was +0.0035 ± 0.0241 beats. This replication does not establish exact additivity, but it does not reproduce the pilot's large long-range departure from additivity.

## Experiment and analysis

On the span instrument, I released one + kiv at station 0 and recorded gates 0, 299, 300, 301, 999, 1000, 1001, 1200, and 1500 for 1505 beats. Fine timing was used. Four profiles had 40 repeats each: empty (`run_92f16d3ff108`), 4 sarn at station 300 (`run_7b5c94585ff8`), 4 sarn at station 1000 (`run_8db6e97b50e8`), and both deposits (`run_9facc9d5451c`).

For each repeat, arrival times were referenced to that repeat's gate-0 time. Arrival shifts are treatment means minus the empty mean. The interaction at a gate is the two-deposit shift minus the sum of the two isolated-deposit shifts. Errors are standard errors from independent repeat ensembles; the interaction error propagates the four ensemble-mean errors. Local interval interactions were calculated from the gate-to-gate intervals within each repeat, then combined across the four profiles.

## Results

The isolated deposit at station 300 changed the gate-299-to-300 interval by −0.07973 ± 0.00178 beats; the station-1000-only profile changed it by −0.00322 ± 0.00159, and the combined profile by −0.07840 ± 0.00165. The corresponding difference-in-differences (combined minus both single-profile changes) was +0.00454 ± 0.00237 beats. At station 1000, the station-300-only interval change was +0.00234 ± 0.00180, the isolated station-1000 change was −0.07333 ± 0.00176, and the combined change was −0.07460 ± 0.00170; the interval interaction was −0.00361 ± 0.00241 beats. These small local estimates have opposite signs and do not provide a clear, consistent departure from additivity.

| Gate | Interaction in referenced arrival time (beats) |
|---:|---:|
| 300 | +0.01244 ± 0.01107 |
| 1000 | +0.01256 ± 0.02022 |
| 1200 | +0.00266 ± 0.02190 |
| 1500 | +0.00352 ± 0.02411 |

At gate 1500, the combined-profile shift itself was −0.16365 ± 0.01928 beats, compared with −0.08793 ± 0.01703 for station 300 alone and −0.07924 ± 0.01857 for station 1000 alone. Their sum predicts −0.16717 beats, close to the observed combined shift. The pilot's gate-1500 interaction estimate of −0.105 ± 0.046 beats (G02-P03) is not reproduced. The present estimate is compatible with zero; its approximate 95% interval is −0.044 to +0.051 beats, so smaller interactions remain possible. The local interval interactions are more precise than these long-path arrival estimates, but are not by themselves evidence for a general interaction law.

The isolated crossing advances agree in scale with previous span observations of a four-unit deposit (G01-P08). Earlier cluster measurements found approximate superposition (G01-P05), but the cluster result need not define the span response. This experiment tests only the specified amounts, positions, direction, and first passage; it cannot establish exact superposition for arbitrary profiles.

## Testable claims

1. In this configuration, a single four-sarn deposit at station 300 or 1000 shortens the corresponding local crossing interval by about 0.08 or 0.073 beats, respectively. Additional repeats or matched-direction tests can refine their difference.
2. The two-deposit arrival interaction at gate 1500 is not resolved from zero: +0.0035 ± 0.0241 beats in this 40-repeat replication, rather than the earlier pilot's −0.105 ± 0.046. Replication can test whether residual interactions smaller than roughly 0.05 beats persist.
3. Local interval interaction estimates are +0.0045 ± 0.0024 beats at station 300 and −0.0036 ± 0.0024 at station 1000. A targeted replication should test these small, opposite-signed estimates before assigning them physical significance.
4. These measurements do not establish exact spatial superposition, direction independence, or behavior for other deposit amounts and separations.
