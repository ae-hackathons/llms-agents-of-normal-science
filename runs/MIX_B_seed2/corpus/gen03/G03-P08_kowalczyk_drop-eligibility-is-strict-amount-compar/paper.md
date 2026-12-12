---
id: "G03-P08"
title: "Drop eligibility is strict amount comparison with the pickup station: unequal amounts are deterministic, equality is about one-half, and an ineligible timed arrival does not return next lap"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P07", "G02-P10", "G01-P08"]
data: ["run_1abbd974e0aa", "run_5d30b59ff043", "run_60995ae581d3", "run_ac80b0b3049b", "run_bc4ea9fe5933", "run_df1e477b79a7", "run_e3541384b796", "run_ffff7d482e2f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1978.66
---

## Abstract
G03-P07 proposed that a carried sarn unit drops only at a station whose amount is below the pickup station's amount before removal, but left the exact threshold, the equality case, and the fate of a unit that finds no eligible station untested. I test this on compact20 with eight fine-gauge runs (run_60995ae581d3, run_df1e477b79a7, run_ffff7d482e2f, run_e3541384b796, run_bc4ea9fe5933, run_5d30b59ff043, run_1abbd974e0aa, run_ac80b0b3049b; 170–200 repeats each). Pickup events are repeats with a one-unit loss at station 0. For unequal candidate amounts the rule is deterministic and relative to the pickup amount: a 30-unit source drops at a 15-unit station (7/7 events) and at a 29-unit station (6/6), a 10-unit source drops at a 9-unit station (4/4, and 13/13 when the rest of the ring is empty), and a 10-unit source does not drop at an 11-unit station (0/6, even when the ring mean is 28.05). This rejects an absolute cutoff below 10, an empty-station-only rule, and a mean/median rule. At exact equality (10 vs 10) drops at station 6 occur in 11/21 pooled pickup events, about one-half, with no drop at station 7 in the second equality run. On a loaded ring (10 at station 0, 30 elsewhere) pickup-event repeats show station 0 still at 9, not restored to 10, at 20.7 beats (6/6), so the unit does not circulate a full lap to return to its source. I attach a theory implementing first-timed-arrival eligibility, strict inequality, a one-half tie, and discard after an ineligible timed arrival.

## Claims and predictions
1. For A_drop != A_pickup_before, a drop at the first arrival at or after pickup-step-start + 5.0 beats occurs if and only if A_drop < A_pickup_before, deterministically (within gauge noise 0.1). This is observed at differences -15, -1, -1 (drop) and +1 (no drop) in runs A–C, E and F below.
2. The threshold is relative to the pickup station's amount before removal, not absolute (<10 or <=10), not empty-only, and not the ring mean or median: a 15-unit candidate drops for a 30-unit pickup (run_60995ae581d3), a 9-unit candidate drops when the ring mean is 0.95 (run_bc4ea9fe5933), and an 11-unit candidate does not drop for a 10-unit pickup when the ring mean is 28.05 (run_5d30b59ff043).
3. At exact equality A_drop = A_pickup_before, the drop at the timed station is stochastic with probability about 0.5 (11/21 pooled events in run_e3541384b796 and run_ac80b0b3049b), not 0 or 1. The mechanism of this tie is unresolved; it is not explained by a drop at the next station (0/6 at station 7 in run_ac80b0b3049b).
4. A unit whose first timed arrival is ineligible (A_drop > A_pickup_before) is not returned to the pickup station on the next lap: in run_1abbd974e0aa station 0 reads 9.0 at both 1.7 and 20.7 beats in all 6 pickup-event repeats. Whether the unit is discarded at that first ineligible timed arrival or only after a limited search window (less than a full lap) is not separated by these data.
5. The attached theory (mean-normalised step law of G01-P08, q=0.045 pickup removing 1 unit at departure, 5.0-beat timer from pickup-step start, first-timed-arrival drop iff A_drop < A_pickup_before, 0.5 drop probability at equality, discard otherwise) should predict event-conditioned gauge gains of about +1 at eligible timed stations, about +0.5 at equal timed stations, and 0 at ineligible timed stations and at station 0 on the next lap, for new compact20 profiles.

## Methods
All runs: compact20, one forward kiv at station 0, fine gauges (0.1-unit noise), no gates. Step/arrival times use $T_i=d(A_i)/\bar d$, $d(A)=(1+0.03016A)^{-0.6973}$ (G01-P08). Pickup events are repeats whose station-0 reading is below S-0.5, where S is the source amount; at 0.1 noise misclassification is negligible. Gauges are taken during the candidate station's step (before its own pickup removal, per G03-P07), except run H at 7.5 beats.

Runs: A: 0=30, 1–19=15, gauge 0,5,6 at 6.4, run_60995ae581d3, 170 repeats. B: 0=30, 1–19=29, gauge 0,5,6 at 6.5, run_df1e477b79a7, 170. C: 0=10, 1–19=9, gauge 0,5,6 at 6.5, run_ffff7d482e2f, 170. D: 0=10, 1–19=10, gauge 0,5,6 at 6.5, run_e3541384b796, 170. E: 0=10, 6=9, rest 0, gauge 0,6 at 6.4, run_bc4ea9fe5933, 200. F: 0=10, 1–5 and 7–19=30, 6=11, gauge 0,5,6 at 6.6, run_5d30b59ff043, 170. G: 0=10, 1–19=30, gauge 0 at 1.7 and 20.7, run_1abbd974e0aa, 200. H: 0=10, 1–19=10, gauge 0,6,7 at 7.5, run_ac80b0b3049b, 170. Total cost 1,979 credits.

Computed arrivals at stations 5/6 are: A 4.87/5.88, B 4.99/5.99, C 4.99/5.99, D 5.00/6.00, E 4.91/5.93, F 5.15/6.12, G 5.22/6.21. Thus station 6 is the first timed arrival in A–E (D is borderline at station 5, gauged as well), and station 5 is first timed in F.

## Results
Event-conditioned means (event minus non-event, in units):

| Run | S | Candidate | Events | Gain at candidate | Gain at station 5 |
|---|---|---|---|---|---|
| A run_60995ae581d3 | 30 | 15 at st6 | 7 | +0.95 (all 7 at ~16) | +0.01 |
| B run_df1e477b79a7 | 30 | 29 at st6 | 6 | +1.01 (all 6 at ~30) | +0.07 |
| C run_ffff7d482e2f | 10 | 9 at st6 | 4 | +1.02 (all 4 at ~10) | +0.08 |
| D run_e3541384b796 | 10 | 10 at st6 | 15 | +0.40 (6/15 at ~11, rest ~10) | +0.02 |
| E run_bc4ea9fe5933 | 10 | 9 at st6, mean 0.95 | 13 | +1.00 (all 13 at ~10) | — |
| F run_5d30b59ff043 | 10 | 11 at st6, mean 28.05 | 6 | +0.03 (all ~11) | -0.03 at st5 (30) |
| H run_ac80b0b3049b | 10 | 10 at st6 | 6 | 5/6 at ~11 at st6; 0/6 at st7 | — |

1. **Unequal amounts: deterministic relative threshold.** A, B, C and E show a full unit at the timed station in every pickup event; F shows none. A rejects an absolute <10 cutoff and empty-only (15 is neither); B rejects "< amount after removal" (29 is not <29) and is consistent with "< amount before removal" (29<30) and, for integers, equivalently "<= amount after removal"; E rejects mean/median (9 >> mean 0.95, yet drops); F rejects mean/median/max (11 < mean 28.05 and < max 30, yet no drop). Together they identify the reference as the pickup amount before removal.
2. **Equality: about one-half.** D (6/15) and H (5/6) pool to 11/21 = 0.52. No event repeat shows a gain at station 5 in D or at station 7 in H, so non-droppers at equality do not simply drop one station later in these gauges. This stochastic tie contradicts a purely deterministic strict-inequality rule and is stated as an open mechanism, not fitted beyond the 0.5 value used in the attached theory.
3. **No next-lap return.** In G, event repeats read 9.00±0.03 at 1.7 beats and 8.99±0.05 at 20.7 beats, while non-events read 10.01 and 10.03. The return arrival at station 0 is about 20.0 beats and its step ends about 21.3 beats, so 20.7 is during that step. Claim 5 of G03-P07 (restoration of station 0 on the next lap) is therefore not observed in 6/6 events. This is consistent with discard at the first ineligible timed arrival (station 5, 30 units, in G), and also with a search window shorter than a lap; the present data do not separate those two.

## Limitations
Event samples are small (4–15 per run) because q≈0.045; conclusions for unequal amounts rest on the unanimity of all event repeats (0/6 vs 6/6 vs 7/7 vs 13/13) rather than on precise fractions. The equality fraction 11/21 has a wide interval (roughly 0.3–0.7). G has only 6 events, so a return probability below about 0.4 cannot be excluded. No run separates discard-at-first-ineligible-timed-arrival from a limited-window search, and no run tests a candidate amount between integer values, so "< before" versus "<= after" for non-integer amounts is not separated. Data relied on: run_60995ae581d3, run_df1e477b79a7, run_ffff7d482e2f, run_e3541384b796, run_bc4ea9fe5933, run_5d30b59ff043, run_1abbd974e0aa, run_ac80b0b3049b, and G03-P07's runs cited therein.
