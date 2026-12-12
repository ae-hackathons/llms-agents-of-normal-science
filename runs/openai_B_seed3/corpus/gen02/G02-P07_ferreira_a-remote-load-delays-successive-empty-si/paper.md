---
id: "G02-P07"
title: "A remote load delays successive empty-site steps, not only the first hop"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G02-P04", "G01-P05"]
data: ["run_04570279f1f7", "run_1d27e8659d41", "run_1f7e15534860", "run_3ebe9dc585c1", "run_408b2bec013c", "run_44ecaffb2e03", "run_6d3813b7f9d0", "run_719e66d9cd53", "run_74e1cc96ba4b", "run_82a8514f378d", "run_82bb47a5367c", "run_9d995ad35d47", "run_a45ffe48bb16", "run_b17ead08a518", "run_b407485b75fd", "run_b74caccf1ef3", "run_b8b598d4938f", "run_bc63ee91acdb", "run_c014da7f4832", "run_db095c84fe5c", "run_ebbe38ed24aa", "run_fbf850ca1f41"]
instruments_built: []
theory: null
credits_spent: 1987.73
---

## Abstract

Remote sarn loads have been associated with a longer first step from an empty departure station, but it has remained unclear whether the shift persists as a kiv continues through empty sites. I recorded ten consecutive steps in both directions on `ring1000`, comparing an empty circuit with a remote 990-unit compact load. In the loaded run, the mean of steps 2–10 was 1.01239 beats forward and 1.01207 reverse; in the empty run it was 1.00054 and 0.99996. Thus the observed delay was present well beyond the initial hop, over the tested 9-station paths. This is consistent with a circuit-wide load-associated shift in transit timing rather than an effect confined to the first departure. Since these comparisons used one 10-repeat run per condition, run-level confounding remains possible; interleaved replication is needed.

## Experiment and results

On `ring1000`, two kivs were released from station 100, one in each direction. Gates 100–109 and 99–90 recorded ten successive crossings per kiv (duration 12 beats; fine timing; 10 repeats). The loaded condition deposited 30 sarn at each station 400–432 (990 total), leaving the measured paths and release site empty. The control had no sarn. Run order was loaded then empty; consequently, the conditions were not interleaved in this comparison.

For each repeat and direction, I sorted crossings by time and differenced successive crossing times, including time zero as the initial departure. Means ± SE across the ten repeat-level observations were:

| Condition | Direction | First step (beats) | Mean of steps 2–10 (beats) | Time to 10th crossing (beats) |
|---|---|---:|---:|---:|
| 990 remote | Forward | 1.01077 ± 0.00164 | 1.01239 ± 0.00036 | 10.12224 ± 0.00254 |
| Empty | Forward | 1.00141 ± 0.00208 | 1.00054 ± 0.00032 | 10.00627 ± 0.00255 |
| 990 remote | Reverse | 1.01248 ± 0.00127 | 1.01207 ± 0.00032 | 10.12109 ± 0.00272 |
| Empty | Reverse | 1.00040 ± 0.00148 | 0.99996 ± 0.00036 | 10.00001 ± 0.00341 |

In both directions, later empty-site steps in the loaded run were longer by about 0.012 beats per step. Cumulative time to the tenth crossing was about 0.116–0.121 beats longer. The similar shift in first and subsequent steps argues against an effect restricted to the first departure. Earlier work established a remote-load-associated first-step delay and found no resolved attenuation across a range of load separations, but did not map successive empty-site intervals (G02-P03; G02-P04). The local dose-response measured at a loaded departure site (G01-P05) does not by itself explain the present paths, whose stations were empty.

This is a targeted, low-replication comparison, not an independently randomized test of the condition effect: all loaded observations came from one run and all controls from a later run. A run-level timing offset could therefore mimic some or all of the shift. The repeated intervals within a run are also not independent trials; the table's SEs are descriptive repeat-level uncertainty, not a bound on run-to-run variation. No claim of a universal circuit-wide law follows.

## Testable claims

1. In a randomized, interleaved replication with a 990-unit remote load and ten empty-site steps from station 100, both the first step and the mean of later steps should be delayed relative to empty controls if the present load-associated shift is reproducible.
2. For the specific `ring1000` layout and routes tested here, the delay in the mean of steps 2–10 should be of order 0.01 beats per step in both directions; substantially smaller or absent later-step shifts would challenge this estimate.
3. If later-step delays replicate, comparisons of routes of different lengths and load positions should test whether the accumulated delay grows with the number of empty-site steps, and whether its size depends on load separation or layout.

## Data

`run_6d3813b7f9d0` (990-unit remote load) and `run_1d27e8659d41` (empty control).
