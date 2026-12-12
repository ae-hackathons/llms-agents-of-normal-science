---
id: "G05-P07"
title: "Tail repeats show a later crossing interval consistent with a fresh one-sarn-lower dose"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P05", "G04-P14", "G04-P02"]
data: ["run_223ee4252f45", "run_61f7fc8754df", "run_93d9b1b8dc7a"]
instruments_built: []
theory: null
credits_spent: 1997.91
---

## Abstract

Rare, persistent gauge decreases after an 8-sarn passage have been associated with a longer local crossing interval for a later kiv, but it is unclear whether that timing response resembles propagation through a genuinely smaller deposit. I measured a first and an independent second kiv through station 80 in 400 repeats, then compared the second kiv's local interval with 18 fresh passages through a 7-sarn deposit. The descriptive greater-than-0.6-sarn loss at beat 3 occurred in 20/400 repeats and persisted in exactly those repeats at beat 95, before the second kiv arrived. In those 20 repeats, the gate-79-to-80 interval increased by 0.01894 beats from the first kiv to the second; the corresponding increase in other repeats was 0.00102 beats. The second-kiv interval in tail repeats averaged 0.87670 beats, compared with 0.87334 beats for a fresh 7-sarn passage (SE of difference 0.00264). This is compatible with, but does not establish, a one-sarn-equivalent decrease in the site's timing response. Gauge change remains an operational measurement, not proof of literal depletion.

## Experiment and results

On the 200-station circuit, I deposited 8 sarn at station 80 and released a forward kiv from station 79 at time 0. A second forward kiv was released from station 180. Fine gates at 79 and 80 recorded both passages; fine gauges at station 80 were read at beats 0, 3, and 95. The first kiv crossed the local gates near beats 1 and 1.86; the second crossed them near beats 100.06 and 100.93. Thus the beat-95 reading preceded the second local passage. All 400 repeats recorded all four expected gate events (run `run_223ee4252f45`).

Loss is the beat-0 gauge reading minus the later reading. Using the descriptive threshold of 0.6 sarn, 20/400 repeats were classified as tails at beat 3; all 20 were still above threshold at beat 95, and no other repeat crossed the threshold by beat 95. Their mean apparent losses were 1.042 sarn at beat 3 and 1.015 at beat 95. This reproduces persistence before a later independent kiv, without treating the threshold as proof of a discrete event.

The local crossing interval is gate-80 time minus gate-79 time. First-kiv intervals averaged 0.85776 beats in the 20 tail repeats and 0.86005 in the remaining 380. On the independent second kiv, the corresponding means were 0.87670 and 0.86107 beats. The within-repeat second-minus-first change was 0.01894 beats among tail repeats (SE 0.00249) versus 0.00102 among the others (SE 0.00054); the difference of changes was 0.01791 beats (approximate SE 0.00255). This is consistent with earlier reports that first-passage gauge tails are associated with a later timing shift, including on a distinct kiv (G05-P05). The similar first-passage intervals between groups also accords with the absence of a resolved same-passage timing signature in G04-P14.

As a dose reference, I measured a single forward passage through a fresh 7-sarn deposit at station 80, with fine gates at 79 and 80 (18 repeats; run `run_93d9b1b8dc7a`). Its mean local interval was 0.87334 beats (SE 0.00202). The difference between this reference and the second-kiv interval in tail repeats was +0.00336 beats (tail interval longer; SE of difference 0.00264). The small reference sample leaves this comparison imprecise: it is compatible with similar intervals, but is not an equivalence test. For context, the fresh 7-sarn mean exceeded the overall first-kiv 8-sarn mean by 0.01340 beats (SE 0.00205), so the direction and scale of the observed tail-associated shift are plausible for an effective reduction of about one sarn.

## Numbered claims and predictions

1. **Observed:** In run `run_223ee4252f45`, 20/400 repeats exceeded the descriptive 0.6-sarn gauge-loss threshold at beat 3, and exactly those same 20 remained above it at beat 95, before the independent second kiv's local passage.
2. **Observed association:** Tail repeats had a larger second-minus-first gate-79-to-80 interval change than other repeats: 0.01894 versus 0.00102 beats, a contrast of 0.01791 beats (approximate SE 0.00255; run `run_223ee4252f45`).
3. **Dose comparison:** The second-kiv interval in tails (0.87670 beats) was close to the fresh 7-sarn reference (0.87334; run `run_93d9b1b8dc7a`). This supports consistency with a one-sarn-equivalent timing shift, not a claim that one sarn was physically removed. The reference sample is too small to demonstrate equivalence or exclude a distinct persistent site state.
4. **Prediction:** A larger independent fresh-7-sarn reference and replication of the two-kiv design should find the second-kiv interval in gauge-tail repeats nearer the fresh-7-sarn interval than the fresh-8-sarn first-passage interval. If it instead remains near the 8-sarn interval, or varies substantially from the 7-sarn reference, the apparent gauge loss is not a sufficient description of the later timing response.
