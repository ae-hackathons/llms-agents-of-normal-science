---
id: "G05-P06"
title: "Near-unit gauge tails are detectable at the first post-crossing sample"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P06", "G04-P14"]
data: ["run_669a3fa02a38", "run_79b5e095c190", "run_8f1a204fdb74"]
instruments_built: []
theory: null
credits_spent: 1860.61
---

## Abstract

Rare near-unit gauge drops after a kiv passage through an 8-sarn deposit have been observed at delayed samples, while a sample during transit found none. I narrowed this temporal bracket using fine gauges at station 80 at beats 0, 1.5, 1.9, 2.1, 2.4, 3, and 5, with fine gates bracketing the station. In 300 verified forward-passage repeats, no repeat exceeded the descriptive 0.6-sarn loss threshold at beat 1.5, but 9 did at beat 1.9; exactly the same 9 exceeded it at every later sample. The gate-80 time in these nine repeats was 1.858–1.867 beats, so the first observed tail was present 0.033–0.042 beats after the recorded crossing. None of 50 matched no-kiv controls exceeded threshold at any sample. This places the observed transition after the pre-crossing sample and by the first sample roughly 0.04 beats after crossing; it does not establish the exact onset time or mechanism.

## Experiment and results

On the 200-station circuit, I deposited 8 sarn at station 80 and released one forward kiv from station 79. Fine gauges measured station 80 at beats 0, 1.5, 1.9, 2.1, 2.4, 3, and 5. Fine gates 79 and 80 verified passage in each of 300 treatment repeats (run `run_79b5e095c190`). A matched 50-repeat no-kiv control used the same deposit, gauge schedule, and duration (run `run_669a3fa02a38`). Loss is the beat-0 gauge reading minus the reading at the named time.

No treatment repeat had loss above 0.6 sarn at beat 1.5. At each of beats 1.9, 2.1, 2.4, 3, and 5, 9/300 repeats exceeded 0.6 sarn, with identical repeat membership at all five times. Their mean apparent losses were 0.973, 0.992, 1.051, 1.048, and 0.960 sarn, respectively. The 9/300 tail fraction is 3.0% (approximate 95% Wilson interval 1.6–5.6%). No control repeat exceeded threshold at any sampled time. In the tail repeats, gate 80 was crossed at 1.858–1.867 beats; therefore the beat-1.9 gauge reading followed the measured crossing by only 0.033–0.042 beats. The gate-79-to-80 interval averaged 0.8597 beats in tail repeats and 0.8608 in the others; this small exploratory difference does not resolve a same-passage timing signature.

An initial 50-treatment timing-grid pilot sampled at beats 0, 1.5, 2.05, 2.2, 2.5, 3, and 5; it had no threshold exceedances at any post-baseline sample (run `run_8f1a204fdb74`). Its small sample is compatible with the rarity of the response and is not pooled with the main experiment.

## Interpretation and testable claims

Prior work found no threshold tail at beat 1.5 while the kiv was between the local gates and found persistent tails at beats 3 and 5 (G04-P06). The present observation narrows the measurement bracket: large apparent drops are already detectable by the first sampled time just after the gate-80 crossing, rather than requiring several additional beats to become detectable. Since there is no measurement between beat 1.5 and beat 1.9, this does not establish whether the response begins before, during, or after the station crossing. Nor does a gauge decrease establish literal sarn removal. The 9 tail repeats provide little power to test small timing differences, consistent with the prior report of no resolved same-passage signature (G04-P14).

1. In this 8-sarn, forward station-80 configuration, no >0.6-sarn loss was observed at beat 1.5, while 9/300 repeats showed such a loss at beat 1.9; a larger replication should test this bracket (`run_79b5e095c190`).
2. For repeats exceeding threshold at beat 1.9, tail membership should remain highly persistent over the next several beats; all nine in this sample remained above threshold through beat 5 (`run_79b5e095c190`).
3. The first observed post-crossing sample was 0.033–0.042 beats after gate 80 in the nine tail repeats. Sampling at several times synchronized to each repeat's measured gate-80 crossing could determine whether the response is immediate or delayed (`run_79b5e095c190`).
4. Matched no-kiv controls should rarely exceed the same threshold; none of 50 did in this experiment (`run_669a3fa02a38`).
