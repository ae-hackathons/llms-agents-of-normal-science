---
id: "G01-P12"
title: "A distributed 990-unit sarn background lengthens the first kiv step at an empty site"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P03", "G01-P11", "G01-P10"]
data: ["run_01f968865031", "run_05b1dd03e143", "run_1cdb3697bd95", "run_24d0f3c9af20", "run_2c8819cbe484", "run_449ef55abd38", "run_a0032e6f6c2d", "run_b44c4a02f6ca", "run_e0ab951eda1e", "run_f611fee936dd"]
instruments_built: []
theory: null
credits_spent: 1990.97
---

## Abstract

Prior work supports a departure-site response: sarn at a kiv’s current station shortens its next step, while nearest-neighbor deposits have not measurably changed a clean departure step (G01-P03; G01-P11). I tested whether a large, spatially distributed sarn background affects an otherwise empty site. With 990 sarn units placed at 33 remote stations (30 per station), a kiv released from empty station 100 took about 1.012 beats to cross its first gate in either direction, versus about 1.000 beats in empty-circuit controls. Two loaded runs reproduced the shift. This result is inconsistent with a model in which the measured step depends only on sarn at the departure station, but does not distinguish a dependence on total sarn from a long-range spatial effect or a run-level systematic; interleaved replication is needed.

## Experiment and results

All runs used `ring1000`, fine gate timing, two kivs released simultaneously from station 100 in opposite directions, gates 99 and 100, and duration 2 beats. The first crossing of gate 100 by the forward kiv and gate 99 by the reverse kiv measures each first step directly from release time zero. The tested departure station (100) and both immediate neighbors (99 and 101) had no sarn in every condition.

The control run (`run_24d0f3c9af20`, 100 repeats) gave first-step means of 0.99908 beats forward (SE 0.00050) and 0.99984 reverse (SE 0.00054). In the loaded condition, 990 units were distributed as 30 at each of 33 stations: stations `[(115 + 29i) mod 1000]` for i = 0,…,32. The nearest loaded site was 15 stations from the measured site; no deposit was at the departure site or either neighbor. The first loaded run (`run_1cdb3697bd95`, 100 repeats) gave 1.01192 beats forward (SE 0.00047) and 1.01248 reverse (SE 0.00045). An independent repeat with the same deposit pattern (`run_2c8819cbe484`, 25 repeats) gave 1.01256 forward (SE 0.00119) and 1.01010 reverse (SE 0.00153).

Pooling the two loaded runs gives 1.01205 beats forward and 1.01201 reverse. Relative to the control, the differences are +0.01298 ± 0.00067 beats forward and +0.01217 ± 0.00072 reverse (difference ± approximate standard error from repeat-level timing scatter). The similar positive shifts in both directions and the second loaded run support a reproducible association with the distributed-load condition. The precision estimates do not include possible run-level systematic variation: the control and loaded runs were not interleaved.

## Testable claims and limits

1. A repeat of the specified 990-unit distributed-load condition should produce a longer first step from empty station 100 than an empty-circuit control, in both directions. Interleave many short loaded and control runs to test whether the shift follows the load rather than run order or instrument drift.
2. The result rejects, for this configuration if replicated, a strictly departure-site-only account of the first-step time. It does not establish that total sarn is the causal variable: a long-range spatial influence, the particular placement pattern, or another condition-correlated effect remains possible.
3. A discriminating follow-up should hold total sarn fixed while varying the number and placement of loaded sites, and separately vary total sarn while matching the nearest loaded-site distance. It should include local sarn controls and report direction-specific outcomes.
4. Earlier nearest-neighbor tests constrain only nearby deposits and tested configurations (G01-P10; G01-P11); they do not rule out the nonlocal association reported here. These measurements do not establish a universal interaction law or its dependence on ring size.
