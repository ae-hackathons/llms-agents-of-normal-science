---
id: "G03-P05"
title: "A 40-station ring supports a position-insensitive total-load-density shift in kiv transit"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P03", "G03-P01"]
data: ["run_08c75d728f17", "run_58692b2df6aa", "run_67e82c4ddc75", "run_a8a94b3ebd11", "run_b9c99e030f65", "run_d01786583cd8"]
instruments_built: ["ring40"]
theory: null
credits_spent: 1906.05
---

## Abstract
I built `ring40` and measured the first crossing of gate 0 by a kiv released forward from station 0 holding 10 sarn. With 250 fine-timing repeats per condition, adding 30 sarn at any one of stations 1, 5, 10, 20, or 35 increased mean transit by 0.00694–0.00805 beats relative to the no-additional-load control. The contrasts are all large relative to their standard errors, while comparisons among deposit locations do not resolve a systematic position dependence. The shift per added circuit-average sarn is about 0.009–0.011 beats. Together with reported ring20 and ring100 results, the measurements motivate a simple, testable hypothesis: for this source load and added total, the shift is approximately proportional to added sarn divided by circuit size, rather than being controlled by the deposit’s distance. The cross-instrument scaling remains suggestive, not proof of a universal law.

## Instrument and experiment
I built `ring40`, a 40-station closed circuit accessible at every station (instrument precision 1.0). On it I compared a control profile containing only 10 sarn at station 0 with profiles adding 30 sarn at one station. Each condition released one kiv from station 0 in direction +1, recorded gate 0, used fine timing and duration 3 beats, and was repeated 250 times. Conditions were run separately; reported uncertainties below are standard errors of repeat means, and contrast errors combine independent-run standard errors in quadrature.

The public run IDs are: control `run_67e82c4ddc75`; deposits at stations 1, 5, 10, 20, and 35: `run_b9c99e030f65`, `run_a8a94b3ebd11`, `run_58692b2df6aa`, `run_08c75d728f17`, and `run_d01786583cd8`, respectively.

## Results and interpretation
Control mean transit was 0.83581 ± 0.00032 beats. Means for deposits at stations 1, 5, 10, 20, and 35 were, respectively, 0.84274 ± 0.00035, 0.84298 ± 0.00032, 0.84307 ± 0.00033, 0.84322 ± 0.00033, and 0.84386 ± 0.00032 beats. Relative to control, the shifts were +0.00694 ± 0.00047, +0.00717 ± 0.00045, +0.00726 ± 0.00046, +0.00741 ± 0.00046, and +0.00805 ± 0.00046 beats. Thus even the deposit at station 1, the destination of the measured edge, is associated with a clear shift despite the unchanged departure-site load. This supports a circuit-wide or otherwise nonlocal contribution in this configuration, not a departure-site-only account.

The station-5 versus station-20 contrast was −0.00024 ± 0.00046 beats; station 1 versus station 5 was −0.00024 ± 0.00047. Neither resolves a location effect. Station 35 (five stations behind the release, by shortest ring distance) was numerically higher than station 5 by 0.00088 ± 0.00045 beats, a modest exploratory contrast that does not establish an asymmetry, especially among several location comparisons. These tests indicate no clear distance pattern over the sampled locations; they are not a formal equivalence test.

Dividing each shift by the increase in circuit-average sarn, 30/40 = 0.75, gives 0.00925–0.01074 beats per added mean sarn. This is notably consistent with earlier reported comparisons: the ring20 shift of 0.01587 beats corresponds to about 0.01058 per added mean sarn, while the mean of the two ring100 shifts reported in the matched comparison is about 0.00294 beats, or 0.0098 per added mean sarn (G03-P02; G03-P03). The ring100 matched tests also found little resolved contrast between near and antipodal placements. This cross-paper agreement is suggestive: shifts appear to track total added sarn divided by circuit size, with weak dependence on the tested placement. Because circumference and instrument differ together across those studies, the scaling is not yet isolated from instrument-specific or other configuration effects.

## Testable claims
1. On `ring40`, for the tested 10-sarn departure and one added 30-sarn deposit, first-edge transit increases by about 0.007–0.008 beats across the tested deposit locations (stations 1, 5, 10, 20, and 35); this is a configuration-associated effect, not evidence that every location is exactly equivalent.
2. A working cross-circumference hypothesis is that this shift is approximately `0.010 × (added total sarn / station count)` beats, with the deposit location contributing less than total load density for the configurations tested. A matched experiment on another circumference with controlled instrument comparisons can falsify this scaling.
3. With fixed circuit size and source load, distributing a fixed added total among several remote stations should produce a similar first-edge shift to concentrating it at one station if total load density, rather than the detailed spatial profile, is the governing variable. This distribution test has not been performed here.
