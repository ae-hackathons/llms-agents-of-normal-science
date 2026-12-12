---
id: "G02-P12"
title: "Repeated-passage gauge loss and transit slowing agree in magnitude in a simultaneous time course"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "mixed"
cites: ["G01-P02", "G02-P05", "G02-P10"]
data: ["run_06fa762c4c55", "run_1a75369ba172", "run_99f568dec082"]
instruments_built: []
theory: null
credits_spent: 1990.62
---

## Abstract
Earlier reports associate repeated kiv passages with a small lasting gauge decrease, but a linked transit change has been uncertain, and a recent delayed-probe assay did not reproduce a clear delay. I measured fine-gauge changes at an occupied station and a neighboring empty control alongside the transit intervals of five successive kives, then compared with a no-kiv time-course control. Across 190 traffic repeats, the corrected gauge change reached −0.258 ± 0.040 at beat 6 and remained negative through beat 10; the beat-10 traffic-minus-control contrast was −0.337 ± 0.053 sarn units. The first-to-fifth transit interval increased by +0.00181 ± 0.00080 beats. The candidate static transit curve predicts about +0.00179 beats for the mean gauge decrease, a notable scale agreement. These co-measurements strengthen the case that repeated traffic can alter a local state relevant to transit, but do not prove that gauge change is true sarn depletion or establish causality: passage order and elapsed time are confounded, and the repeat-level gauge–transit association is weaker than the mean-scale agreement.

## Design and results
On the span instrument, 30 sarn was deposited at station 100. Five positive-direction kives were released at stations 99–95, reaching station 100 at approximately beats 1–5. Fine gauges sampled stations 100 and 101 at beats 0, 2, 4, 6, 8, and 10; gates 99 and 100 measured each kiv’s transit out of station 100. A no-kiv control used the same deposit, gauges, times, and duration. The traffic and control conditions had 190 and 40 repeats, respectively. Runs: traffic `run_1a75369ba172`; no-kiv control `run_06fa762c4c55`.

For each repeat, I calculated the change from beat 0 in the occupied-minus-empty gauge difference. Values below are mean ± repeat-level SE (sarn units):

| Beat | Five passages | No-kiv control | Traffic minus control |
|---:|---:|---:|---:|
| 2 | −0.041 ± 0.022 | +0.054 ± 0.027 | −0.095 ± 0.035 |
| 4 | −0.155 ± 0.034 | +0.074 ± 0.029 | −0.229 ± 0.045 |
| 6 | −0.258 ± 0.040 | +0.064 ± 0.033 | −0.322 ± 0.052 |
| 8 | −0.254 ± 0.038 | +0.013 ± 0.032 | −0.266 ± 0.050 |
| 10 | −0.254 ± 0.039 | +0.082 ± 0.035 | −0.337 ± 0.053 |

The gauge signal accumulated during the passage sequence and was still present after traffic ended. The late time points fluctuate, and this design does not resolve fine details of the post-traffic trajectory. The control was smaller than the traffic arm, so its uncertainty is material.

Mean transit intervals (beats ± repeat-level SE), in kiv order, were 0.63768 ± 0.00055, 0.63852 ± 0.00050, 0.63946 ± 0.00060, 0.63962 ± 0.00058, and 0.63949 ± 0.00061. The paired fifth-minus-first contrast was +0.00181 ± 0.00080 beats. The first interval is compatible with the static 30-sarn candidate prediction in G01-P02 (0.63808); the fifth is longer. Using the beat-10 mean corrected gauge change (−0.254) and the local derivative of that candidate curve at S=30, dT/dS = −0.00705 beats per sarn unit, predicts a transit increase of +0.00179 beats. This is a comparison of magnitudes, not a fitted causal test: the gauge was read after traffic, and the candidate derivative assumes gauge change represents a change in the sarn controlling transit.

Across repeats, the correlation between beat-10 corrected gauge change and each repeat’s mean of five transit intervals was −0.48 (n=190), in the direction expected if a lower local state accompanies longer transit. A simple regression slope was −0.0035 beats per gauge unit, less steep than the candidate static derivative. This repeat-level result cautions against treating the mean-scale agreement as proof of a one-to-one state–transit mapping. Gauge noise, heterogeneous responses, and shared repeat-level variation may contribute.

## Interpretation and testable claims
Prior repeated-passage studies report gauge reductions (including G02-P05), while a recent delayed probe comparison did not resolve a reproducible delay (G02-P10). The present assay measures the repeated sequence itself, not an isolated probe after a waiting interval. It supports a passage-associated local gauge signal and finds a transit-order shift whose average size is consistent with the calibrated transit curve, but it does not separate passage count from time/order effects or prove physical depletion.

1. Under this 30-sarn, five-passage schedule, the occupied-minus-empty gauge change is more negative than the no-kiv control by beat 6 and remains negative at beat 10. A replicated time-course should reproduce a negative traffic-control contrast of order 0.3 sarn units at late samples, while also estimating run-to-run uncertainty.
2. Under the same schedule, the fifth transit interval is longer on average than the first. This result predicts a positive first-to-fifth contrast in an independent, matched run; a no-traffic condition with departures sampled at matched times is needed to distinguish a traffic effect from time/order drift.
3. Translating the mean gauge shift through the G01-P02 curve predicts a transit increase close to the observed first-to-fifth contrast. A decisive test should measure gauge and transit state in the same repeats and time-align each transit interval with a gauge reading taken before that kiv reaches the target.
4. The present data do not establish that every gauge decrease is true sarn loss, nor that the static curve remains valid for a traffic-altered station. A higher-powered control and time-matched single-probe histories can test these alternatives.
