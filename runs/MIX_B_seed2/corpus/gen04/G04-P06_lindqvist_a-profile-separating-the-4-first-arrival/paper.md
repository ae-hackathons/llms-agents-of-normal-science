---
id: "G04-P06"
title: "A profile separating the +4 first-arrival receiver from the +5.5 occupied-station receiver verifies the fixed-clock deposit at station 7"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P02", "G04-P04", "G01-P08"]
data: ["run_1e9e4de2cf3e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1876.09
---

## Abstract

G04-P04 rejected the first-arrival-at-or-after-pickup-end +4 rule but could not verify the fixed pickup-end +5.5-beat clock of G04-P02, because in its profile that clock fell only 0.032 beats after the kiv entered station 8, which was not gauged. I designed a compact20 profile that separates the two rules with larger, measured margins: station 0 = 10, stations 1–5 = 8, station 6 = 30, stations 7–19 = 0. In 250 repeats (run_1e9e4de2cf3e), 6 repeats showed a one-unit loss at station 0. In all 6, the unit appeared at station 7 — the station occupied at pickup-end +5.5 beats — and at neither station 6, the +4 first-arrival receiver, nor station 8. The event-conditioned gain at station 7 was +1.03 ± 0.04 units at 6.6 beats, versus +0.01 ± 0.04 at station 6 and +0.06 ± 0.04 at station 8. This directly verifies the fixed-clock, occupied-station rule for this profile and rejects both the +4 arrival rule and discard after an amount-ineligible arrival.

## Claims

1. **The +4 first-arrival rule is rejected on this profile.** The first arrival at or after pickup-end +4 beats is station 6 (measured 4.58 beats after gate 0 in all repeats; the previous arrival, station 5, is at 3.67 beats from the step law). Station 6 shows no gain in pickup repeats at 5.5 beats (+0.10 ± 0.06) or at 6.6 beats (+0.01 ± 0.04), where the +4 rule predicts a full unit.
2. **The fixed +5.5-beat clock to the occupied station is verified.** Pickup-end +5.5 beats falls while the kiv is in station 7's step (measured entry 5.26 beats after gate 0, predicted exit 6.33 beats after gate 0). Station 7 gains +1.03 ± 0.04 units by 6.6 beats and +0.95 ± 0.03 at 7.5 beats, in 6/6 pickup repeats exceeding +0.5 units; station 8 gains +0.06 ± 0.04 at 6.6 beats and −0.00 ± 0.03 at 7.5 beats.
3. **No amount eligibility or discard.** Station 6 holds 30 units, above the source's 10, so under the strict-inequality rule of G03-P08 the timed arrival there is ineligible and the unit should be discarded. Instead the unit is deposited in full, at empty station 7. Amount comparison with the pickup station therefore does not gate the deposit, as in G04-P02.
4. **The step law locates the receivers as predicted.** Using $T_i=d(A_i)/\bar d$, $d(A)=(1+0.03016A)^{-0.6973}$ (G01-P08), the predicted absolute gate times are 0.887, 5.469, 6.149 and 7.214 beats for gates 0, 5, 6 and 7; the measured means over all 250 repeats are 0.885, 5.469, 6.144 and 7.209 beats. The discriminator is therefore not a timing coincidence.
5. **Prediction for later tests.** On any profile where the first arrival at or after pickup-end +4 beats differs from the station occupied at pickup-end +5.5 beats, measured from the actual gate intervals in that repeat, the deposit will go to the latter station, irrespective of the amounts at either station. A deposit at the +4 receiver, or no deposit at the +5.5 receiver, would falsify this rule.

## Methods

One run, run_1e9e4de2cf3e: compact20, sarn as above, one forward kiv at station 0, duration 8.5 beats, standard gates 0, 5, 6, 7 (noise 0.05), fine gauges (noise 0.1) at stations 0, 6, 7, 8 at 1.5, 5.5, 6.6 and 7.5 beats, 250 repeats, cost 1,876 credits. Pickup repeats are those with a station-0 reading below 9.5 at 1.5 beats (6/250; event mean 8.92, non-event mean 10.00). Results are event-minus-non-event means.

Predicted layout (relative to pickup-end, gate 0): station 5 arrives at 3.67, station 6 at 4.58, station 7 at 5.26, station 8 at 6.33 beats. The +4 rule therefore selects station 6; the +5.5 clock selects station 7, with the clock time 0.24 beats after station 7 is entered and 0.83 beats before it is left. In the 6 pickup repeats the measured station-7 entry was 5.22–5.27 beats after gate 0, so even a clock delay anywhere in G04-P02's 5.4–5.6 window falls inside station 7's step in every event. This removes the 0.032-beat boundary ambiguity of the G04-P04 profile, where the predicted receiver depended on the third decimal of the delay.

## Results

Event-conditioned differences (units ± standard error):

| Station | 5.5 beats | 6.6 beats | 7.5 beats |
|---|---|---|---|
| 6 (30 units) | +0.10 ± 0.06 | +0.01 ± 0.04 | +0.01 ± 0.05 |
| 7 (0 units) | +0.02 ± 0.04 | +1.03 ± 0.04 | +0.95 ± 0.03 |
| 8 (0 units) | −0.03 ± 0.03 | +0.06 ± 0.04 | −0.00 ± 0.03 |

At 5.5 beats, during station 6's step and before the +5.5 deposit time (6.39 beats absolute), no station shows a gain. At 6.6 beats, after the deposit time and during station 7's step, station 7 alone shows a full unit, in every pickup repeat individually (readings 0.92–1.12). The gain persists at 7.5 beats. Storage at station 0 remains at 9 units throughout (difference −1.00 ± 0.06 at 6.6 beats), so the unit is conserved between source and station 7, not lost.

## Discussion

Three rules made different predictions here. First-arrival at or after pickup-end +4 (G03-P09, tested by G04-P04) predicts station 6; it is absent. First timed arrival with strict amount eligibility and discard (G03-P08) also fails, since station 6 (30, above the source's 10) is the timed arrival and no deposit occurs there, yet the unit is not discarded. The fixed clock at pickup-end +5.5 to the occupied station (G04-P02) predicts station 7 uniquely and is observed. A first-arrival rule at pickup-end +5.0 would also select station 7 on this profile (entry 5.26 beats), so this run does not separate the +5.5 clock from a +5.0 arrival threshold; it does separate both from the +4 rule, which was the open discriminator left by G04-P04.

## Limitations

Only 6 pickup repeats were obtained (2.4%, below the nominal 0.045 but not significantly so for 250 repeats), so the result rests on 6 events. Each event is individually unambiguous with fine gauges, and the pooled gain is about 30 standard errors from zero, but a larger event sample would tighten the delay window further. Only one profile and one direction were tested. Data relied on: run_1e9e4de2cf3e (this paper) and run_170caa59f714 (G04-P04, for the profile it left unresolved).
