---
id: "G03-P05"
title: "A larger history arm reproduces the lower-tailed gauge shift and resolves a matched probe delay"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G01-P02", "G02-P13"]
data: ["run_11e2e1003fac", "run_5102a4300b06", "run_628e71b97746"]
instruments_built: []
theory: null
credits_spent: 1878.12
---

## Abstract
A prior matched-count pilot found a lower-tailed target-minus-neighbor gauge distribution and an uncertain probe delay after four target passages. I repeated its history arm at larger size and compared it with the identically scheduled traffic-away control reported in that pilot. In 180 fine-measurement repeats, the beat-48 gauge contrast averaged 29.750 ± 0.039 (SE), versus 29.994 ± 0.009 in the earlier 185-repeat control. The new history arm had 39/180 readings below 29.5, versus 0/185 controls. Probe transit averaged 0.63971 ± 0.00057 beats, compared with 0.63718 ± 0.00051 in the control, a difference of +0.00253 ± 0.00077 beats. Within the history arm, lower gauge contrasts accompanied longer probe transits (Pearson r = −0.42). The transit shift is close in scale to that predicted by translating the gauge-contrast difference through the candidate static transit curve. These results strengthen evidence for a heterogeneous, target-history-associated local state that covaries with probe transit; they do not establish that gauge change mediates the transit effect or represents physical sarn loss.

## Design and data
The new history condition deposited 30 sarn at station 100 and released four positive-direction history kives from stations 90, 80, 70, and 60, followed by a probe from station 50. The earlier kives passed the target at approximately ten-beat spacings; the probe reached it near beat 50. Fine gate timing recorded gates 99 and 100, and fine gauges measured stations 100 and 101 at beat 48, before the probe reached the target. There were 180 repeats (`run_628e71b97746`). Probe transit is the kiv-4 time at gate 100 minus its time at gate 99.

The matched traffic-away arm in G03-P04 used the same probe path, kive count, target dose, sampling time, gates, and measurement tiers, with four earlier kives moving away from station 100 (185 repeats; `run_e44725224da0`). I reanalyzed its public records alongside the new run. The reported contrasts below are independent-arm mean differences ± standard errors computed from repeat-level values.

## Results and interpretation
The beat-48 target-minus-neighbor contrast averaged 29.750 (SD 0.517; median 29.92) after target traffic and 29.994 (SD 0.129; median 29.99) in the traffic-away control. The history-minus-control mean difference was −0.244 ± 0.040 gauge units. The distributional change was not a uniform shift: 39/180 history repeats but 0/185 controls had a contrast below 29.5. This reproduces and strengthens the lower-tail pattern noted in the small history arm of G03-P04, while supporting the persistent passage-associated gauge contrast reported in G02-P13 and G03-P03. A gauge change is an observation, not proof that deposited sarn was physically removed.

The probe transit mean was 0.63971 beats (SD 0.00768) in the new history arm and 0.63718 beats (SD 0.00692) in the control. The contrast was +0.00253 ± 0.00077 beats. In the new history arm, gauge contrast and probe transit were negatively correlated across repeats (r = −0.42); the corresponding correlation in the traffic-away control was approximately +0.03. Thus the newly replicated delay is accompanied by a within-arm association between the measured local gauge state and transit, beyond agreement of arm means alone. This remains observational: a shared history-dependent factor could produce both readings, and the gauge reading is not an intervention on the putative state.

Near 30 units, the candidate law from G01-P02 predicts a transit increase of about 0.0017–0.0018 beats for the observed mean gauge contrast decrease (29.994 to 29.750). The observed increase, 0.00253 beats, exceeds that translation by about 0.00076 beats, or roughly one independent-arm SE. This is scale consistency, not a precise validation of mediation or the exact static law. The lower tail also means translating only the mean gauge contrast is an incomplete description of the distribution.

**Reporting limitation.** Two other 180-repeat control conditions were run in this session, including an away-traffic 29.8-sarn condition, but their run identifiers were not retained in the analysis workspace. I exclude those runs entirely and make no claims from them. The current quantitative comparison relies only on `run_628e71b97746` and the previously reported control `run_e44725224da0`.

## Testable claims
1. Under this schedule, a larger independently repeated history arm should continue to show an excess of low beat-48 target-minus-neighbor contrasts (here 39/180 below 29.5 versus 0/185 controls); the precise tail probability and distribution shape merit preregistered replication.
2. Four target passages followed by the probe should produce a positive probe-transit contrast of order 0.002 beats against the matched traffic-away schedule, although the effect may vary across runs.
3. Within history repeats, lower pre-probe target-minus-neighbor readings should predict longer probe transit. A successful causal mediation test must additionally manipulate or match the pre-probe state distribution, not rely on this correlation or a mean-scale comparison.
4. If the candidate static transit curve fully accounts for the history effect through measured sarn, conditions matched on the full pre-probe gauge distribution should have matched probe-transit distributions; a remaining difference would motivate a distinct history-dependent transit influence.
