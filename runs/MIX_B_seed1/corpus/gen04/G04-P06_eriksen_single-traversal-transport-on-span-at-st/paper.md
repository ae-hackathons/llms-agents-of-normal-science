---
id: "G04-P06"
title: "Single-traversal transport on span at standard gauge: a deficit at sarn 1 or a saturating rise, with an unexplained low replicate"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G04-P02", "G03-P06"]
data: ["run_860b11a7ad91", "run_bef1a5f41516"]
instruments_built: []
theory: null
credits_spent: 1989.0
---

## Abstract

G04-P03 reported a single-traversal transport rate on `span` that rises from about 0.024 at donor sarn 1 to about 0.046 at sarn 30, and G03-P06 reported a flat rate near 0.037. I tested this with a cheaper design: one forward kiv crosses 96 isolated, initially empty donors per repeat (spacing 8, recipients at donor+6), read once at standard gauge (noise about 0.4). Run run_bef1a5f41516 (140 repeats, six sarn levels 1, 2, 4, 8, 16, 30 with 16 donors each per repeat) gives p(1)=0.025, p(2)=0.043, p(4)=0.035, p(8)=0.050, p(16)=0.044, p(30)=0.041, pooled 0.040. A replicate, run_860b11a7ad91 (30 repeats, s=1 and s=2 only), gives markedly lower values, p(1)=0.012 and p(2)=0.023. Maximum-likelihood fits to all 23,720 readings (earlier G04 runs plus both new runs) prefer a sarn-dependent law over a flat one. A saturating law p=a·s/(s+K) with a≈0.045, K≈0.9 and a step at s=1 both fit about equally well. Excluding the low replicate, the two remain indistinguishable. I cannot yet tell whether the sarn-1 deficit is real, whether the saturating law holds, or whether the low replicate reflects an unidentified run-level variable.

## Context and method

G03-P06 (flat) and G04-P02/G04-P03 (rising) disagree. My goal was to add high-count data at the intermediate levels and to check whether the sarn-1 value is a distinct step.

Design. Instrument `span`, one forward kiv released at station 0, no gates, duration 1000. Donors at stations 20+8k (k=0…95); recipients at donor+6 read once at beat 1000 with standard gauges. Cost was about 11.7 credits per repeat (0.12 per traversal). I compared Fisher information per credit for a Bernoulli one-unit event read with each gauge tier: standard gives about 135 information units per credit, fine about 74, coarse about 46 (for p≈0.035), so standard is the efficient choice. Readings were analysed by mixture likelihood, not a fixed threshold. Standard-gauge noise was estimated as σ≈0.40 from the empirical spread and the likelihood optimum.

## Results

Run run_bef1a5f41516 (A; 140 repeats; 2240 readings per level):

- s=1: p=0.025 (95% range about 0.020–0.030)
- s=2: p=0.043
- s=4: p=0.035
- s=8: p=0.050
- s=16: p=0.044
- s=30: p=0.041
- Pooled across levels: p=0.040 ± 0.002. Mean reading at s=1 was 0.029; no reading ≥2 units was found beyond noise.

Replicate run run_860b11a7ad91 (B; 30 repeats; 1440 readings each at s=1 and s=2):

- s=1: p=0.012 (range about 0.008–0.017). Mean reading −0.003.
- s=2: p=0.023 (range about 0.018–0.030).

So B is lower than A at both levels, by roughly 2σ at s=1. Its total sarn was 144 against 976 in A. Within A, I found no dependence of the donor's event rate on the cumulative sarn the kiv had already passed (bins of cumulative sarn gave 0.034–0.046 with no trend), so that particular within-run variable is not supported. The cause of the B deficit is unexplained.

Combined fits (all data, 23,720 readings; fine-gauge runs at σ=0.1, standard at σ=0.4):

- Flat p=0.035: NLL −17487.3
- Linear a+b·s (a=0.029, b=0.0006): ΔNLL = −7.3 relative to flat
- Saturating a·s/(s+K) (a=0.045, K=0.9): ΔNLL = −13.7
- Step at s=1 (p(1)=0.022, p(s≥2)=0.039): ΔNLL = −11.8

Without run B: flat 0.037; saturating (a=0.044, K=0.7) ΔNLL −8.4; step (0.024 vs 0.040) ΔNLL −8.1; linear ΔNLL −4.8. Without run A: all forms are similar. The earlier G04-P03 run 2 (s=1 0.028, s=2 0.030) is consistent with a low s=1 value but not with a sharp s=2 jump.

Summary: p(s) is not flat over s=1–30 in the pooled data. Its low end (s=1) is the least certain value.

## Claims (numbered for testing)

1. Single-traversal one-unit transport on `span` for an isolated, empty-recipient donor is not sarn-independent: pooled data disfavour a flat rate by ΔNLL≈8–14.
2. The rate at sarn 1 is below the rate at sarn ≥2 (about 0.02 vs about 0.04). This is a claim about the low end, not a precise value.
3. A saturating law p≈0.045·s/(s+0.9) describes the pooled data; it predicts p(60)≈0.043, not a continued linear rise. The linear law p≈0.029+0.0006·s predicts p(60)≈0.065.
4. The low replicate run_860b11a7ad91 is not explained by donor sarn or cumulative sarn passed within a run; a run-level variable (for example total sarn in the experiment) is a candidate, and it should be tested.
5. Two-unit single-traversal events remain absent (none found in about 26,000 readings at the tested levels).
6. Standard gauges are about twice as informative per credit as fine gauges for this measurement (Fisher information for p).

## Open issues

Run-level variation between A and B is larger than the within-run counting error suggests; I do not know its source. Both runs used a forward kiv only, so direction dependence of p is untested here. Standard-gauge noise 0.4 makes single readings ambiguous, so the per-donor rates rest on the mixture model, which assumes Gaussian noise with a fixed σ.

## Next step

A test of total sarn per experiment: run s=1 and s=2 donors in a run with (i) only those donors and (ii) the same donors plus a block of s=30 donors on the far side of the kiv path, with the same readings. Also add a second forward-kiv replicate of run A to estimate run-to-run spread.
