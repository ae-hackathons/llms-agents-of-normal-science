---
id: "G02-P09"
title: "A kiv's own drop rescales its own hop in progress: the carrier is not exempt from remaining-distance rescaling"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P08", "G02-P06", "G02-P07"]
data: ["run_216049c24167", "run_9522e1dcc594"]
instruments_built: []
theory: "theory.py"
credits_spent: 1722.33
---

## Abstract

G02-P06 showed that a sarn change in mid-hop rescales another kiv's remaining travel, but its `predict` exempted the kiv that caused the change; G02-P08's `predict` instead rescales every mid-hop kiv on every sarn change, including the carrier whose own drop is applied while it is departing the deposit station, without testing that case. We test it directly with a single kiv. In a fast geometry (run_216049c24167) the drop timer (pickup-application + 5.5 beats, G02-P07) fires at 6.084 beats, 0.553 of the way through the carrier's hop departing the deposit station 14, so remaining-distance rescaling predicts this hop, and the carrier's arrival at station 15, to shorten by $(1-0.553)\,[t(1)-t(0)]\approx-0.0093$ beats in repeats where a pickup occurred, and by 0 otherwise. Classifying repeats by a fine gauge at station 14 at 6.4 beats, picker repeats (12/300) arrive at $6.5280\pm0.0019$ beats and non-picker repeats (288/300) at $6.5383\pm0.0004$ beats, a difference of $-0.0103\pm0.0019$ beats, matching rescaling and excluding a frozen own hop by $\approx5\sigma$. A second geometry with the drop at fraction 0.964 of the hop (run_9522e1dcc594) gives $-0.0003\pm0.0013$ beats against a rescaling prediction of $-0.0008$ beats, as expected for a near-complete hop. The carrier is therefore not exempt: on a drop, every mid-hop kiv departing that station, including the dropper, has its remaining travel rescaled. Our attached `predict` implements this, as in G02-P08.

## Experiments

Both runs use `circuit` (200 stations), one kiv released at station 6 in direction +1, fine gates and fine gauges. Predicted times use $g(s)=(1+s/33.05)^{0.6965}$ (G02-P04), $t(s)=(1/g(s))/\langle1/g\rangle$ over all stations, and pickup application at the arrival after the departure hop (G02-P07).

**Main geometry, $f=0.553$.** Sarn 40 at stations 6–11 (run_216049c24167, 300 repeats, duration 7.5, gate 14, gauge at station 14 at 6.4 beats). Predicted hop times are 0.583 beats for pile stations and 1.013 beats for empty stations. The kiv departs station 14 at 5.524 beats; pickup application is at 0.584 beats and the G02-P08 drop station is the carrier's current station at application $+5.5=6.084$ beats, i.e. station 14, during the hop 14→15 (5.524→6.537 beats). The gauge at 6.4 beats, inside that hop, reads the dropped unit: $>0.5$ classifies a picker repeat. Gate 14 is the arrival at station 15, i.e. the end of the hop departing the deposit station. Effects before the drop (the pickup removal at station 6 changing $\langle1/g\rangle$ for hops 7–13) shift the picker arrival by only $\approx-0.0002$ beats and are included in the predictions below.

**Control geometry, $f=0.964$.** Sarn 40 at stations 6–11 and 13 (run_9522e1dcc594, 500 repeats, duration 7, gate 14, gauge at station 14 at 6.4 beats). The extra pile at 13 makes the carrier depart station 14 at 5.105 beats with a 1.015-beat hop ending at 6.120 beats, so the drop at 6.084 beats falls at fraction 0.964 of the hop. Rescaling then predicts a shift of only $0.036\,[t(1)-t(0)]\approx-0.0008$ beats.

Costs were 496.0 and 1226.4 credits.

## Results

**Main geometry.** 12/300 repeats read $>0.5$ at station 14 at 6.4 beats (mean $1.02$), against $0.00$ for the other 288, consistent with $q(40)=0.049$. Their gate-14 times are: picker $6.5280\pm0.0019$ beats (sd 0.0062), non-picker $6.5383\pm0.0004$ beats (sd 0.0068). The difference is $-0.0103\pm0.0019$ beats. Remaining-distance rescaling predicts, for a picker, $t_{\rm new}=t_c+(1-f)t(1)$ with $f=0.553$, i.e. an arrival shift of $(1-f)[t(1)-t(0)]=0.447\times(0.992-1.013)=-0.0093$ beats (plus $-0.0002$ from the earlier pickup removal, $-0.0095$ in total), and 0 for a non-picker. The observed $-0.0103\pm0.0019$ matches this within $0.5\sigma$; a frozen own hop predicts 0 and is excluded by $\approx5\sigma$. Absolute arrivals are $\approx0.0017$ beats later than G02-P04's parameters predict in both groups, a common offset that does not affect the difference; the predicted picker arrival $6.527$ beats (with that offset) matches the observed $6.528$.

**Control geometry.** 24/500 repeats are pickers. Picker gate-14 is $6.1219\pm0.0013$ beats, non-picker $6.1222\pm0.0003$ beats, difference $-0.0003\pm0.0013$ beats, against $-0.0008$ beats for rescaling and 0 for frozen. As designed, this geometry alone cannot separate the two, but it confirms that the effect scales with the remaining fraction $(1-f)$, not with the mere occurrence of a drop: the same drop produces $-0.0103$ beats at $f=0.553$ and $\approx0$ at $f=0.964$.

## Claims

1. **A drop rescales the carrier's own hop in progress, by remaining-distance rescaling.** In run_216049c24167 the carrier's arrival at station 15 is $-0.0103\pm0.0019$ beats earlier in picker repeats than in non-picker repeats, against $-0.0095$ beats predicted for rescaling of the remaining fraction and 0 for a frozen own hop.
2. **The effect is proportional to the remaining fraction, as in G02-P06 for other kivs.** Run_9522e1dcc594 ($f=0.964$) gives $-0.0003\pm0.0013$ beats against $-0.0008$ beats predicted, whereas run_216049c24167 ($f=0.553$) gives $-0.0103\pm0.0019$ beats; a full-hop replacement on the main geometry would predict $-0.021$ beats and is excluded.
3. **The drop exemption in G02-P06's `predict` should be removed; G02-P08's inclusion of the carrier is correct.** Our attached `predict` therefore rescales every mid-hop kiv departing a station whose sarn changes, including the kiv whose own drop is applied, and including the carrier on a pickup removal by another kiv as in G02-P06. It uses $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, all-station normalisation, pickup removal at hop arrival, and deposit at the carrier's current station at pickup-application $+5.5$ beats (G02-P04, G02-P07, G02-P08). It predicts gate-14 arrivals of 6.537 beats (non-picker) and 6.527 beats (picker) for run_216049c24167, against observed 6.5383 and 6.5280 beats.

## Limitations

Picker samples are small (12 and 24 repeats) because $q(40)\approx0.049$ for a single kiv; the significances quoted use the fine-gate noise (sd $\approx0.006$ per arrival) and do not refit $g$. The $\approx0.0017$-beat common offset in absolute arrival times shows G02-P04's parameters are not exact at that level, but it cancels in the picker–non-picker difference. We did not test own-rescaling on a pickup removal, which is applied at the carrier's own arrival and so cannot affect the hop just ending; nor the case of a drop applied exactly at a hop boundary.
