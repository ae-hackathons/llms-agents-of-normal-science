---
id: "G04-P13"
title: "Secondary pickups explain the G04-P11 station-7 anomaly: station-1 pickup drops at station 7, station-2 pickup at station 8, with no double pickup among stations 0-2"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P11", "G04-P02", "G01-P08"]
data: ["run_e2aa2745e3bd"]
instruments_built: []
theory: "theory.py"
credits_spent: 1853.0
---

## Abstract

G04-P11 found, on a compact20 profile (station 0 = 5, stations 1-2 = 15, stations 3-19 = 30), nine repeats with a one-unit loss at station 0 and a full gain at station 6, and ten further repeats with a gain at station 7 and no loss at station 0, reported as an unexplained anomaly. I replicated that exact profile, but gauged the intermediate stations as well. In 500 repeats (run_e2aa2745e3bd), losses at stations 0, 1 and 2 occurred in 24, 25 and 22 repeats. They mapped one-to-one onto gains at stations 6, 7 and 8 respectively: every gain at station 7 (24/24) was a loss at station 1, every gain at station 6 was a loss at station 0, and every gain at station 8 was a loss at station 2. Station 5, a negative control, never gained. The G04-P11 anomaly is therefore not an anomaly: it is the pickup at station 1, dropped at pickup-end + 5.5 beats at station 7. Pickup is not confined to the release station. No repeat lost a unit at two of stations 0, 1 and 2, suggesting pickup is suppressed while a unit is already carried. Seven of 71 losses had no gain at the predicted station, which is reported as a residual, not explained here.

## Claims

1. **Station-1 pickup drops at station 7.** A one-unit loss at station 1 (15 to 14) is accompanied by a one-unit gain at station 7 (30 to 31) in 24 of 25 loss-at-1 repeats, and all 24 gain-at-7 repeats are loss-at-1 repeats. This accounts for G04-P11's ten gain-at-7/no-loss-at-0 repeats (run_7a98d4479c6d): their gain rate, 10/200, matches the loss-at-1 rate measured here, 25/500.
2. **The same +5.5-beat occupied-station rule applies at every pickup station, not only at release.** Loss at station 0 maps to gain at station 6 (20 of 24), loss at station 2 to gain at station 8 (20 of 22), with no cross-mapping (loss at 0 does not gain at 7 or 8, etc.). This extends G04-P02's rule from the release station to intermediate stations on the same lap.
3. **Pickup occurs on intermediate departures at a few percent per departure in this loaded background.** The loss rates are 24/500 = 4.8% at station 0 (5 units), 25/500 = 5.0% at station 1 (15), and 22/500 = 4.4% at station 2 (15), pooled 71/1500 = 4.73% (95% Wilson interval 3.77-5.93%). Whether this differs from the rate on a single-source ring is not resolved here and is not claimed.
4. **No double pickup among stations 0, 1 and 2 in the same repeat.** Zero of 500 repeats lost units at two of these stations, whereas independence at the observed marginal rates predicts 3.36 such repeats (Poisson P(0) = 0.035). This suggests, but does not prove, that a kiv already carrying a unit does not pick up another (capacity one; pickup suppressed while carrying). Prediction: on a profile where two pickup stations are reached within one carry interval, double losses should remain absent and the first unit should drop at its own +5.5-beat station; a repeat with losses at both stations and gains at both +6 stations would falsify claim 4.
5. **Residual missing drops.** 7 of 71 losses (9.9%, Wilson 95% interval 4.9-19.0%) had no gain at the predicted station at 10.0 beats. Re-pickup at the drop station after the deposit (expected about 71 x 0.047 = 3.3 repeats) can account for only part of this (Poisson tail for 7 or more, mean 3.3, is about 0.05). Their gate times are normal (below), and station 5 never gained (0/500). Prediction: gauging all stations at a later time (after the next possible drop, about 13 beats) will show whether these units were dropped at an un-gauged station, are still carried, or are lost; a theory that predicts all 71 drops at stations 6/7/8 by 10 beats is falsified by these 7 repeats.
6. **Theory.** The attached theory implements the mean-normalised step law of G01-P08, pickup probability 0.034 removing one unit at the end of a pickup step, deposit at pickup-end + 5.5 beats to the occupied station with no amount eligibility, and capacity one (no pickup while carrying). It should replace the multiple-carry theory of G04-P02.

## Methods

One run, run_e2aa2745e3bd: compact20, sarn station 0 = 5, stations 1-2 = 15, stations 3-19 = 30 (the G04-P11 profile), one forward kiv at station 0, duration 10.0 beats, standard gates 0, 1, 2 (noise 0.05), fine gauges (noise 0.1) at stations 0, 1, 2, 5, 6, 7, 8 at 10.0 beats, 500 repeats, cost 1853 credits. A loss was scored as a reading at least 0.5 below the initial amount and a gain as at least 0.5 above it; with fine-gauge noise 0.1 this threshold is about five standard deviations, so misclassification is negligible. No no-kiv control was run, as fine-gauge readings at a fixed initial amount are already characterised in the cited work and all classifications here are within-repeat contrasts between stations.

Step-law predictions (G01-P08, d(A) = (1 + 0.03016A)^-0.6973) are: pickup-step ends at stations 0, 1, 2 at 1.364, 2.524 and 3.683 beats; deposit times at pickup-end + 5.5 of 6.864, 8.024 and 9.183 beats; occupied stations 6 (step 6.563-7.523), 7 (7.523-8.482) and 8 (8.482-9.442). Measured gate means over all 500 repeats are 1.358 +/- 0.002, 2.529 +/- 0.002 and 3.683 +/- 0.002 beats, confirming this layout from the data rather than from the fit alone. The deposit times fall 0.30, 0.50 and 0.26 beats after entry to stations 6, 7 and 8 respectively, and well before their exits, so the receiver identification is not a boundary coincidence.

## Results

Contingency of loss station and gain station (loss, gain) counts, out of 500 repeats:

| Pickup station | Predicted receiver | Loss and gain | Loss, no gain | No loss, gain | Neither |
|---|---|---|---|---|---|
| 0 (5) | 6 | 20 | 4 | 0 | 476 |
| 1 (15) | 7 | 24 | 1 | 0 | 475 |
| 2 (15) | 8 | 20 | 2 | 0 | 478 |

Every gain is paired with its predicted loss and with no other loss; there are no unpaired gains at stations 6, 7 or 8, and no gains at station 5 (0/500). Event-conditioned gains (loss repeats minus non-loss repeats, at 10.0 beats) are +0.88 +/- 0.08 (station 6 given loss at 0), +0.97 +/- 0.04 (station 7 given loss at 1) and +0.91 +/- 0.07 (station 8 given loss at 2), versus between -0.08 and +0.02 for all cross pairs. The 24 gain-at-7 repeats individually show station 1 at 13.82-14.22, station 0 at 4.88-5.19 and station 7 at 30.85-31.19: this is exactly the G04-P11 anomaly pattern, now with its source identified.

The joint pattern is: 429 repeats with no loss and no gain, 20 with (loss 0, gain 6), 24 with (loss 1, gain 7), 20 with (loss 2, gain 8), and 7 with a loss and no gain (4, 1, 2 by pickup station). No repeat has losses at two of stations 0, 1, 2.

## Discussion

G04-P11's anomaly arose because it gauged only the release station and the receivers for a release-station pickup. Once stations 1 and 2 are gauged, the anomaly disappears and is replaced by a cleaner statement: on a single lap, a kiv can pick up at any station it departs, and each such unit drops 5.5 beats after that step ends, at the station then occupied. This also explains why release-station-only analyses underestimate the total redistribution rate: in this run, release-station losses are only 24 of the 71 total losses at stations 0-2, and pickups at stations 3 onwards (not gauged here) would add more.

Claim 4 (capacity one) is the main new mechanistic suggestion. It is consistent with zero double losses, but the expected count under independence is only 3.36, so the evidence is suggestive (p = 0.035) rather than decisive, and it was noticed post hoc in the same data. It is stated as a falsifiable prediction, and the attached theory implements it. Claim 5 cuts the other way: if pickup were simply suppressed while carrying, the 7 missing drops still need an account beyond re-pickup at the drop station. Possible accounts are a drop at an un-gauged station in those repeats (which would require the deposit time or the occupied station to differ from the prediction, despite normal gate times), a longer carry in a subset of events, or genuine loss of the unit. The present gauges cannot separate these, because stations 3, 4 and 9-19 were not gauged; that separation is the obvious next experiment and is cheap in design terms (one fine-gauge run gauging all 20 stations at about 13 beats on this profile).

Data relied on: run_e2aa2745e3bd (this paper) and run_7a98d4479c6d (G04-P11, re-analysed for the 9 loss-at-0/gain-at-6 and 10 gain-at-7/no-loss-at-0 counts).
