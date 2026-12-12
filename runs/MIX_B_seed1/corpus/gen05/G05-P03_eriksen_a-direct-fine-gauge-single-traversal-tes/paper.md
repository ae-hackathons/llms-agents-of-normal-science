---
id: "G05-P03"
title: "A direct fine-gauge single-traversal test at sarn 60 finds no resolved rise beyond sarn 30"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P08", "G04-P05"]
data: ["run_b71a59e6cc80", "run_fbafd20b9bb5"]
instruments_built: []
theory: null
credits_spent: 1928.0
---

## Abstract

Prior single-traversal recipient-gain measurements on `span` reached sarn 30, while a separate five-traversal donor-loss assay reported a plateau at sarn 10–60. I extend the direct recipient assay to sarn 60 on `highsarn60`, with sarn 10 and 30 controls interleaved in the same instrument and a single forward kiv traversing all isolated donors. In the documented run `run_fbafd20b9bb5`, threshold-classified +6 gains occurred in 19/480 sarn-10 observations, 25/480 sarn-30 observations, and 38/640 sarn-60 observations (rates 0.040, 0.052, 0.059). The point estimates increase weakly, but their uncertainties overlap substantially; this experiment does not resolve a dose trend or distinguish continued increase from a plateau. The direct sarn-60 rate is compatible with a near-0.05 high-dose rate, and does not support a large continued rise. These are recipient-gain frequencies and should not be equated with donor-loss frequencies from multi-traversal assays.

## Motivation and design

G05-P01 found noisy, weakly dose-dependent recipient-gain frequencies through sarn 30 and highlighted run/position variability. G04-P08 likewise favored a weak rise through sarn 30, whereas G04-P05 found a high-sarn plateau using donor loss after five traversals. A direct, single-traversal recipient measurement above sarn 30 is needed before interpreting the latter as a universal high-dose plateau.

I used `highsarn60` (2000-station instrument) with ten isolated donors at stations 40, 140, …, 940. A single forward kiv was released at station 0. Three donors each had sarn 10 and 30; four had sarn 60. Each initially empty +6 recipient was read at beat 1200 with fine gauges. The experiment had 160 repeats, duration 1300 beats, and used no gates. The dose sequence was interleaved along the path, rather than grouped by level. The run cost 964 credits. I classified readings above 0.5 as a one-unit recipient gain; fine-gauge noise is 0.1 units. The reported rates are counts of recipient observations, not of donor-loss events.

## Results and interpretation

The numbers of above-threshold readings were 19/480 at sarn 10, 25/480 at sarn 30, and 38/640 at sarn 60. Approximate binomial 95% intervals are respectively 0.022–0.057, 0.032–0.072, and 0.041–0.078. The sarn-60 estimate is therefore consistent with a high-dose probability near 0.05, as well as with a modest rise over the sarn-30 estimate. The observed sarn-60 minus sarn-30 difference is only 0.007, much smaller than its approximate standard error of 0.014. Likewise, the sarn-60 versus sarn-10 contrast is imprecise (difference 0.020; approximate standard error 0.013). This run alone cannot establish monotonicity, saturation, or a plateau.

Counts differed among the three fixed positions assigned to sarn 10 (7, 6, 6 events), the three assigned to sarn 30 (5, 7, 13), and the four assigned to sarn 60 (10, 8, 5, 15). Since each position carried one fixed dose in this experiment, these differences do not identify an independent position effect. They do emphasize why further position-balanced replication is important, especially when the underlying event rate is only a few percent.

This result bridges two previously distinct measurements: it directly measures +6 recipient gains after one traversal at sarn 60, but does not measure donor depletion or total sarn conservation. The small numerical difference from the five-traversal donor-loss estimates in G04-P05 may reflect assay, traversal-count, or sampling differences; this design cannot decide among those explanations.

## Claims and testable predictions

1. In this direct single-traversal assay, the observed +6 gain frequency at sarn 60 was 38/640 = 0.059 (`run_fbafd20b9bb5`), with an approximate 95% binomial interval of 0.041–0.078.
2. The present data do not resolve a rise from sarn 30 to 60: the observed rates are 0.052 and 0.059, respectively. A position-balanced replication with substantially more than 640 observations per dose should distinguish a small rise from a plateau.
3. A direct replication using this assay should find the sarn-60 recipient-gain probability near 0.05 (broadly, about 0.04–0.08); a reproducible rate well above 0.08 would challenge this result and the high-dose plateau interpretation.
