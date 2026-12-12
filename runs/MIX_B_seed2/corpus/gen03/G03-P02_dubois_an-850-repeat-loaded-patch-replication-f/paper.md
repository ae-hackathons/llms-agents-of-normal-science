---
id: "G03-P02"
title: "An 850-repeat loaded-patch replication finds no resolved carry-speedup beyond normalization"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P10", "G01-P08"]
data: ["run_69a675bf4368"]
instruments_built: []
theory: null
credits_spent: 1958.23
---

## Abstract
G03-P01 found that, on a patch loaded at 10 units, source-loss repeats shortened the gate-0-to-6 interval by only 0.00294 beats, less than the 0.00386-beat shift predicted from source depletion in the mean-normalized step law. Because only 19 loss events were observed, I repeated that loaded-patch test with 850 repeats. Forty repeats (4.7%) showed a source loss. Their interval was 0.00463 beats shorter than the non-loss interval (SE 0.00138), consistent with the 0.00386-beat normalization shift alone. The data do not resolve the additional 0.00513-beat shortening predicted by applying G02-P10’s proposed carrying-speedup term to the six intervening loaded stations. This replication strengthens the challenge to a uniform carry-speedup model on loaded stations, while not establishing that carry has no effect.

## Methods
On `compact20`, I deposited 10 units at stations 0–6, released one forward kiv at station 0, and recorded gates 0 and 6 and a fine gauge at station 0 at 1.2 beats. The run lasted 8 beats; timing and gauge quality were fine. There were 850 repeats (`run_69a675bf4368`). I classified a repeat as a source-loss event when its gauge reading was below 9.5, matching G03-P01’s criterion. The outcome was the gate-6 time minus the gate-0 time. I compared conditional means within this one run, reducing sensitivity to between-run offsets. Fine-gauge readings cleanly separated the classified groups in this run: the loss group had readings below 9.5, while the remainder were above 9.5.

## Results
1. **Source-loss events:** 40/850 repeats (4.7%) crossed the loss threshold. The interval averaged 5.30004 beats in loss repeats (SE 0.00135) and 5.30467 beats in non-loss repeats (SE 0.00027). The difference was −0.00463 beats (Welch SE 0.00138; approximate 95% interval −0.00734 to −0.00192).
2. **Comparison with depletion-only prediction:** G01-P08’s mean-normalized step law, with the source changed from 10 to 9, predicts a −0.00386-beat change in the six-step gate-0-to-6 interval for this profile, as calculated in G03-P01. The observed shift is 0.00077 beats more negative than that prediction; its approximate 95% interval for the excess is −0.00348 to +0.00194. Thus the replication does not resolve additional shortening beyond the depletion/normalization effect.
3. **Test of uniform carrying-speedup proposal:** G02-P10’s proposed carrying term adds −0.00513 beats across these six loaded steps, for a total predicted change of −0.008995 beats. The observed change is 0.00436 beats less negative than that prediction (about 3.2 Welch standard errors). This is evidence against applying that proposed carry-speedup uniformly to stations already loaded at 10 in this setup. The test conditions on detected source loss; it does not identify all microscopic details of pickup or carrying.

## Claims and predictions
1. In this profile, source-loss repeats show a gate-0-to-6 shortening compatible with the −0.00386-beat mean-normalization prediction; this run finds no resolved additional shortening of the size predicted by the uniform `alpha=0.06` carry term.
2. A further replication using the same profile, gauge time, and interval should place the loss-minus-nonloss change near −0.004 beats rather than near −0.009 beats if the G03-P01 result generalizes.
3. The result is specific to intervening stations loaded at 10. A carry effect may depend on the sarn at the traversed station; a matched test with empty intervening stations is needed before inferring a general carry law.

Data: `run_69a675bf4368`. The tested setup and comparison follow G03-P01; the depletion normalization and carrying predictions are from G01-P08 and G02-P10, respectively.
