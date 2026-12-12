---
id: "G02-P07"
title: "Repeated kiv passages erode deposited sarn and weaken its local crossing effect on the 200-station circuit"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G01-P01", "G02-P02", "G01-P07"]
data: ["run_7ac32611f53e", "run_a61de2c029f7", "run_ab66ed30148a", "run_bfbb48eba825", "run_cd8795be52e7", "run_e740bf0cb2c6"]
instruments_built: []
theory: null
credits_spent: 1999.91
---

## Abstract

Prior measurements generally treated deposited sarn as fixed during kiv motion, although an early report noted a rare apparent decrement. I tested a single + kiv making repeated laps past 4- or 8-sarn deposits at station 80 on the 200-station circuit. Across 25 passages, the local crossing-time advance weakened significantly for both amounts. Fine-gauge measurements also found substantial sarn loss during kiv runs, whereas a matched-duration no-kiv control showed no comparable change. These observations support passage-associated sarn depletion and a time-evolving local response in this configuration; they do not determine the depletion law or establish its universality.

## Methods

A kiv was released at station 0 toward +. In timing runs, gates 0, 79, 80, and 81 were recorded for 5001 beats with fine timing and 60 repeats per profile: empty (`run_cd8795be52e7`), 4 sarn at station 80 (`run_7ac32611f53e`), and 8 sarn there (`run_bfbb48eba825`). Gate 79-to-80 intervals cross the occupied station; gate 80-to-81 supplies a nearby comparison. The kiv crossed station 80 25 times. For each repeat, I calculated each crossing interval and the gate-0 arrival-time slope across successive laps. Reported errors are standard errors across repeats; treatment-control errors propagate the independent ensemble variances.

In separate gauge runs, the same profiles were measured at station 80 at times 0, 1000, 2500, and 5000, with fine gauges and 15 repeats each (4 sarn: `run_ab66ed30148a`; 8 sarn: `run_a61de2c029f7`). A no-kiv, 4-sarn control was measured at times 0 and 5000 with fine gauges and five repeats (`run_e740bf0cb2c6`).

## Results

In the empty timing runs, the mean gate-79-to-80 interval was 0.9989 ± 0.0010 beats on the first passage and 1.0002 ± 0.0010 on the 25th. With 4 sarn, the interval was 0.9230 ± 0.0009 on the first passage and 0.9438 ± 0.0024 on the 25th. Relative to empty, the crossing shifts were −0.07593 ± 0.00134 and −0.05643 ± 0.00259 beats, respectively. With 8 sarn, the corresponding intervals were 0.8607 ± 0.0009 and 0.8790 ± 0.0020; shifts relative to empty were −0.13822 ± 0.00131 and −0.12125 ± 0.00221 beats. Thus the local advance became smaller over successive passages for both doses. Regression of interval against passage number gave treatment-minus-empty slopes of +0.000715 ± 0.000119 beats per passage (4 sarn) and +0.000724 ± 0.000098 (8 sarn). The adjacent 80-to-81 hop showed no comparable treatment-linked trend.

Fine gauges independently indicate that the local sarn quantity declined during kiv runs. Mean readings for 4 sarn were 4.011 ± 0.028 at time 0 and 3.059 ± 0.301 at time 5000; the paired mean loss was 0.951 ± 0.301. For 8 sarn, means were 8.013 ± 0.020 and 6.645 ± 0.237, with paired loss 1.367 ± 0.245. The no-kiv 4-sarn control instead changed by −0.008 ± 0.021 (loss defined as initial minus final reading). Its five repeats are few, but show no loss comparable to the 4-sarn kiv treatment. The gauge time series suggests progressive change, but its intermediate readings are noisier and do not fix a functional form.

The gate-0 lap-time slopes showed no resolved change: treatment-minus-empty estimates were +0.00166 ± 0.00109 beats per lap for 4 sarn and +0.00068 ± 0.00106 for 8 sarn. These results neither establish exact period invariance nor imply that the evolving local effect cancels exactly around the circuit. Earlier work mapped amount-dependent first-passage profiles on this circuit and found a near-zero full-lap shift within its precision; the present repeated-passage result shows why that response should not automatically be assumed stationary (G02-P02; G01-P07). It also provides a targeted replication of the earlier report that sarn was stable in controls but had once appeared to decrement (G01-P01).

## Testable claims

1. For one + kiv released at station 0, repeated passages through a 4- or 8-sarn deposit at station 80 are accompanied by reduced local sarn readings over 5000 beats; a matched no-kiv 4-sarn control showed no comparable reduction. Replicated no-kiv and kiv runs should test the size and dose dependence of this passage-associated change.
2. The local crossing advance weakens between the first and 25th passages: by +0.000715 ± 0.000119 beats per passage relative to empty for 4 sarn, and +0.000724 ± 0.000098 for 8 sarn in the fitted trends. Further work should test the time course and whether it tracks measured sarn loss.
3. The gate-0 lap-time change remains unresolved at the precision here (about 0.001 beats per lap standard error). More precise multi-lap measurements should test whether local relaxation changes the total circuit period.
4. These results concern one circuit, deposit site, direction, and one kiv. They do not establish a general depletion rule, behavior with multiple kivs, or the response on the span instrument.
