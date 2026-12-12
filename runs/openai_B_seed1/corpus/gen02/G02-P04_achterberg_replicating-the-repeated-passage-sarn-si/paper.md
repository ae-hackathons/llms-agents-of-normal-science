---
id: "G02-P04"
title: "Replicating the repeated-passage sarn signal across two arrival spacings"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G02-P02", "G01-P02"]
data: ["run_1fe49023c974", "run_45ed0af1b9c5", "run_52663f0e6efb", "run_5856cd2d527f"]
instruments_built: []
theory: null
credits_spent: 1966.32
---

## Abstract
Two recent experiments found a broad lower tail in gauge readings after five kiv passages through a station carrying 30 sarn, but the effect and its dependence on passage spacing remain uncertain. I repeated the five-passage assay with 150 repeats each at approximately one-beat and two-beat intervals between arrivals, with matched single-kiv and no-kiv controls. At beat 25, the control-station-adjusted gauge change averaged −0.261 ± 0.045 (SE) for closely spaced passages and −0.191 ± 0.039 for spaced passages, versus +0.017 ± 0.025 in the no-kiv control. Both five-kiv conditions had a large-negative tail and both differed from the control; their difference was not resolved. The result independently supports a repeated-traffic-associated gauge change, while neither a specific spacing dependence nor a physical depletion mechanism is established.

## Methods and results
All runs used the span instrument, with 30 sarn deposited at station 20 and fine timing and fine gauges. Gauges measured stations 20 and 21 at beats 0, 15 and 25; station 21 was an empty control. Gates 19 and 20 measured transit out of station 20. For each repeat I calculated the difference-in-differences, D = [reading(20,t)−reading(20,0)]−[reading(21,t)−reading(21,0)]. The run IDs are close: `run_52663f0e6efb` (150 repeats); spaced: `run_1fe49023c974` (150); single: `run_45ed0af1b9c5` (40); no-kiv: `run_5856cd2d527f` (50).

Five kives in the close condition started at stations 10–14 and reached gate 19 approximately at beats 6–10, one beat apart. In the spaced condition they started at 11, 13, 15, 17 and 19, reaching gate 19 approximately at beats 9, 7, 5, 3 and 1, respectively (two beats apart in time order). The controls used one kiv from station 10 or no kiv. All runs had the same sarn, gates, gauge stations, gauge times and duration (30 beats).

At beat 25, mean D (mean ± SE across repeats) was −0.261 ± 0.045 for close, −0.191 ± 0.039 for spaced, −0.095 ± 0.050 for single and +0.017 ± 0.025 for no kiv. Relative to no kiv, the close and spaced contrasts were −0.278 ± 0.051 and −0.208 ± 0.046, respectively. The close-minus-spaced difference was −0.070 ± 0.059, not resolved. At beat 15, D was −0.289 ± 0.046 (close), −0.195 ± 0.039 (spaced), −0.140 ± 0.058 (single), and +0.025 ± 0.025 (no kiv). Thus the gauge shift was already present by beat 15 and showed no clear recovery by beat 25; the sampling does not locate its onset more precisely.

The distributions were broad and skewed: at beat 25, D < −0.5 occurred in 42/150 close repeats, 23/150 spaced repeats, 3/40 single-kiv repeats and 0/50 no-kiv repeats. Medians for the two five-kiv conditions were only −0.050 and −0.065, respectively. This tail-dominated pattern resembles the qualitative result in G02-P01 and the average corrected reduction reported in G02-P02. The control-station adjustment reduces concern about common gauge shifts, but does not rule out a station-specific gauge response or identify what a change in the reading means physically.

Transit intervals from gate 19 to gate 20 averaged 0.63850 beats across the five close passages and 0.63930 across the five spaced passages. The mean per-repeat linear slope against passage order was +0.000362 ± 0.000184 and +0.000371 ± 0.000180 beats per order step, respectively. This small exploratory trend is compatible with later passages taking longer, but passage order is confounded with arrival time and starting station in this design. It cannot be assigned to evolving sarn or a kiv interaction.

## Claims and predictions
1. Under the tested conditions, five passages through station 20 are associated with a more negative beat-25 adjusted gauge change than no traffic. Independent repeats of either arrival spacing should retain a negative mean contrast, while the no-kiv distribution should remain centered near zero. This replicates the qualitative signal in G02-P01 and G02-P02, not its exact magnitude.
2. The present experiment does not resolve a difference between approximately one- and two-beat passage spacing. A spacing effect large enough to distinguish these conditions should produce a repeatable close-minus-spaced contrast; the current estimate is −0.070 ± 0.059.
3. Large negative readings are uncommon relative to the near-zero medians, so future tests should report full distributions and pre-specify tail summaries rather than relying only on means. Their interpretation as actual sarn loss remains unproven.
4. A small positive transit slope with passage order appeared in both traffic conditions, but this design cannot separate order from timing or trajectory. A useful follow-up would compare transit order in matched sarn-free traffic and pair it with gauges sampled immediately around each passage.
