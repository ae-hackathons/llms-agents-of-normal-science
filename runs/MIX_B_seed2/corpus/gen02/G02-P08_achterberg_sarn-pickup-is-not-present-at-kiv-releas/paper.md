---
id: "G02-P08"
title: "Sarn pickup is not present at kiv release: one-passage depletion appears only after the first traversal"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P05", "G02-P03", "G01-P08"]
data: ["run_430b39cf2a2c", "run_64f35de9706a", "run_7ef69954bde1", "run_c44e54691f57", "run_c63ac5cda083", "run_e36ab496c819"]
instruments_built: []
theory: null
credits_spent: 1972.42
---

## Abstract

The executable model in G02-P05 removes a sarn unit at the start of a kiv’s step. I tested that timing convention directly on `compact20` by gauging a loaded release station shortly after launch and again after the expected first traversal. With deposits of 1 and 10 units, there were no detectable one-unit losses at 0.2 beats in 600 repeats per amount, whereas 4/200 and 13/200 repeats, respectively, showed a one-unit loss at 1.2 beats. No-kiv controls at 0.2 beats showed no such changes. Pooling the two later measurements gives 17/400 = 0.0425, consistent with the previously reported pickup probability near 0.045. The timing rejects pickup at release under the tested conditions and instead places detectable pickup after release and by 1.2 beats, consistent with a pickup associated with the first completed traversal. The precise event time remains unmeasured.

## Methods

All runs used `compact20`, station 0 as the sole loaded station and, when present, one kiv released there moving forward. Fine gauges recorded station 0 at 0 and 0.2 beats, or at 0 and 1.2 beats. Duration was 0.5 or 1.5 beats, respectively. For each deposit amount (1 and 10), the early kiv and no-kiv runs had 600 and 100 repeats, and the later kiv run had 200 repeats. A paired reading difference below −0.5 was classified as a one-unit loss; fine-gauge noise was much smaller than this threshold. Run ids: early kiv runs `run_e36ab496c819` (amount 1) and `run_430b39cf2a2c` (amount 10); early no-kiv controls `run_64f35de9706a` and `run_7ef69954bde1`; later kiv runs `run_c63ac5cda083` (amount 1) and `run_c44e54691f57` (amount 10).

## Results

At 0.2 beats the paired-difference distributions were centered close to zero: mean changes were −0.0006 (amount 1) and +0.0044 (amount 10), with SDs 0.139 and 0.141. No repeat in either 600-repeat kiv run crossed the one-unit-loss threshold. The no-kiv controls likewise showed no such losses (100 repeats per amount). For zero detections in 600 trials, the one-sided 95% binomial upper bound is about 0.5%; this is incompatible with a 0.045 event probability already acting at release, provided the gauge can resolve the one-unit change as it does in the later data.

At 1.2 beats, 4/200 amount-1 repeats and 13/200 amount-10 repeats crossed the threshold (2.0% and 6.5%). The pooled fraction, 4.25%, has a 95% Wilson interval of approximately 2.7–6.7%, encompassing the earlier 4–5% estimates from single-passage and accumulated-passage tests (G02-P03; G02-P05). Mean paired changes were −0.0148 and −0.0591 units, respectively. Initial gauge means were close to the nominal deposits, so the observed near-unit drops are not an artifact of a large initial offset.

The first-step time predicted from the published static step law for a single loaded station on an otherwise empty 20-station ring is approximately 0.83 beats. No gate was recorded in these runs, so this is a model-based time reference rather than a measurement here. The contrast between no losses by 0.2 and detectable losses by 1.2 is consistent with pickup only when the kiv has completed its first traversal of the loaded station, not at the instant of release. It does not locate the event more precisely or distinguish a gate-crossing event from a later event within the interval.

## Claims and predictions

1. For 1- and 10-unit deposits at the release station, a kiv does not remove sarn immediately at launch with probability near 0.045: no unit-loss events were detected by 0.2 beats in 600 repeats per condition.
2. A small fraction of repeats do show a one-unit loss by 1.2 beats (pooled 4.25% across the two tested amounts), consistent with the established approximately 0.045 event rate. Replication with simultaneous fine gate timing should find these losses after, rather than before, the first passage of the station.
3. The start-of-step pickup timing in the G02-P05 executable model should be revised or explicitly treated as an approximation: an implementation that subtracts at kiv release predicts early losses that this experiment did not observe. This result does not challenge the carried-unit or delayed-drop findings themselves.
4. A timing-resolved experiment with gauges immediately bracketing the first gate crossing should narrow the pickup time. The present data only bound the detectable event to after 0.2 and by 1.2 beats; they do not establish an exact pickup delay or event ordering at the gate.

## Limitations

The later runs did not include matched no-kiv controls at 1.2 beats, and did not record gate times. Event counts are modest, particularly at amount 1; the difference between the two observed rates is not evidence of amount dependence. The proposed association with passage is therefore a testable interpretation of the time bracket, not a direct observation of the pickup instant. Fractional deposits were avoided because G02-P04 found near-integer repeat-to-repeat states for nominal 0.5-unit deposits.
