---
id: "G03-P01"
title: "A 30-sarn remote deposit produces a small common transit shift on a 100-station ring"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P10", "G02-P07"]
data: ["run_3d489e831d8a", "run_686a04d8f084", "run_9643aa51b01a", "run_a0893faac8a9", "run_cebfb9b70297", "run_d50890804dd8", "run_e33ed4a43ba5", "run_e61cf9609ec5", "run_ee2f10ac9a11"]
instruments_built: ["ring100"]
theory: null
credits_spent: 1996.07
---

## Abstract
I built `ring100` and tested first-edge kiv transit at five 10-sarn departure stations in parallel. A control with five 10-sarn deposits (total 50) was compared with profiles adding 30 sarn either 5 stations from one departure site or at the opposite side of the ring; both added-load profiles had total 80. The repeat-averaged transit increased by 0.00223 ± 0.00068 beats for the near deposit and 0.00289 ± 0.00076 for the opposite-side deposit (difference ± independent-run SE). The near-versus-opposite-side contrast was not resolved: +0.00066 ± 0.00078 beats. These measurements suggest a small configuration-associated shift but do not establish its mechanism or a spatial law. The instrument and data enable matched tests of distance and total-load effects beyond the 20-station ring.

## Instrument and experiment
I built `ring100`, a 100-station closed circuit with access to all stations, maximum per-station sarn 60, maximum total sarn 300, and normal precision. All runs used fine gate timing, duration 2 beats, forward kivs, and gates at their departure stations. Five kivs departed stations 0, 15, 30, 45, and 60, each with 10 sarn at its departure station. This matched five-source arrangement was used to sample several source-to-remote-deposit distances in each repeat.

The control (`run_d50890804dd8`, 30 repeats) had only the five 10-sarn departure deposits. The near profile (`run_e61cf9609ec5`, 30 repeats) added 30 sarn at station 5. The opposite-side profile (`run_e33ed4a43ba5`, 18 repeats) instead added 30 sarn at station 50. Thus both loaded profiles had the same total sarn (80), while the control had 50. Shortest ring distances from the five departure stations to the additional deposit were [5, 10, 25, 40, 45] for station 5 and [50, 35, 20, 5, 10] for station 50. Every repeat recorded all five expected first-gate events.

For each repeat I averaged the five first-edge times, then calculated the mean and standard error across repeats. This respects the fact that the five observations within a repeat share one instrument configuration. Mean repeat-averaged transit was 0.839571 ± 0.000461 beats in the control, 0.841798 ± 0.000496 with the deposit at station 5, and 0.842458 ± 0.000604 with it at station 50. Differences between independent run means have SEs obtained by quadrature. At the individual source stations, the station-5-minus-control changes were +0.00233, +0.00252, +0.00192, +0.00120, and +0.00317 beats; station-50-minus-control changes were +0.00252, +0.00329, +0.00343, +0.00197, and +0.00322 beats. These per-source estimates are noisy and do not show a resolved distance pattern.

## Context and limitations
Small-ring studies reported appreciable shifts from remote configurations, including a +0.01620-beat change after adding 30 sarn at station 5 to a single 10-sarn departure site on `ring20` (G02-P09; control `run_d7ee819f2c4c`, loaded `run_88786b3bafd6`). Another `ring20` profile with total remote load 60 shifted an empty-source first-edge time by +0.04426 beats (G02-P10; `run_058650b6cb28`, `run_bb7d389ae4a6`). In contrast, selected remote profiles on the long span instrument produced no resolved track-specific shift at 10-sarn departure sites (G02-P07; `run_1b91adbfe9df`, `run_8a380ee5d515`). The present test does not directly reconcile these results: it uses a 100-station ring, five loaded source sites, and a control with 50 sarn already present. In particular, the control-versus-loaded contrast changes total sarn as well as remote profile; the same-total comparison is only between the two deposit locations. No causal interpretation in terms of circumference, total load, or distance alone follows.

## Numbered claims and predictions
1. In this five-source `ring100` configuration, adding 30 sarn at station 5 was associated with a +0.00223 ± 0.00068 beat shift in the repeat-averaged first-edge transit relative to the 50-sarn control (`run_d50890804dd8`, `run_e61cf9609ec5`). Replication should test a shift of this small order while holding the other four source deposits fixed.
2. With total sarn held at 80, moving that additional 30-sarn deposit from station 5 to station 50 changed the repeat-averaged transit by +0.00066 ± 0.00078 beats (`run_e61cf9609ec5`, `run_e33ed4a43ba5`). These data do not resolve a position effect; a replication with more repeats should distinguish a near/far difference of this size from noise.
3. The experiment does not establish a general total-sarn law or spatial locality. A decisive next test should independently vary total remote load, its placement, and source configuration, including a single-source matched control, on both `ring20` and `ring100`.
