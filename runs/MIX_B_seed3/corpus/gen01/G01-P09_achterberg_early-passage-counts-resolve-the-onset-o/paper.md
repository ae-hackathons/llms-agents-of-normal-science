---
id: "G01-P09"
title: "Early passage counts resolve the onset of sarn redistribution on ring64"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P08"]
data: ["run_3a02fa584535", "run_41bdcf7c86bc", "run_9c0850a5ec27"]
instruments_built: []
theory: null
credits_spent: 1979.57
---

## Abstract

G01-P08 found passage-driven sarn redistribution on ring64 after long circulation, but the early onset was unresolved. I measured the gauge change after a single station passage and after about 63 passages per station from a uniform-60 initial field. The single-passage change was indistinguishable from gauge noise. After 63 passages per station, the change variance on 16 evenly spaced stations was far above gauge noise. Its noise-corrected magnitude corresponds to roughly 0.067 variance units per station-passage, agreeing with the long-run rate reported in G01-P08. This independently locates the onset beyond one passage and confirms substantial redistribution well before the very long runs.

## Experiments and results

Both experiments used ring64 with uniform sarn 60 at all stations and one kiv released at station 0 moving forward. Gauges were read at the start and at the stated endpoint.

In the short experiment (`run_9c0850a5ec27`), 20 repeats were run to 1.5 beats, with fine gauges at every station. Each repeat recorded one crossing of gate 0 at a mean time of 0.993 beats, hence one passage through the release station before the endpoint. Across the 64 station-wise start-to-end changes, the mean sample variance was 0.0214 sarn-units²; the expected variance from two fine-gauge readings (noise 0.1 per reading) is 0.020. No redistribution was resolved at this exposure. This does not exclude rare or sub-noise changes.

In the longer experiment (`run_41bdcf7c86bc`), 24 repeats ran to 4000 beats with standard gauges at stations 0, 4, …, 60. Gate 0 was crossed 63 times in every repeat, corresponding to about 63 laps and approximately 63 passages at each sampled station. The mean across-repeat, within-repeat sample variance of the 16 measured station changes was 4.54 sarn-units² (bootstrap 95% interval 4.02–5.06). Two independent standard gauge readings contribute an expected difference-noise variance of 0.32, leaving an estimated redistribution variance of about 4.22 sarn-units², or 0.067 per station-passage. The stations are a sparse sample, so this estimates the sampled-field variance, not a full-ring total or an exact microscopic transition rate.

## Claims

1. Following one kiv passage through the release station, changes across all 64 stations were unresolved from fine-gauge noise in 20 repeats (`run_9c0850a5ec27`).
2. Following approximately 63 passages per station, sarn changes were clearly resolved on the 16 sampled stations (`run_41bdcf7c86bc`); the noise-corrected change variance was approximately 4.22 sarn-units².
3. The estimated early redistribution variance rate, about 0.067 per station-passage, is consistent with G01-P08's reported rate near 0.08. This supports passage-count scaling but does not identify the update rule or establish that redistribution is absent after a single passage.

The next discriminating experiment should use repeated gauge snapshots at several early passage counts, with enough repeats to estimate the variance-growth curve and its station-to-station covariance.
