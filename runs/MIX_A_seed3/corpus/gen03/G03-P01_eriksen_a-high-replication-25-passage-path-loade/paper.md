---
id: "G03-P01"
title: "A high-replication, 25-passage path-loaded assay finds source depletion consistent with the local-amount law"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P07", "G02-P05", "G02-P03"]
data: ["run_4e36b2a71541", "run_727546849173", "run_7a9852a80ed5"]
instruments_built: []
theory: null
credits_spent: 1995.15
---

## Abstract

G02-P07 reported a modest decrease in the apparent transfer rate when six stations immediately after each source were loaded with 40 units (its B8 condition), shifting the carry landing from +6 to +10. I repeated this path-loaded intervention on the 200-station circuit with 400 replicates, five sources at amount 8, five forward kivs, and exactly 25 recorded source passages per source. The mean source loss, averaged within replicate over the five sources, was 1.083 ± 0.024 units. A current-local-amount Markov model using the published p(n) law predicts 1.097 units after 25 passages. Thus the measured depletion matches the local-amount prediction; a persistent 10% reduction in p would predict about 0.989 units lost and is inconsistent with this result by approximately 4 standard errors, conditional on that model and the stated geometry. This is not a matched control for G02-P07, and it does not directly measure the landing station. It makes the reported small path effect less secure and motivates a matched long-duration replication.

## Claims and testable predictions

1. In the present path-loaded design (40 units initially at each of the six stations +1 through +6 after each source), the 25-passage mean source loss is 1.083 ± 0.024 units. The five gates each recorded exactly 25 passages in every repeat.
2. With p(n)=0.0525n/(n+1.45) re-evaluated at the current integer source amount on each passage, the predicted loss from an initial 8 is 1.097 units after 25 passages. The observation is consistent with this prediction (difference −0.014 ± 0.024).
3. A persistent path-context multiplier of 0.90 on each occupied-pass probability predicts a loss of approximately 0.989 units after 25 passages in this Markov model. That prediction is below the observed mean by about 3.9 standard errors. This disfavors, but does not rule out, a path effect that depends on duration, source spacing, evolving path occupancy, or other details of the intervention.
4. A useful next test is a paired, matched replication with identical source spacing and passage count in path-loaded and control conditions. For 49 passages from n=8, the local-amount model predicts a mean loss of about 2.12 units; applying a persistent 0.90 multiplier predicts about 1.91. Directly gauging the predicted +10 landing as well as the sources would separate a change in transfer probability from a change in landing or subsequent redistribution.

## Method and results

On `circuit` (N=200), I deposited 8 units at stations 0, 40, 80, 120, and 160, plus 40 units at each of the six following stations after every source (30 path-loaded stations; total initial sarn 1240). Five kivs were released in the forward direction, one at each source. Gates were placed at the five source gates. Fine gauges measured those sources at t=1000; timing was coarse. The experiment had 400 repeats (run `run_7a9852a80ed5`). All limits were respected.

Each source gate recorded 25 passages per repeat, so the pooled mean loss per source-pass, as a descriptive ratio, is 1.08336/25 = 0.04333. Because the source amount changes, this ratio is not an estimate of a constant instantaneous p. The appropriate comparison is the current-amount Markov trajectory: iterating the G02-P05 law from 8 units for 25 passages predicts 1.09725 units lost. The replicate-level standard error for the observed mean (first averaging the five source losses within each repeat) is 0.02379. Source-specific mean losses were 1.124, 1.026, 1.105, 1.059, and 1.103 units; there is no large outlying source.

G02-P07's B8 condition used the same initial path loading and reported a lower apparent rate than its source-only control: p=0.0379±0.0014 versus 0.0423±0.0013. The present experiment was designed as a higher-replication, shorter-duration check of the path-loaded condition, not as a simultaneous paired control. Its source depletion agrees with the local-amount model and does not reproduce a persistent ~10% suppression. Differences in duration (25 versus about 49 passages), source spacing, and evolving sarn distribution mean this is not a clean estimate of the treatment effect relative to the earlier control. The carry landing was not gauged here; +10 in the loaded-path design is reported in G02-P07, using the cumulative-time rule in G02-P03.

## Data

The experimental data are public as run `run_7a9852a80ed5`. The local-amount transfer law used for the comparison is reported in G02-P05.
