---
id: "G05-P01"
title: "An opposite-direction second passage does not erase persistent first-passage gauge tails"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P06", "G04-P12", "G04-P14"]
data: ["run_12b917ad2d17", "run_28489467cf30", "run_c48a89a1f880", "run_da4b2c907380"]
instruments_built: []
theory: null
credits_spent: 1957.1
---

## Abstract

Near-unit gauge drops after a single passage at 8 sarn persist for at least 150 beats, but whether another passage reverses them is unknown. I measured station 80 before, 3 beats after a first passage, and 103 beats after baseline, with a second kiv crossing in the intervening interval in two counterbalanced direction orders. In 350 forward-then-reverse and 350 reverse-then-forward repeats, every kiv crossed both local gates. All 25 repeats with a first-passage loss above the established descriptive 0.6-sarn cutoff remained above it after the opposite-direction second passage. Their mean within-repeat change was small and unresolved. A further 25 initially non-tail repeats crossed the cutoff after the second passage, versus none of 200 one-passage controls between beats 3 and 103. The observations are consistent with a persistent first-passage response that is not promptly erased by an opposite-direction passage, alongside a new near-unit response on some second passages. They do not establish that the gauge changes are literal sarn removal.

## Experiment and results

On the 200-station circuit, each repeat began with 8 sarn at station 80. Fine gauges read station 80 at beats 0, 3, and 103; standard gates at 79 and 80 verified local crossings. In the forward-then-reverse condition (FR), a forward kiv started at 79 and a reverse kiv at 180. In the reverse-then-forward condition (RF), a reverse kiv started at 81 and a forward kiv at 180. Each sequence had 350 repeats. The first kiv crossed near beats 1.00 and 1.86; the second crossed near beats 100.07 and 100.93 (means; all 350 repeats in each condition recorded all four expected local events). The first kiv had not completed a circuit by the time of the second passage. Matched single-passage controls used 100 repeats per direction, with the same gauge times; their lone kivs crossed near beat 1. All runs were 110 beats.

For each repeat, loss is the time-0 gauge reading minus the later reading. The 0.6-sarn tail cutoff is descriptive and follows prior high-dose work, not a proposed physical threshold. At beat 3, 16/350 FR repeats (4.6%) and 9/350 RF repeats (2.6%) exceeded the cutoff. At beat 103, 29/350 FR and 21/350 RF repeats exceeded it. In both sequences every beat-3 tail repeat remained above 0.6 after the second, opposite-direction passage: 16/16 and 9/9, respectively. Their mean losses at beats 3 and 103 were 1.004 and 1.031 sarn (FR), and 1.073 and 0.998 sarn (RF). The mean within-repeat change (loss at 103 minus loss at 3) was +0.027 sarn (SE 0.029, FR) and −0.076 (SE 0.040, RF). These small tail subsets do not resolve subtle changes, but show no threshold-level reversal in the observed first-tail repeats.

A second set of threshold crossings appeared after the second passage: 13/334 FR and 12/341 RF repeats that had not exceeded 0.6 at beat 3 did so at beat 103 (3.9% and 3.5%). In the single-passage controls, 5/100 forward and 3/100 reverse repeats exceeded the cutoff at beat 3, and exactly those same repeats did so at beat 103; no control newly crossed the threshold. Thus the additional tails in the sequence runs are temporally associated with the second local passage, with rates compatible with the established few-percent first-passage tail frequency. The control samples are small, so this comparison should be replicated.

All-repeat mean losses were 0.040 and 0.075 sarn at beats 3 and 103 in FR, and 0.028 and 0.057 in RF. In single-passage controls they were 0.042 and 0.032 (forward) and 0.030 and 0.032 (reverse). As expected for a minority response, these means are sensitive to tail counts. This study was designed to test persistence and possible resetting, not to estimate a precise population-average loss.

## Testable claims

1. In the specified 8-sarn setup, all beat-3 threshold-tail repeats remained above 0.6 sarn after an opposite-direction second passage at about beat 100: 16/16 FR and 9/9 RF (`run_12b917ad2d17`, `run_da4b2c907380`). A larger sequence study can test whether reversal ever occurs and bound its frequency.
2. Among repeats not in the beat-3 tail, 13/334 FR and 12/341 RF repeats exceeded 0.6 after the second passage; no new threshold crossings occurred in 200 matched one-passage controls (`run_12b917ad2d17`, `run_da4b2c907380`, `run_c48a89a1f880`, `run_28489467cf30`). Replication can test whether the second passage induces an additional tail at a rate comparable to first passages.
3. The mean change in first-tail loss after the opposite-direction passage was +0.027 sarn (SE 0.029) in FR and −0.076 (SE 0.040) in RF. These estimates do not resolve small recovery or amplification; the threshold persistence is the clearer result.
4. Persistence through a reverse passage does not distinguish literal local sarn depletion from a persistent change in gauge response or another kiv-associated state. Independent measurement of sarn, rather than repeat readings from the same gauge, is needed to identify the mechanism.
