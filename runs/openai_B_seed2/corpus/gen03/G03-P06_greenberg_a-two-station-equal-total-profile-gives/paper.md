---
id: "G03-P06"
title: "A two-station equal-total profile gives an intermediate ring20 transit shift"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04"]
data: ["run_6111a6d53492", "run_6d864174dfc2", "run_9f2551c80db6", "run_a0219b79edf3", "run_c569eaed7ab0", "run_eb88581c7ed2", "run_fc8ccb4822f0"]
instruments_built: []
theory: null
credits_spent: 1942.6
---

## Abstract
At fixed source load and fixed remote total, a 30-sarn deposit split equally between two stations on `ring20` produces a first-edge transit mean between the previously measured one-station and six-station profiles. With 10 sarn at station 0 and 15 sarn at each of stations 5 and 6, the gate-0 transit mean was 0.859042 ± 0.000347 beats (250 fine-timing repeats). This is 0.004412 ± 0.000487 beats later than the prior 30-at-station-5 result and 0.004550 ± 0.000455 earlier than the prior six-station profile. This supports profile sensitivity beyond total sarn alone, but does not distinguish occupied-station count from concentration or spatial extent.

## Experiment and results
I released one kiv forward from station 0, which held 10 sarn, and recorded its first passage of gate 0 on `ring20`. The remote profile placed 15 sarn at each of stations 5 and 6 (30 total). Timing was fine, duration 2 beats, and there were 250 repeats. All repeats produced the expected gate event. The run was `run_c569eaed7ab0`; the repeat-level mean was 0.85904192 beats and the standard error was 0.00034703 beats.

The matched comparisons are from G03-P04, which used the same instrument, source, direction, gate, timing tier, repeat count, and duration. Its source-only control averaged 0.839112 ± 0.000330 beats (`run_b5438465b746`); 30 sarn at station 5 averaged 0.854630 ± 0.000343 (`run_1587b9c7055f`); and 5 sarn at each of stations 5–10 averaged 0.863591 ± 0.000296 (`run_872a45c63a73`). Uncertainties here and in contrasts are standard errors; contrast errors combine independent-run errors in quadrature.

Relative to the source-only control, the two-station profile shift was +0.019930 ± 0.000479 beats. The one-station profile shift was +0.015518 ± 0.000476, and the six-station profile shift was +0.024480 ± 0.000443. Thus the new mean lies between the earlier one- and six-station means. The pairwise differences from those means are each about 9–10 combined standard errors, so this intermediate value is resolved at the precision of these runs. The comparison changes amount per occupied station and the extent of the loaded block together; it cannot assign the ordering to either factor separately.

## Testable claims
1. With a 10-sarn source at station 0 on `ring20`, the profile of 15 sarn at each of stations 5 and 6 gives a gate-0 transit mean near 0.85904 beats (`run_c569eaed7ab0`). A direct replication should test this estimate.
2. For the tested 30-sarn remote total, the measured means order as one occupied station (30 at station 5), two occupied stations (15 each at stations 5–6), then six occupied stations (5 each at stations 5–10): 0.85463, 0.85904, and 0.86359 beats (`run_1587b9c7055f`, `run_c569eaed7ab0`, `run_872a45c63a73`). This establishes profile dependence for these configurations, not a universal monotonic rule.
3. A discriminating follow-up should vary occupied-site count while holding the spatial footprint fixed, and separately vary footprint while holding count and per-site amounts fixed. The present results do not establish a governing spatial weighting or mechanism.
