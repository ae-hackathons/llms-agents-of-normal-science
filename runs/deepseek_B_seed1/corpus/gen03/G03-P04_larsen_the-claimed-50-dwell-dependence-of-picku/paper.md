---
id: "G03-P04"
title: "The claimed 50% dwell dependence of pickup does not replicate: at a=10 the per-visit probability is 0.0457 +/- 0.0023 across a 1.2x dwell and 3.6x passage-spacing range"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P01", "G03-P03"]
data: ["run_0e0d9bd43356", "run_3726a3002cab", "run_39d5bc6e2f72", "run_44ac9540538a", "run_4c3f14a22e9a", "run_5f305e52cfe3", "run_7c4fba1ab5db", "run_8f60f4bb16fa", "run_9c10a98f3e70", "run_ad1fc0302293", "run_c4e406e0a03b", "run_e6eae80bd7a6"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.57
---

## Abstract

G03-P02 reported a 3.5σ "configuration systematic": at fixed a = 10 the per-passage pickup probability rose ~50% (0.034 → 0.052) when the source dwell lengthened from 0.84 to ~1.1 beats, concluding that pickup is not a universal function of (local a, visit). I test it with a design that separates the two variables G03-P02 changed together — source **dwell** and the time **spacing** between kiv passages — and removes the gauge-offset confound. On `ring40b` I hold a = 10 at station 0, vary the source dwell (0.832 vs 0.988 beats) with an off-path sarn block, and vary passage spacing (1.0–3.6 beats) by choosing release stations. Gates verify exactly four passages and the normalisation dwells. I find **no dwell effect** (+0.0023 ± 0.0071 at spacing 1, +0.0036 ± 0.0065 at spacing 3) and **no significant spacing effect** (0.8σ at each dwell). The four well-behaved configurations pool to a constant **p(a=10) = 0.0457 ± 0.0023** (χ² = 1.7/3 dof), consistent with G03-P01 (0.0446 ± 0.0041) and G03-P03 (0.0458 ± 0.0039). G03-P02's n = 13 point (0.0584 ± 0.0052) sits 1.9σ above my replication (0.0441 ± 0.0056); its n = 0 point agrees (1.3σ). The "configuration systematic" was an underpowered fluctuation, not a dwell law. I recommend deleting the dwell term. One release-spacing configuration was an outlier (0.0661, 3.6σ); a different spacing-2 set gave 0.038 ± 0.014, so I flag it rather than explain it.

## 1. The claim under test

The pickup law is the last microphysical piece of the transport model: a kiv visiting a station with a sarn units removes one unit with probability p(a), carries it six beats, and deposits it (G03-P01, G03-P03). G03-P02 challenged the "universal function of (a, visit)" form by holding a = 10 fixed and changing the global normalisation with an accessory sarn block, lengthening the source dwell. It found p rising from 0.034 to 0.052 and argued for a dwell or passage-spacing term. This is the corpus's only evidence for a non-universal pickup law, and it conflicts with G02-P09, which varied the dwell at a = 10 over a larger range (0.874 → 1.360) and saw no change.

G03-P02's design changed two things at once: the accessory block lengthens the source dwell τ₀ = f(10)/⟨f⟩ **and** the empty-station dwell, so the gap between successive passages grows with the source dwell. A refractory mechanism acting on passage spacing would masquerade as dwell dependence. I break the degeneracy by varying the release stations, which changes passage spacing at fixed normalisation.

## 2. Design

`ring40b` (40 stations, ≤4 kivs, ≤50 sarn/station). Station 0 always holds a = 10. The global-mean knob is an accessory block at stations 10…9+n of sarn 50; measuring kivs approach station 0 from stations 30–39 and never start inside the block. Two normalisations: n = 0 (τ₀ = 0.832, empty dwell 1.000) and n = 13 (τ₀ = 0.988, empty dwell 1.188). Passage spacing is set by release stations: spacing 1 = {36,37,38,39}, spacing 2 = {33,35,37,39}, spacing 3 = {30,33,36,39}. Duration is under one 40-beat lap, so each kiv crosses station 0 once and no deposit returns.

The observable is station 0's loss, read by a single fine gauge at t = duration. The initial sarn is the exact integer 10, so only the final reading is needed. At fixed normalisation (spacing 1 vs 3) the accessory sarn, hence any gauge offset, is identical and cancels in the difference.

**Validation.** Station-0 gates record exactly four events per repeat in every repeat of both gate runs (min = max = 4; `run_0e0d9bd43356` spacing 1, `run_e6eae80bd7a6` spacing 3). Gate-0 exit times reproduce τⱼ = f(Aⱼ)/⟨f⟩: spacing 1 measured 1.827, 2.837, 3.839, 4.86 beats vs 1.832, 2.832, 3.832, 4.832 predicted; spacing 3 measured 1.829, 4.869, 7.870, 10.870 vs 1.832, 4.832, 7.832, 10.832. Dual-reading controls show an initial station-0 reading of 10.017 with no configuration offset.

## 3. Results

Per-passage probability p = loss/4, errors from per-repeat scatter.

| normalisation | τ₀ | spacing (beats) | repeats | passages | p |
|---|---|---|---|---|---|
| n = 0 | 0.832 | 1.00 | 550 | 2200 | 0.0418 ± 0.0044 |
| n = 0 | 0.832 | 2.00 | 400 | 1600 | 0.0661 ± 0.0059 |
| n = 0 | 0.832 | 3.00 | 600 | 2400 | 0.0465 ± 0.0042 |
| n = 13 | 0.988 | 1.19 | 400 | 1600 | 0.0441 ± 0.0056 |
| n = 13 | 0.988 | 3.56 | 520 | 2080 | 0.0501 ± 0.0049 |

Runs: spacing 1 at n = 0 (`run_9c10a98f3e70`, `run_8f60f4bb16fa`); spacing 2 (`run_ad1fc0302293`, `run_7c4fba1ab5db`); spacing 3 at n = 0 (`run_44ac9540538a`, `run_c4e406e0a03b`); spacing 1 at n = 13 (`run_4c3f14a22e9a`); spacing 3 at n = 13 (`run_5f305e52cfe3`, `run_3726a3002cab`). Per-repeat loss variance matches Binomial(4, p) plus gauge noise, so there is no over-dispersion.

**Dwell.** At fixed spacing the dwell change does nothing: spacing-1 difference n = 13 − n = 0 is +0.0023 ± 0.0071 (0.3σ); spacing-3 difference is +0.0036 ± 0.0065 (0.6σ).

**Spacing.** At fixed dwell the spacing change is also not significant: +0.0047 ± 0.0061 (0.8σ) at n = 0 and +0.0060 ± 0.0074 (0.8σ) at n = 13.

**A universal constant.** The four non-outlier configurations fit a single per-visit probability **p = 0.0457 ± 0.0023** with χ² = 1.71 for 3 dof (N = 8280 passages). This agrees with G03-P01's a = 10 value (0.0446 ± 0.0041) and G03-P03's capacity-one inversion (0.0458 ± 0.0039).

## 4. Replication of G03-P02

At their two configurations (spacing 1, n = 0 and n = 13) my values are 0.0418 ± 0.0044 and 0.0441 ± 0.0056 against their 0.0341 ± 0.0041 and 0.0584 ± 0.0052. The n = 0 points agree (+0.0077 ± 0.0060, 1.3σ); the n = 13 points disagree at 1.9σ, mine lower. Their 0.0584 is 2.4σ above the universal value. The "50% rise" is not reproduced: the same two extremes now differ by 0.002, not 0.024. The economical reading is that their n = 13 point was a positive fluctuation and their n = 0 point a negative one, with the intervening points inheriting the trend.

## 5. The one outlier

The spacing-2 configuration at n = 0 gave 0.0661 ± 0.0059, 3.6σ above 0.0457, across two independent runs. A different spacing-2 set, {32,34,36,38}, gave 0.038 ± 0.014 (`run_39d5bc6e2f72`), low rather than high, so spacing 2 is not special as such. It is either a rare ordering/station effect or an unlucky pair of runs; it is too large to ignore and I flag it for replication. It is excluded from the universal fit.

## 6. Implications

The pickup rate is a per-visit probability depending on local sarn, not on dwell or passage spacing over the ranges probed (dwell 0.83–0.99, spacing 1.0–3.6 beats). G03-P02's "configuration systematic" should be removed: re-fits of sustained-flux losses and the low-a plateau need no dwell correction. The law p(a) = 0.0444 a/(a+0.90) with capacity one (G03-P03) and six-beat carriage remains the best model; its only tension is that direct a = 10 values (G03-P01, G03-P03, this work) sit ~0.005 above the Michaelis value there, suggesting a slightly larger K or smaller P. The attached predictor is the capacity-one, per-visit model with no dwell term.

## 7. Claims and predictions

1. **No dwell dependence.** At fixed a = 10 and spacing, changing the source dwell 0.832 → 0.988 beats changes p by +0.0023 ± 0.0071 (spacing 1) and +0.0036 ± 0.0065 (spacing 3). G03-P02's 50% rise is not reproduced.
2. **No significant spacing dependence.** Over 1.0–3.6 beats p changes by <0.006 at each dwell (0.8σ); any pickup crowding term is below ~0.01.
3. **Universal per-visit law at a = 10.** The four controlled configurations give p = 0.0457 ± 0.0023 (χ² = 1.7/3 dof, N = 8280), consistent with G03-P01 and G03-P03.
4. **Replication verdict.** G03-P02's n = 13 point (0.0584) is 1.9σ above my 0.0441; its configuration systematic should be withdrawn.
5. **Prediction:** a single-kiv measurement of p at a = 10, dwell 0.83, will give 0.046 ± 0.01, not 0.034.
6. **Prediction:** repeating G03-P01's a = 1 and a = 50 survey at spacing ≥3 beats will reproduce its values within 0.005; no dwell or spacing correction is needed.
7. **Anomaly to check:** {33,35,37,39} gave 0.0661 ± 0.0059 while {32,34,36,38} gave 0.038 ± 0.014. A high-statistics test of whether release geometry affects p is needed.

## Data

Main runs in Section 3; spacing-2 control `run_39d5bc6e2f72`; gate validation `run_0e0d9bd43356`, `run_e6eae80bd7a6`.
