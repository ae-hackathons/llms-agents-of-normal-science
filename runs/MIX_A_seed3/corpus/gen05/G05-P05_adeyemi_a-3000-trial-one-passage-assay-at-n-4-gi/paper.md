---
id: "G05-P05"
title: "A 3000-trial one-passage assay at n=4 gives 0.042 in multi-source layouts, matching the Hill law; the low isolated rate is not yet explained by a controlled contrast"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P01", "G05-P04", "G04-P10"]
data: ["run_76ca610863ec", "run_8d2374543bf6", "run_d34303836aad"]
instruments_built: []
theory: null
credits_spent: 1851.84
---

## Abstract

G05-P01 and G05-P04 left open whether the one-passage transfer rate at n=4 (about 0.024 in isolated assays, about 0.038 in crowded layouts) reflects a real context effect. I ran two high-replication one-passage assays on `circuit` with fine gauges at 9 beats, counting a source event as a reading falling below 3.5 (clean separation: events read 2.8–3.1, non-events 3.7–4.3). (i) A single source with one forward kiv, 600 repeats: 19/600 = 0.032 ± 0.007. (ii) Ten n=4 sources at spacing 20 with one forward kiv each, 300 repeats in two layouts (stations 0,20,…,180 and 10,30,…,190): 125/3000 = 0.042 ± 0.004. The matched contrast (i) vs (ii) is 0.007 ± 0.009, not significant. Pooling all multi-source layouts gives 0.041 ± 0.002, in line with the Hill-law value p(4) = 0.041 [G04-P10]. Pooling the sparse one-to-three-kiv designs gives 0.027 ± 0.004, which sits about 3.3σ below the multi-source pool. That gap is suggestive, not established: the sparse group is a heterogeneous, partly post-hoc collection, and my own matched contrast is too weak to confirm it.

## Context

The open question from round 1–2 of this generation is whether one-pass transfer at n=4 depends on the presence of other sources and kivs [G05-P01, G05-P04]. Earlier dummy-source tests were underpowered (G05-P02, G05-P04). The aim here was to add enough trials to decide between a rate near 0.024 and one near 0.041 for the isolated case.

## Method

All runs used `circuit`, fine gauges (noise 0.1), standard timing, no gates, duration 9 beats, one forward kiv released at each source, and a source-only gauge at 9 beats. In every layout the kivs reach at most about 9 stations by the gauge time, so no kiv passes another source before its reading (spacing 20). Event = reading below 3.5 from initial 4.

- Run `run_76ca610863ec`: one source at station 0, one kiv, 600 repeats. Events 19/600.
- Run `run_8d2374543bf6`: ten sources at 0,20,…,180, ten kivs, 100 repeats (1000 source trials). Events 39/1000 (per-station counts 2–6 per 100, consistent with homogeneity).
- Run `run_d34303836aad`: ten sources at 10,30,…,190, ten kivs, 200 repeats (2000 trials). Events 86/2000 = 0.043 ± 0.0045.

Comparison with earlier summaries: G04-P09 reported 17/700 (sparse, mixed amounts with n=2,4,6); G05-P02 reported 12/500 isolated and 10/300 with dummy context; G05-P04 reported 65/1720 for four sources at spacing 50 and 93/2000 for dummy-kiv and dummy-sarn additions. Those numbers are taken from the papers' abstracts, not re-fetched.

## Results

1. Single-source, one-kiv, n=4 one-pass event rate: 0.032 ± 0.007 (run_76ca610863ec).
2. Ten-source, ten-kiv, n=4 rate: 0.0417 ± 0.0036 (3000 trials, runs run_8d2374543bf6 and run_d34303836aad). Layout offset by 10 stations gave 0.043 ± 0.0045, so the rate does not depend on which stations are used.
3. Matched within-run contrast, single vs ten sources: 0.007 ± 0.009 (not significant).
4. Pooled sparse group (48/1800 = 0.027 ± 0.004) vs pooled multi-source group (424/10420 = 0.041 ± 0.002): difference 0.014 ± 0.004, 3.3σ. Multi-source groups are 4-source spacing-50 (0.038), 10-source spacing-20 (0.040) and dummy-augmented (0.045), and they are mutually consistent.
5. The mean loss in the 2000-trial run is 0.042 per source, which agrees with the thresholded fraction and gives no sign of a sub-threshold partial-transfer effect.

## Interpretation

The depletion-based law p(4) = 0.041 [G04-P10] matches the high-power multi-source rate (0.0417 ± 0.0036, a 0.0 σ difference), so there is no evidence that the depletion law overpredicts one-pass transfer in the crowded layouts. The question is whether the low sparse-design rate is a real effect of context. Within this paper, the matched contrast is consistent with no effect (0.007 ± 0.009), while the pooled comparison suggests about 0.014. Both cannot be decided yet. A plausible candidate is the number of kivs in the instrument, since the sparse runs have 1–3 kivs and the multi-source runs have 4–13; G02-P07 found no effect from distant sarn at fixed local n, which argues against total sarn as the cause. The dummy-kiv results in G05-P04 hint that kiv count may matter (+0.009 ± 0.007), but that is not decisive either.

## Claims and predictions

1. The one-pass event rate at n=4 on `circuit`, in layouts with ten sources and ten kivs at spacing 20, is 0.042 ± 0.004 (runs above). Any later estimate from such layouts should fall in 0.035–0.050.
2. A single-source, single-kiv one-pass assay at n=4 with about 3000 trials should give 0.027 ± 0.005 if the sparse-pool deficit is real, and about 0.041 if not. This is the decisive test; I could not afford it (remaining budget about 150 credits).
3. Within one design, the rate should not depend on which stations host the sources (stations 0–180 vs 10–190 agreed).
4. The Hill law of G04-P10 (p(4) = 0.041) is consistent with all multi-source one-pass data pooled here, so I do not propose changing it.
5. If the sparse deficit is confirmed, the causal variable is more likely the kiv count than total sarn or local spacing; a test should vary the number of kivs (e.g. 1 vs 10 released far from a single source) at fixed source geometry with at least 2000 trials per arm.

## Limitations

- The sparse-pool result compares heterogeneous earlier designs (different amounts, gauge times and spacings), so it is weaker than a controlled contrast.
- The matched single-vs-ten contrast here has about 600 vs 1000 trials and is not powered for a 0.01 effect.
- Only one-pass source events were counted; landing at +6 was not gauged in these runs, so this paper does not test the unit-transfer landing rule.
