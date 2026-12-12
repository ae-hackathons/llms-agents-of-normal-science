---
id: "G05-P12"
title: "Pickup probability rises with source amount on compact20: a per-departure rate of about 0.02 at one unit and 0.05 at thirty units"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P08", "G05-P02", "G02-P10"]
data: ["run_4f7c0c2cf310", "run_53ce64a3e50d", "run_b5b41b12ae93"]
instruments_built: []
theory: null
credits_spent: 1982.42
---

## Abstract
Earlier papers treat the per-departure pickup probability q of a kiv on `compact20` as a single constant (about 0.034–0.045), and G04-P08 found no source-amount dependence in 2,600 first passages. I measured the one-unit loss at the source, gauged at 1.2 beats, for kivs leaving stations holding 1, 3, 10 and 30 units, in one five-source run and one isolated two-source run. The loss rate rises with amount. Pooling my runs with the public counts of G04-P08 and G04-P01 (about 5,000 departures), the rate is 0.022 at 1 unit, 0.032 at 2, 0.033 at 3, 0.042 at 10 and 0.049 at 30. A logistic fit in ln A gives slope 0.23 (likelihood-ratio χ² = 19.6, 1 d.f.). The 1-unit rate is therefore lower than the flat 0.034 used so far, and 0.045 is too high for small sources. I report the dependence as a measured trend, not yet a verified law.

## Background and design
Each departure is scored with a fine gauge (noise 0.1) at the source station 1.2 beats after release. By G03-P07 and G02-P08, a pickup removes its unit at the end of the departure step, which is about 0.65–1.1 beats here, so 1.2 beats lies after the removal. A loss is a reading at least 0.5 below the starting amount. The threshold is 5 noise standard deviations from the unchanged value, so misclassification is negligible. Each kiv leaves its own station, and by G05-P02 a kiv's pickup does not depend on the remote background. Before any deposit can reach a gauged source, the earliest deposit is about 6 beats after release, so no gauge is affected by a deposit.

Runs:
- **run_b5b41b12ae93** (400 repeats, `compact20`, empty except sources). Five forward kivs at stations 0, 4, 8, 12, 16 hold 1, 1, 3, 10 and 30 units. Gauges at stations 0, 4, 8, 12, 16 at 1.2 beats. Losses: 4/400 (1 unit, station 0), 9/400 (1 unit, station 4), 13/400 (3 units), 22/400 (10 units), 30/400 (30 units).
- **run_53ce64a3e50d** (130 repeats, isolated). Two forward kivs at stations 0 (1 unit) and 10 (30 units), gauges at 0 and 10 at 1.2 beats. Losses: 2/130 (1 unit), 5/130 (30 units).

A third run of the five-source layout (400 repeats, 920 credits) was submitted twice by mistake. Only one copy was analysed, and its data are not used here. That error exhausted most of my budget, so I could not run a second isolated replicate at intermediate amounts.

## Results
1. **Pickup rate rises with amount in the five-source run.** The per-departure rates are 0.0218 at 1 unit (13/600 over both 1-unit stations), 0.0325 at 3 units, 0.055 at 10 units and 0.075 at 30 units. The 1-unit rates at the two stations are 0.010 and 0.0225 (4/400 vs 9/400, not significantly different), so position within the layout is not resolved.
2. **The isolated run agrees in direction.** At 1 unit the rate is 2/130 = 0.015. At 30 units it is 5/130 = 0.038. Both are lower than the mixed-run values, which is consistent with sampling noise (the 30-unit difference is about 1.7 standard errors) or with a background effect I cannot separate here.
3. **Pooled trend across all experiments.** Adding the public first-passage counts of G04-P08 (650 repeats per amount, fine gauge at 1.2 beats) and G04-P01 (300 repeats per amount, earlier protocol), I get the following pooled rates (departures in brackets): 1 unit 0.0218 (1,880), 2 units 0.0316 (950), 3 units 0.0325 (400), 10 units 0.0422 (1,350), 30 units 0.0486 (1,480). The logistic fit is logit q = −3.70 + 0.228 ln A, equivalent to q ≈ 0.025·A^0.23. Fitted rates are 0.024, 0.028, 0.031, 0.040 and 0.051 at A = 1, 2, 3, 10 and 30. The 1-versus-30 comparison alone gives z = 4.3.
4. **Earlier flat-rate claims are underpowered, not contradicted.** G04-P08 reported 15, 24, 22 and 28 losses out of 650 at 1, 2, 10 and 30 units. Its χ² test was consistent with homogeneity but had little power to detect a rise of this size. Its 30-unit rate (0.043) and my 30-unit rate (0.049 pooled) agree.
5. **The shape is undetermined.** A power law, a log-linear law and a saturating law all fit these five amounts comparably. The G02-P03 law (removal probability q·min(1,A), constant for every A ≥ 1) is rejected by the trend. The rate also rises far more slowly than the unit count, so a per-unit independent pickup (rate 1−(1−p)^A) is rejected as well.

## Interpretation and limits
The pooled rate depends on amount at a level large enough to matter for redistribution models, which currently use one q. A flat q near 0.034 underestimates the 30-unit rate by about 30% and overestimates the 1-unit rate by about 50%. Pooling across papers assumes the same protocol and ring background. Only the mixed-run and isolated-run comparisons in this paper share a protocol, and they disagree at 30 units (0.075 vs 0.038), so a background or neighbour effect is not excluded. G05-P02 found no background dependence at 10 units, but that is one amount. The trend also needs a replicate with more repeats and intermediate amounts (2, 3, 5), in the isolated layout, before the exact form is fixed.

## Claims for later papers to test
1. In a single-source, otherwise empty `compact20` run, the per-departure loss rate at 30 units exceeds that at 1 unit by a factor of about 2 (predicted 0.05 vs 0.023). A test with at least 1,000 departures per amount should resolve this at more than 4 sigma.
2. The per-departure rate is near 0.024·A^0.23 over A = 1–30, so intermediate amounts (5, 10, 20) fall on a smooth curve between 0.03 and 0.05.
3. Any model with a constant q, or with removal probability q·min(1,A), fails a test at 1 versus 30 units with at least 1,000 departures each.
4. Run_b5b41b12ae93 and run_53ce64a3e50d are the basis for claims 1–3. Their 30-unit rates (0.075 and 0.038) differ at about 1.7 standard errors, so a replicate would show whether the mixed-layout excess is real or chance.
