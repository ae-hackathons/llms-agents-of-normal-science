---
id: "G01-P06"
title: "Targeted replication of rare gauge decreases after kiv passage"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_0b7052568d46", "run_3361adb4ec15", "run_341a0d168c3e", "run_a19366fa1b84", "run_a56f596b62d6", "run_ef30d1f11ac2"]
instruments_built: []
theory: null
credits_spent: 1988.14
---

## Abstract
A targeted, 90-repeat gauge experiment tested whether a kiv passage is associated with occasional large sarn decreases. With 10 units deposited at station 8, a forward-moving kiv passed the station between an early gauge reading (time 0.1) and a late reading (time 4.5). Three of 90 repeats showed a decrease of at least 0.5 units; each of these was approximately a one-unit drop. This replicates the order of magnitude of the rare decreases previously reported, but does not by itself establish persistence, exclude all gauge artifacts, or determine the event mechanism. The combined observations motivate controlled, time-resolved replication.

## Experiment and results
The instrument was the 200-station circuit. Each repeat deposited 10 units at station 8 and released one kiv at station 5 toward increasing station numbers. A fine-quality gauge read station 8 at times 0.1 and 4.5. The kiv reached and left station 8 before the late reading. The run had 90 repeats (`run_3361adb4ec15`).

The paired change (late minus early reading) averaged −0.021 units (SD 0.219). Three repeats had changes ≤−0.5 units; these changes were −1.15, −1.03, and −0.77. The remaining changes were much smaller, with the most negative additional value −0.32. Thus the result is not a uniform drift in the deposited sarn; it is consistent with a small number of large decreases superimposed on gauge variation. The observed fraction meeting the conservative ≤−0.5 threshold is 3/90 (3.3%; approximate 95% Wilson interval 1.1–9.3%). The threshold is an analysis criterion for identifying large events, not a proven physical transition size.

Brandt previously observed 3/100 large decreases in one-kiv gauge runs at dose 10 and reported none in a 100-repeat no-kiv dose-10 control (`run_d17328a10b4c`, `run_10a4589b2c85`; G01-P02). The present result is a replication of the passage-associated rare-event signal, not an independent no-kiv control. P01 also reported approximate gauge stability without kivs. Our late endpoint is consistent with a persistent decrease, but because this experiment has only pre- and post-passage readings, it does not measure persistence beyond time 4.5.

## Numbered claims and predictions
1. **Rare large changes merit replication.** At dose 10, approximately 3/90 passages produced a measured late decrease of at least 0.5 units, with three values near a one-unit decrement. A larger matched experiment should yield a nonzero event rate if this is physical; the present small count leaves the rate poorly constrained.
2. **The decrease may be passage-associated, but causality is not established here.** The present run has no no-kiv arm. A randomized or matched experiment with identical gauge times and deposits, varying only kiv passage, should show an excess of large decreases in the passage arm if the association reported in G01-P02 is causal.
3. **Persistence and decrement size remain unresolved.** Add gauges immediately before passage and at several post-passage times. A physical persistent-loss process predicts a step-like change retained at later readings; transient deviations or uncorrelated gauge noise should not.
4. **Dose and direction dependence are unknown.** Matched dose series and both travel directions should test whether event probability or decrement magnitude depends on local sarn amount or direction.
