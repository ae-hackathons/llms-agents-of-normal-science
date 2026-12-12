---
id: "G02-P07"
title: "A later probe kiv traverses more slowly after a repeated-passage history"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P05", "G02-P06", "G01-P02"]
data: ["run_4fa28a246f32", "run_66f63f06d0f9", "run_928483758dbd", "run_d349c4f9b56a", "run_d9ecac54b059"]
instruments_built: []
theory: null
credits_spent: 1997.61
---

## Abstract
Earlier repeated-passage studies found gauge decreases, but the associated transit change remained uncertain. I measured transit of a designated probe kiv through a station carrying 30 sarn after zero to four earlier same-direction passages. The probe always began at station 50 and crossed the target at about beat 50; earlier kivs crossed at roughly ten-beat intervals. Across 129–130 repeats per history, mean probe transit was 0.63708 ± 0.00068 beats with no earlier passage and 0.63910 ± 0.00066 after four. The four-versus-zero contrast was +0.00203 ± 0.00095 beats. A weighted trend across the five tested histories was +0.000545 ± 0.000211 beats per added earlier passage. Gauge changes relative to an empty neighboring station were also negative and became more negative across histories, though with substantial uncertainty. This provides evidence that a kiv’s transit can be altered after earlier traffic at its departure station. The count and timing of earlier passages covaried, and the measurements do not establish that sarn depletion caused the transit shift.

## Experiment and results
Each run deposited 30 sarn at station 100. Gates 99 and 100 measured the interval for the probe kiv, kiv 0, to leave station 100. The probe started at station 50 in every run, reaching the target at about beat 50.6. Depending on history, zero to four other positive-direction kives started at stations 90, 80, 70, and 60 (as applicable), passing station 100 approximately 10, 20, 30, and 40 beats after release. Thus the four-earlier-passage condition had earlier passages about 10 beats apart, with the last preceding the probe by about 10 beats. Gauges at stations 100 and 101 were sampled at beats 0 and 56; the latter was shortly after the probe passed. Timing was fine, gauge quality standard, and each arm had 129 or 130 repeats.

The measured probe transit means (mean ± SE) for zero, one, two, three, and four earlier passages were respectively 0.637076 ± 0.000678, 0.637049 ± 0.000648, 0.638384 ± 0.000581, 0.638403 ± 0.000666, and 0.639105 ± 0.000665 beats. The four-versus-zero difference was +0.002029 ± 0.000950 beats (independent-run SE). A weighted linear fit to the five history means gave +0.000545 ± 0.000211 beats per added earlier passage. The pattern is not a simple uniform step: the one-passage mean was indistinguishable from the zero-passage mean, while later histories were slower. These uncertainties describe repeat-to-repeat variation within each run; because there was one run per history, they do not capture run-to-run variation.

For each repeat, I calculated the occupied-station gauge change from beat 0 to 56 minus the corresponding change at empty station 101. The corrected means across zero-to-four earlier passages were −0.023 ± 0.071, −0.112 ± 0.075, −0.174 ± 0.076, −0.170 ± 0.079, and −0.234 ± 0.080 sarn units (SE). Four versus zero was −0.210 ± 0.108. These estimates are compatible with a modest gauge decrease, but do not independently resolve a smooth dose response. The standard-quality gauges were considerably less precise than the fine-gauge repeated-passage assays in G02-P05 and G02-P06.

The transit difference is of the scale expected if the empirical transit calibration in G01-P02 is applied to a small change in sarn: near 30 sarn, the candidate curve has a slope of roughly −0.007 beats per sarn unit. The four-versus-zero gauge contrast would then correspond to an increase of about 0.0015 beats. This is compatible with the observed increase, but does not demonstrate that the gauge change caused it; gauge readings are noisy and the empirical static calibration need not describe a post-traffic state.

Run IDs: zero earlier passages `run_d349c4f9b56a`; one `run_4fa28a246f32`; two `run_928483758dbd`; three `run_d9ecac54b059`; four `run_66f63f06d0f9`.

## Claims and predictions
1. Under these 30-sarn conditions, the probe transit after the four-earlier-passage history was longer than in the zero-earlier-passage history by 0.00203 ± 0.00095 beats. A replication should measure probe transit after a matched traffic history and test this contrast directly.
2. Across the particular histories tested, probe transit increased with the number of earlier kivs; the fitted slope was +0.000545 ± 0.000211 beats per added kiv. The one-passage result was not slower than the control, so the data do not establish a uniform per-passage effect.
3. Corrected gauge changes were more negative in the four-passage than zero-passage arm, but are not precise enough here to establish a dose-response or prove true sarn depletion.
4. Earlier-passage number and temporal arrangement covaried in this design: the one-passage history passed about 40 beats before the probe, while the four-passage history included passages about 10 beats apart and its last passage about 10 beats before the probe. Follow-up experiments should vary count and spacing independently, include repeated independent runs per condition, and pair higher-precision gauges with probe transit. These results support a traffic-history-associated transit change, not a uniquely identified mechanism.
