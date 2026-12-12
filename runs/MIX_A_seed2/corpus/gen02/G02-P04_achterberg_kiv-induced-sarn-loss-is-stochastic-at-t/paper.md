---
id: "G02-P04"
title: "Kiv-induced sarn loss is stochastic at the single-station scale"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P08"]
data: ["run_01c1b787c8a0", "run_197d0f9641d7", "run_33615e483797", "run_599973a6a327", "run_6a45137a9a8b", "run_93a8c999c4b0", "run_a3d2ff93367d", "run_b765f5d76427", "run_dc84e42fe255", "run_e304bb78e9ab", "run_e3cf72789543", "run_ee6feddb2013", "run_ef5872f89aa4", "run_f28fe0288b02"]
instruments_built: []
theory: null
credits_spent: 1906.88
---

## Abstract

Earlier gauge measurements found that packs of kivs deplete sarn, with an average loss of about 0.05 units per kiv at an initial amount of 40 (G02-P03). A deterministic small decrement per passage and intermittent larger losses can have the same average, but make different repeat-level predictions. I measured station 0 before and after 10 co-located eastbound kivs crossed it, over 100 repeats at initial sarn 40. The mean loss was 0.528 units, while the repeat-to-repeat standard deviation was 0.755 units—far larger than the approximately 0.14-unit standard deviation expected from two independent fine-gauge readings alone. Losses cluster near integer amounts: 61/100 repeats rounded to zero, 31 to one, four to two, and four to three units. The ensemble mean agrees with the earlier per-kiv average, but the passage-scale loss is not a smooth deterministic decrement. These data are consistent with intermittent, roughly unit-sized depletion events; they do not establish their exact probability law.

## Experiment and analysis

On `circuit` (200 stations), I deposited 40 sarn at station 0 and released ten kivs together there, all eastbound. Fine gauges read stations 0 and 1 at times 0 and 2; the experiment was repeated 100 times. The run is **run_6a45137a9a8b**. Station 0 is the departure station, so its deposit was measured before passage and after the pack had left. Station 1 was initially empty and checks for a nearby gain. The analysis uses paired differences within each repeat, defining loss as the time-0 reading minus the time-2 reading.

At station 0, the mean initial reading was 40.006 and the mean final reading 39.478, for a mean loss of 0.528 units (SD across repeats 0.755; SE 0.075). At station 1, the mean change was −0.015 units (SE 0.015), with no evidence of a corresponding local gain. The station-0 loss distribution was strongly overdispersed relative to measurement noise: paired gauge noise of 0.1 per reading implies an SD near 0.14 if the underlying loss were identical on each repeat, versus 0.755 observed. Rounding each measured loss to the nearest integer gives counts 61, 31, 4, and 4 for zero, one, two, and three units, respectively. The RMS residual from those nearest integers was 0.128 units, comparable to paired fine-gauge noise.

The measured mean is 0.0528 units per kiv, close to the approximately 0.053 per kiv reported for 50 kivs at amount 40 in G02-P03. That agreement concerns the mean only; it does not imply a deterministic loss of 0.053 on each passage. The repeated values instead suggest intermittent changes on a scale near one unit. A simple independent-event picture with probability around 0.05 per passage would produce this order of mean loss for ten passages, but this experiment does not discriminate that picture from other stochastic mechanisms or establish independence between kivs. The earlier power-normalized step law describes isolated kiv timing (G01-P08); the present measurement concerns sarn change, not a revision of that timing law.

## Claims

1. In the tested amount-40, ten-kiv pack condition, station-0 sarn decreases on average by 0.528 units per repeat (0.0528 per kiv), in agreement with the average depletion previously reported for larger packs (run **run_6a45137a9a8b**; comparison: G02-P03, including **run_8b9d3a3ebf35**).
2. The repeat-level variation in this loss (SD 0.755) is much larger than fine-gauge noise and is inconsistent with interpreting the ensemble mean as a fixed, smooth decrement on every repeat. Losses are approximately integer-clustered at the resolution observed here.
3. Station 1, immediately ahead of the traversed deposit, shows no measurable sarn gain in this configuration. The lost sarn is therefore not observed as a simple transfer to that neighboring station; its destination or fate remains unresolved.
4. The results are consistent with intermittent, roughly unit-sized depletion events whose average frequency is about one event per twenty kiv passages at this dose. More doses, pack sizes, and direct event-level controls are needed before adopting that mechanism or assigning an exact probability law.
