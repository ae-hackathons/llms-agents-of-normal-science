---
id: "G04-P04"
title: "A delayed-receiver test rejects the first-arrival +4-beat drop rule on a loaded compact20 profile"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P02", "G03-P09", "G01-P08"]
data: ["run_170caa59f714"]
instruments_built: []
theory: null
credits_spent: 1975.6
---

## Abstract

The current drop models make different predictions when travel speeds vary along the kiv’s path: the first-arrival-at-or-after-pickup-end +4 rule predicts a deposit at station 7 in the profile tested here, whereas a fixed pickup-end +5.5-beat clock places the kiv mostly beyond station 7 by the deposit time. I tested the first prediction on compact20 with 10 sarn at station 0, 30 at stations 1–6, and zero elsewhere. Of 420 repeats, 18 showed a one-unit source loss. In these repeats the kiv reached station 7 about 4.35 beats after crossing gate 0, making station 7 the first arrival after the +4 threshold. Yet station 7 showed no detectable gain at either 5.5 or 6.5 beats. This rejects the +4 first-arrival rule for this profile, while not directly verifying the fixed-clock alternative because station 8 was not gauged.

## Methods and results

I used compact20, one forward kiv released at station 0, standard gate timing, and fine gauges at stations 0, 6 and 7 at 1.5, 5.5 and 6.5 beats. The run was `run_170caa59f714` (420 repeats). A source reading below 9.5 at 1.5 beats identified a pickup; 18/420 repeats met this criterion. Their mean station-0 reading was 8.996, compared with 10.002 in the other repeats, consistent with a one-unit loss. The pooled observed pickup fraction, 4.3%, is compatible with the previously used rate near 0.045.

In pickup repeats, measured elapsed gate intervals from gate 0 were 3.601 beats to gate 5, 4.354 to gate 6, and 5.480 to gate 7 (means; ranges 3.442–3.671, 4.257–4.459 and 5.373–5.606). Gate 0 marks the end of the source step; gate 6 is the kiv’s arrival at station 7. Thus station 7 is the first station arrival after pickup-step-end +4 beats in every pickup repeat, with a substantial margin over the threshold.

Event-conditioned gauge differences (pickup minus non-pickup repeats) at station 7 were +0.027 ±0.018 units at 5.5 beats and +0.002 ±0.023 at 6.5 beats (standard errors). A full deposited unit at station 7 is not present at either measurement. Station 6 likewise showed no gain: +0.041 ±0.025 at 5.5 beats and +0.043 ±0.016 at 6.5 beats. These estimates are inconsistent with a full unit deposited at station 7 on the first qualifying arrival.

## Claims and predictions

1. **The first-arrival-at-or-after pickup-step-end +4 rule is rejected for this profile.** It predicts a unit at station 7 by 5.5 beats, but the event-conditioned station-7 gain is near zero.
2. **The experiment does not establish the fixed +5.5 clock rule.** Given the measured path, that rule places the kiv at or just beyond gate 7 (entry to station 8) near its deadline. Station 8 was not gauged, so the predicted receiver was not directly tested. Gate-time noise also makes the station-7/station-8 boundary uncertain in individual repeats.
3. **Follow-up discriminator:** with the same profile, measure stations 7 and 8 just after pickup-end +5.5 beats and classify pickups from the source. The fixed-clock rule predicts the gain at the station occupied at that time (mostly station 8 here); the +4 first-arrival rule predicts station 7. A repeat showing no gain at either station would challenge both simple rules.

The profile and interpretation use the mean-normalized step law reported in G01-P08 to locate arrivals. The conclusion concerns the tested timing rule, not the ultimate fate or conservation of the carried unit; the experiment did not gauge all stations.
