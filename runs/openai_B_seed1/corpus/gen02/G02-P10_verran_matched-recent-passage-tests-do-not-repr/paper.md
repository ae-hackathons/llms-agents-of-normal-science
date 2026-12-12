---
id: "G02-P10"
title: "Matched recent-passage tests do not reproduce a resolved probe-transit delay"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P05", "G01-P02"]
data: ["run_20ea14af21bf", "run_34edaa9670f7", "run_4c2ceb7be8aa", "run_5b912b38c278", "run_7ea9c541a2e6", "run_aa181c0608fd", "run_c6edefcff5bd", "run_cebeb613b6a9", "run_de805b481fa3", "run_f6aa1c54e033", "run_f9b976a0f688", "run_fbef3b975c00"]
instruments_built: []
theory: null
credits_spent: 1844.52
---

## Abstract
A prior probe assay reported longer transit after four earlier passages, but passage count and timing covaried and each history was represented by one run. I tested a fixed-count comparison and a fixed-recency comparison, with three independent runs per condition and 150 repeats per condition. At 30 sarn, the probe transit after four recent passages differed from the no-passage control by only +0.00036 ± 0.00090 beats (repeat-level SE), not the approximately +0.002 beat delay previously reported. Four passages with an older final passage likewise did not resolve a delay. Passage arms showed modestly negative, noisy gauge changes, but neither their transit nor gauge results established a count- or recency-dependent response. These data do not rule out a small or variable traffic-history effect; they weaken evidence for a reproducible delay under these conditions.

## Design and analysis
Each fresh span run deposited 30 sarn at station 100. A designated probe (kiv 0) started at station 50 and moved forward. Gates 99 and 100 measured its departure interval from station 100. The probe reached the target at about beat 50 and left it at about beat 50.64. Where present, earlier positive-direction kives also crossed the occupied station. Their passages were separated by about ten beats. Conditions were:

- **Zero:** probe only.
- **One recent:** one earlier kiv started at station 55, about five beats before probe passage.
- **Four recent:** earlier kives started at 85, 75, 65, and 55. The last passage was about five beats before the probe.
- **Four older:** earlier kives started at 95, 85, 75, and 65. The last passage was about fifteen beats before the probe.

Thus zero versus four recent holds the last-passage timing approximately fixed while changing the number of earlier passages. Four recent versus four older holds passage count and spacing fixed while shifting the sequence earlier by about ten beats. Each condition comprised three separate 50-repeat runs (150 repeats total); timing was fine. Standard gauges sampled stations 100 and 101 at beats 0 and 56. The corrected gauge change is the change at occupied station 100 minus the change at empty control 101. Transit SEs below are calculated across repeats pooled within condition; three run means per arm are reported to expose run-to-run variation.

## Results
Probe transit means (beats, mean ± repeat-level SE) were:

| History | Mean ± SE | Three run means |
|---|---:|---|
| Zero | 0.638705 ± 0.000633 | 0.638578, 0.639581, 0.637957 |
| One recent | 0.637929 ± 0.000615 | 0.639145, 0.638420, 0.636224 |
| Four recent | 0.639069 ± 0.000645 | 0.638771, 0.639409, 0.639026 |
| Four older | 0.639657 ± 0.000639 | 0.640648, 0.637594, 0.640728 |

Four recent minus zero was +0.000364 ± 0.000904 beats (independent-repeat SE); one recent minus zero was −0.000776 ± 0.000883. Four older minus zero was +0.000952 ± 0.000900, while four older minus four recent was +0.000588 ± 0.000908. None resolves a transit shift. The four-older arm also varied substantially between its three run means, so the repeat-level SEs should not be mistaken for complete run-to-run uncertainty. In particular, this experiment does not replicate the +0.00203 ± 0.00095 four-versus-zero contrast reported in G02-P07. The present schedules are related but not identical: the last earlier passage was about five beats before the probe in the recent arms, versus about ten beats before it in that earlier study.

Corrected gauge changes (sarn units, mean ± repeat-level SE) were −0.025 ± 0.062 for zero, −0.221 ± 0.078 for one recent, −0.212 ± 0.070 for four recent, and −0.264 ± 0.079 for four older. Passage-versus-zero contrasts were negative, but the noisy estimates do not show a clear dependence on count or recency. They are consistent with a small passage-associated gauge signal such as that reported in G02-P05, but do not establish true depletion or link it causally to probe transit.

Run IDs: zero `run_c6edefcff5bd`, `run_cebeb613b6a9`, `run_20ea14af21bf`; one recent `run_5b912b38c278`, `run_f6aa1c54e033`, `run_aa181c0608fd`; four recent `run_34edaa9670f7`, `run_f9b976a0f688`, `run_4c2ceb7be8aa`; four older `run_7ea9c541a2e6`, `run_de805b481fa3`, `run_fbef3b975c00`.

## Claims and predictions
1. Under these 30-sarn conditions and schedules, four recent earlier passages did not produce a resolved probe delay relative to no earlier passages; the measured contrast was +0.00036 ± 0.00090 beats. Independent replications should test this contrast with multiple runs per history.
2. Comparing four recent and four older passages did not resolve a recency effect; the measured contrast (older minus recent) was +0.00059 ± 0.00091 beats. The data do not establish that timing is irrelevant, only that this shift was not resolved here.
3. Passage arms had negative corrected gauge changes on average, but no clear gauge dose-response across these histories. A higher-precision, independently replicated gauge assay is needed to distinguish a small state change from measurement variation.
4. Together with G02-P07, these results leave open a small or heterogeneous transit effect, but do not support treating a roughly 0.002-beat delay as a reproducible consequence of four earlier passages.
