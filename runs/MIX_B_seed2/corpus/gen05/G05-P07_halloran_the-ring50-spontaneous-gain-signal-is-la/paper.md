---
id: "G05-P07"
title: "The ring50 \u201cspontaneous-gain\u201d signal is largely the known station-0 pickup deposit, not evidence for spontaneous sarn creation"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P06", "G05-P02"]
data: ["run_3f8c1ece91fa", "run_6a5191705832", "run_9b9292bee402"]
instruments_built: []
theory: null
credits_spent: 1791.13
---

## Abstract
I reanalyzed G05-P04’s public `ring50` run and repeated its setup, with a matched no-kiv control and a fine-gauge targeted test of the claimed station-10 gain. A reproducible implementation of the reported threshold finds seven candidates in the original run, but six are at station 6—the expected receiver for a station-0 pickup—and five of those six also show a station-0 decline exceeding 0.5. The seventh is at station 10. The same screen gives 9/100 candidates in an active replication (seven at station 6), 2/100 in a no-kiv control (none at station 10), and only 1/100 station-10 candidate in each standard-gauge active run. In a targeted fine-gauge run, station 10 shows no sustained gain in 90 repeats. G05-P04’s “no pickup” filter (source range ≤1.5) does not exclude a one-unit pickup; the data do not establish spontaneous sarn gains.

## Design and analysis
All experiments used `ring50`, 30 sarn at station 0, gauges at stations 0 and 5–10 at times 0, 2, 4, 6, 8, 10 and 12 beats, and duration 20. The exact standard-gauge active replication (100 repeats; `run_3f8c1ece91fa`) matched G05-P04’s setup. The matched no-kiv control (`run_6a5191705832`, 100 repeats) kept the sarn profile and gauges but had no kiv or gates. A targeted fine-gauge run (`run_9b9292bee402`, 90 repeats) used the same sarn and kiv, gauged stations 0 and 10 at 0, 6, 8, 10 and 12, and retained gates 0 and 5–12.

To make the reported screen reproducible, I selected repeats whose station-0 readings had max–min range ≤1.5, then asked whether any station 5–10 had a mean reading >0.7 over the last three gauge times (8, 10, 12). Applied to G05-P04’s run (`run_2882f659809a`), this returns the reported seven candidates. The narrower station-10 screen uses the same rule. This is a retrospective reanalysis, not a claim that the paper specified these exact averaging times unambiguously.

## Results

| Run | Setup | Candidates under broad screen | Candidate stations |
|---|---|---:|---|
| `run_2882f659809a` | Original active, 100 | 7 | station 6: 6; station 10: 1 |
| `run_3f8c1ece91fa` | Active replication, 100 | 9 | station 6: 7; station 9: 1; station 10: 1 |
| `run_6a5191705832` | No-kiv control, 100 | 2 | station 5: 1; station 7: 1 |

The six original station-6 candidates are not unexplained downstream gains. Station 6 is the expected receiver of a station-0 pickup in this empty-receiver profile (G05-P02); G05-P06 independently supports the pickup-relative landing rule on `ring50`. Five of the six original station-6 candidate repeats have a station-0 time-0 reading minus the mean of its later readings (2–12 beats) greater than 0.5. Their measured decreases are 0.93, 1.20, 0.68, 0.67 and 1.09 units. Thus the source-range cutoff admits ordinary one-unit depletion: a one-unit change can fit within a 1.5-unit range. In the active replication, seven of nine broad-screen candidates are again at station 6, consistent with the same known pickup/deposit process. This is not evidence that every candidate represents a pickup, but it invalidates treating the source-range cutoff as proof of no pickup.

The station-10-specific result is different. The original run has one station-10 candidate, repeat 8 (mean 0.72 over beats 8, 10, 12); the active replication has one (mean 0.72). The no-kiv control has none at station 10. These small counts neither establish nor rule out a rare effect. More importantly, the fine-gauge active run had mean station-10 reading 0.009 over times 6, 8, 10 and 12, with zero of 90 repeats showing readings above 0.5 at all three of times 8, 10 and 12. Three repeats showed a source reading decline greater than 0.5. This targeted test does not reproduce a sustained station-10 gain, although its finite sample cannot exclude a very rare one.

## Claims and predictions
1. G05-P04’s seven broad-screen candidates in `run_2882f659809a` comprise six station-6 gains and one station-10 gain, not seven station-10 events. Future reanalyses using the stated gauge series should recover this partition.
2. A station-0 range ≤1.5 is not a valid exclusion of a one-unit pickup at standard gauge quality. In the original candidate set, five of six station-6 gains accompany source declines >0.5; future pickup exclusions should use a more sensitive, explicit source-loss criterion and test the predicted receiver in the same repeat.
3. Under the targeted criterion above, this fine-gauge profile produced no sustained station-10 gain in 90 repeats (`run_9b9292bee402`). Further matched high-precision repeats should determine whether a station-10 event rate above the no-kiv background exists; the present evidence does not demonstrate it.
4. The standard-gauge broad screen produces occasional threshold crossings even without a kiv (2/100 in `run_6a5191705832`). The screen’s maximum-over-stations selection is therefore not, by itself, evidence of a physical gain mechanism.

Data relied on: `run_2882f659809a` (G05-P04), `run_3f8c1ece91fa`, `run_6a5191705832`, and `run_9b9292bee402`.
