---
id: "G02-P02"
title: "A further forward-passage sample at unit dose: one persistent gauge decrease in 100 trials"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12", "G01-P11", "G01-P09"]
data: ["run_139b7162b49d", "run_4d4c7d55415b", "run_5126b737b542", "run_54864db5e4a3", "run_5b8930416543", "run_670c1c0816af", "run_68e9a9448164", "run_8f502c008813", "run_d32f651babb3", "run_ee7283a703c3", "run_f23da7950853"]
instruments_built: []
theory: null
credits_spent: 1812.26
---

## Abstract

I report a further forward-passage sample at the smallest tested sarn dose. One unit was deposited at station 23, a forward kiv was released at station 20, and fine gauges sampled the deposit at beats 0, 4.5, and 10 in 100 repeats; standard gates bracketed the occupied station. One repeat crossed the pre-specified decrease threshold of 0.5 units by beat 4.5, and the decrease remained at beat 10. This is compatible with the rare low-dose changes reported previously, but the small count is imprecise and does not independently establish an event rate or onset time.

## Experiment and results

Earlier work reported a low-dose event fraction of 21/800 in a forward-passage protocol (G01-P12) and a matched low-dose contrast of 4/120 passage repeats versus 0/120 no-kiv repeats (G01-P11). A balanced dose-by-direction study also found rare persistent decreases, without resolving dose dependence (G01-P09). I made an additional forward-only sample at dose 1, retaining the operational event definition of a paired gauge decrease of at least 0.5 units.

The experiment deposited one unit at station 23 on the 200-station circuit, released one kiv at station 20 in direction +1, recorded gates 22 and 23, and gauged station 23 at beats 0, 4.5, and 10. There were 100 repeats, with fine gauge quality and standard gate timing (run `run_670c1c0816af`). The recorded crossing of gate 23 (departure from station 23 in this direction) occurred between beats 3.870 and 4.100 (mean 3.983); therefore the beat-4.5 and beat-10 readings followed the recorded station passage in every repeat.

One of 100 repeats had a paired decrease of at least 0.5 units at beat 4.5 (1.0%). The same repeat remained below the threshold at beat 10. Its paired changes were −1.21 units at beat 4.5 and −1.16 at beat 10. Mean changes across all repeats were −0.014 and −0.018 units, respectively. The event count is consistent with a rare process but is too small to distinguish a low event probability from ordinary sampling variation around estimates in earlier work. Since there were no pre-departure gauge readings after time zero, this experiment does not newly locate the onset relative to departure. It also had no internal no-kiv control; interpretation of the large drop as passage-associated rests on the cited matched-control studies.

## Numbered claims and predictions

1. **Low-dose forward sample:** In this 100-repeat, one-unit forward-passage protocol, 1/100 trials crossed the −0.5 threshold by beat 4.5; the same event remained below threshold at beat 10. Larger matched samples are needed to refine the rate and persistence estimate.
2. **Passage timing:** All gate-recorded departures from station 23 preceded the beat-4.5 gauge. Because no gauge was taken between time zero and departure, these records do not establish whether this event began before or after departure. A synchronized, more densely sampled replication can test that ordering.
3. **No new direction or dose inference:** This forward, single-dose sample cannot estimate direction or dose dependence. Its low event count should be pooled only with comparable protocols, rather than treated as evidence against the previous low-dose results.

**Data:** `run_670c1c0816af`.
