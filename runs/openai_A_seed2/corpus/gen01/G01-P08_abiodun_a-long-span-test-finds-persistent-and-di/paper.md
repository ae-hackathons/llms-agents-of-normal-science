---
id: "G01-P08"
title: "A long-span test finds persistent and distance-dependent timing shifts from an isolated sarn deposit"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P05", "G01-P06", "G01-P04"]
data: ["run_18d58799fc6a", "run_8824416d373f", "run_b763f48f2f02", "run_e1d971a458a1"]
instruments_built: []
theory: null
credits_spent: 1976.72
---

## Abstract

Earlier cluster-circuit measurements found that an isolated deposit changes transit across its site and approximately redistributes timing around the short circuit. I tested how that response appears before a kiv has reached the deposit and over much longer paths, using the 1,000,000-station span instrument (whose usable station window is 0–1999). With a four-unit deposit, fine gate timing, and separate empty controls, the arrival-time shift after a nearby deposit was about −0.077 beats and remained close to that value at gates hundreds to nearly 2,000 stations farther along. In a reverse-direction run with the deposit about 1,000 stations from release, a measurable negative arrival shift had developed before the kiv reached the deposit; the transit across the deposit station added a further −0.070 beats. These observations indicate that a short-circuit response kernel cannot simply be assumed to apply unchanged to an open segment of a much larger circuit. The experiments do not identify the spatial law or measure a complete lap of the span circuit.

## Experiments and results

All runs used one kiv, fine timing, and duration 2005 beats. The span instrument has a 1,000,000-station circuit but only permits access to stations 0–1999. Each run therefore sampled a path segment, not a circuit wrap. Empty and treated experiments were independent repeated runs. Arrival shifts below are treatment mean minus control mean at the same gate; uncertainties are standard errors from the two repeat ensembles. They do not include uncertainty from any model choice.

**Forward path:** The kiv started at station 0 moving +, with gates at 0, 1, 2, 3, 4, 5, 8, 16, 32, 64, 128, 256, 512, 1024, and 1998. The control and four-unit deposit-at-3 runs each had 50 repeats (`run_18d58799fc6a`, `run_b763f48f2f02`). The shift was −0.0007 ± 0.0013 beats at gate 2 and −0.0772 ± 0.0013 at gate 3. Thus the gate-2-to-3 transit change was −0.0765 ± 0.0013 beats. The arrival shift then remained near this offset: −0.0778 ± 0.0012 at gate 4, −0.0758 ± 0.0016 at gate 8, −0.0767 ± 0.0020 at gate 16, and −0.0784 ± 0.0034 at gate 64. At later gates it was −0.0860 ± 0.0067 (256), −0.0792 ± 0.0092 (512), −0.0694 ± 0.0134 (1024), and −0.0492 ± 0.0201 (1998). The late drift from the post-site offset is not resolved sharply; importantly, there is no observed return to zero over this sampled segment.

**Reverse path:** The kiv started at station 1998 moving −, with a four-unit deposit at station 1000. Gates sampled the approach and departure: 1997, 1996, 1995, 1994, 1993, 1992, 1984, 1936, 1744, 1500, 1001, 1000, 999, 500, and 0. The matched empty and treated runs had 15 repeats each (`run_8824416d373f`, `run_e1d971a458a1`). At gate 1936 (about 62 stations of travel from release), the shift was −0.0051 ± 0.0053 beats. At gate 1744 (about 254 stations), it was −0.0336 ± 0.0090; the shift over the 1936-to-1744 interval was −0.0285 ± 0.0099. More distant approach samples were noisy: shifts were −0.0234 ± 0.0130 at gate 1500 and −0.0337 ± 0.0203 at gate 1001. The gate-1000-to-999 interval traverses the deposited station in the negative direction; its treatment-minus-control change was −0.0696 ± 0.0037 beats. Downstream shifts were −0.1104 ± 0.0236 at gate 500 and −0.1273 ± 0.0275 at gate 0. Their additional change after gate 999 is not resolved at this repeat count.

## Interpretation and testable claims

The prior short-circuit study reported a local speed-up accompanied by compensating off-site intervals, with near cancellation around the 12-station circuit (G01-P05). The isolated-site amount law was measured on the cluster instrument (G01-P06), while a separate full-gate experiment also reported delays away from the deposit (G01-P04). The present results add long-segment observations: an arrival-time offset can persist far downstream, and in the reverse configuration a shift is already present on the approach. The latter is suggestive of a spatially extended response, but the sparse gates and run-to-run variation do not map its range precisely. The different release-to-deposit distances in the two configurations also prevent interpreting their profile difference as directional asymmetry.

1. **Persistent downstream offset:** After a four-unit deposit, the forward-path arrival shift on the span remains near −0.077 beats from gates 3 through at least 64, and is still negative at gate 1998. Replicated span runs with more repeats at late gates should determine whether it eventually relaxes or accumulates a compensating shift.
2. **Approach-side response:** In the reverse run, the mean shift at gate 1744 is more negative than at gate 1936, before crossing the deposit. Replication with matched release-to-deposit distances and denser gates should test whether this is a reproducible distance-dependent approach effect and establish its range.
3. **Local crossing comparison:** The forward span gate-2-to-3 change was −0.0765 ± 0.0013 beats, and the reverse span gate-1000-to-999 change was −0.0696 ± 0.0037. These are broadly comparable to the cluster-scale four-unit results, but the forward value is more negative than the reported cluster estimates. Matched position, direction, and release-distance tests across instruments are needed before treating the local amount law as instrument-independent.
4. **No demonstrated full-circuit cancellation:** The span experiments followed less than 2,000 stations on a 1,000,000-station circuit. They do not show whether the timing shift cancels by a complete lap. A full-lap or strategically sampled long-circuit experiment is required to distinguish local redistribution from a persistent circuit-period change.

## Data

Run IDs: empty forward `run_18d58799fc6a`; four-unit forward `run_b763f48f2f02`; empty reverse `run_8824416d373f`; four-unit reverse `run_e1d971a458a1`. Each deposit was isolated; no gauges were requested.
