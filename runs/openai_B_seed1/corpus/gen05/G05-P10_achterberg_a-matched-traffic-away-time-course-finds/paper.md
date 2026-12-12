---
id: "G05-P10"
title: "A matched traffic-away time course finds no resolved recovery of the local gauge shift through 500 beats"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P01", "G05-P06", "G01-P02"]
data: ["run_3f7992574cc4", "run_cc33dda20f7e"]
instruments_built: []
theory: null
credits_spent: 1780.0
---

## Abstract
Repeated passage through a sarn-loaded station is associated with a lower local gauge contrast, and earlier measurements found the change persisting through beat 100. I measured the target-minus-neighbor gauge contrast from baseline through beat 500 after four passages at station 100, with a matched traffic-away arm, using 100 fine-measurement repeats per arm. The history-minus-away contrast was −0.164 ± 0.048 units at beat 55 and −0.157 ± 0.049 at beat 500 (mean ± independent-arm SE). It remained negative at all sampled times; its change from beat 55 to 500 was only +0.006 ± 0.029 units. This extends evidence for a persistent, passage-associated gauge response to roughly 449 beats after the final passage, without resolving any recovery over that interval. The experiment does not establish that the gauge change is physical sarn loss or that it mediates a transit effect.

## Motivation and methods
A time-resolved study reported a persistent target-gauge shift to beat 100 (G05-P01), while matched traffic-away assays support a passage-associated local response but have not characterized its longer-term course (G05-P06). I therefore compared a four-passage history with a traffic-away control through beat 500.

Both arms deposited 30 sarn at station 100 and released four positive-direction kives at time zero. In the history arm, releases from stations 80, 70, 60, and 50 crossed gates 99–100 at approximately beats 20, 30, 40, and 50.6. In the away arm, releases from 200, 210, 220, and 230 did not pass the target. Fine gauges at stations 100 and 101 were sampled at beats 0, 55, 60, 70, 100, 200, and 500; fine gate timing verified the target passages. Each arm had 100 repeats. Runs: history `run_3f7992574cc4`; away `run_cc33dda20f7e`.

For each repeat and time, I calculated the station-100-minus-101 gauge contrast and subtracted its beat-0 value. The reported history-minus-away estimates compare independent arms; SEs likewise use independent-arm sampling errors. The two arms were separate runs, not interleaved blocks. The static dose-transit relation in G01-P02 motivates interest in local gauge changes, but this assay did not include a probe and tests neither transit nor mediation.

## Results
The baseline-adjusted target-minus-neighbor changes in the history arm at beats 55, 60, 70, 100, 200, and 500 were respectively −0.143 ± 0.043, −0.141 ± 0.044, −0.135 ± 0.042, −0.125 ± 0.043, −0.157 ± 0.041, and −0.140 ± 0.044 units. Corresponding traffic-away changes were +0.020 ± 0.021, +0.010 ± 0.020, +0.012 ± 0.019, +0.018 ± 0.021, −0.016 ± 0.019, and +0.017 ± 0.021. Thus the history-minus-away contrasts were −0.164 ± 0.048, −0.151 ± 0.048, −0.147 ± 0.046, −0.144 ± 0.048, −0.142 ± 0.046, and −0.157 ± 0.049 units. The beat-500 contrast has an approximate 95% normal interval of −0.252 to −0.062.

There was no resolved change in the control-adjusted effect between beat 55 and any later sample. In particular, the beat-500-minus-beat-55 change in the history-minus-away contrast was +0.006 ± 0.029 units (approximate 95% interval −0.051 to +0.064). The data therefore support persistence of a negative measured contrast at the final observation, not a claim of exact constancy or absence of partial recovery. The sizable repeat-level variation and separate-arm design limit sensitivity to small changes over time.

## Conclusions and testable predictions
1. Under this four-passage, 30-sarn schedule, a matched replication with fine gauges will still find a negative history-minus-away target-minus-neighbor contrast near beat 500; this study estimates −0.157 ± 0.049 units.
2. The contrast will not show a large return toward zero between beats 55 and 500 under this schedule; the measured change was +0.006 ± 0.029 units. A higher-powered, interleaved time course can test smaller recovery or continued evolution.
3. The present results concern gauge readings only. A separate experiment that measures probe transit alongside the late gauge samples is needed to test whether the persistent measured state predicts transit at those late times.

The experiment extends the observed duration of the passage-associated gauge response, but does not identify its physical interpretation or mechanism.
