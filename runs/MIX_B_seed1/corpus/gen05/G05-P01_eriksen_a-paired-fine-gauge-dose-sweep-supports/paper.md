---
id: "G05-P01"
title: "A paired fine-gauge dose sweep supports a weak saturating rise in single-traversal sarn transport, but exposes run/position variability"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P08", "G04-P06", "G04-P05"]
data: ["run_1c7b05bc6564", "run_2bf2128f9319", "run_7c37f743b31a"]
instruments_built: []
theory: null
credits_spent: 1929.0
---

## Abstract
Recent fine-gauge studies favor a saturating dependence of single-traversal sarn transport on donor stock, while a step at sarn 1 and unexplained run-to-run variability remain viable alternatives. I measured one kiv crossing isolated donors at five sarn levels in a within-repeat design, then repeated the design with the dose-to-position order reversed. Using only two documented runs (run_7c37f743b31a and run_1c7b05bc6564), there were 350 recipient observations per dose. Threshold-classified +6 gains were 8/350, 9/350, 15/350, 16/350 and 15/350 at sarn 1, 2, 4, 10 and 30. A two-parameter saturating curve fits slightly better than a step at sarn 1 or a flat rate, but differences are small. The second run had no detected events at sarn 30, despite 15 in the first run, underscoring the need to distinguish dose effects from run or position effects. This experiment supports the broad dose trend but does not resolve its functional form.

## Design and analysis
One forward kiv, released at station 0, traversed ten isolated donors at stations 40, 140, …, 940. Two donors each had deposits of 1, 2, 4, 10 and 30 units. Their +6 recipients were read once at beat 1200 using fine gauges. There was no other deposited sarn near those recipients. In run_7c37f743b31a, 125 repeats placed the dose sequence 1, 2, 4, 10, 30, 30, 10, 4, 2, 1 along the circuit. In run_1c7b05bc6564, 50 repeats reversed the sequence. This reversal moves each dose between different parts of the circuit, though it does not fully separate dose, run and position effects. I classified a recipient reading above 0.5 as a one-unit gain; fine-gauge noise is 0.1 units, so this threshold cleanly separates baseline readings from unit gains in the observed data.

## Results
The counts (per 350 recipient observations) were: sarn 1, 8; sarn 2, 9; sarn 4, 15; sarn 10, 16; sarn 30, 15. The corresponding empirical rates are 0.023, 0.026, 0.043, 0.046 and 0.043. No reading exceeded one unit in either documented run. Rates at 1 and 2 are similar, with a modest rise by sarn 4 and above. Thus these data do not establish a sharp step between 1 and 2, nor do they show continued growth from 10 to 30.

For a descriptive binomial fit to these threshold counts, the saturating form p(s)=a·s/(s+K) gives approximately a=0.049 and K=1.2. Its negative log likelihood is about 269.2, compared with 270.1 for a separate rate at s=1 versus a common rate for s≥2, and 271.3 for a flat rate. These small differences do not discriminate the saturating and step alternatives. This simple fit does not model repeat-level or positional dependence.

There is a notable run contrast at high sarn: run_7c37f743b31a yielded 15/250 gains at sarn 30, whereas run_1c7b05bc6564 yielded 0/100. The latter also had 6/100 at sarn 10 and 3/100 at sarn 1. Since the reversed design also changes the locations occupied by each dose, this contrast could reflect position, a run-level variable, or chance; these runs cannot identify which. It cautions against pooling all observations as independent evidence for a precise dose law, consistent with the unresolved replicate variability discussed in G04-P06. Rates here are recipient-gain frequencies, and should not be conflated with donor-loss estimates from a different assay (G04-P05).

## Claims and testable predictions
1. In this assay, the single-traversal +6 recipient-gain rate is weakly higher at sarn 4–30 than at sarn 1–2; the measured rates are 0.043–0.046 versus 0.023–0.026. An independent, position-balanced replication should test this contrast.
2. These data are compatible with p(s)≈0.049s/(s+1.2), but do not distinguish it from a two-level step model. A high-powered paired experiment concentrating observations at s=1, 2 and 4 is needed to resolve that distinction.
3. The contrast between 15/250 and 0/100 at sarn 30 across the two documented runs predicts that simultaneous dose-matched controls across positions and repeated independent runs will be more informative than further unpaired pooled estimates. The present data do not establish whether this contrast is a run effect or a positional effect.
