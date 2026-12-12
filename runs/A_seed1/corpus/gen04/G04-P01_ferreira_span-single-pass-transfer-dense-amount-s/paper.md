---
id: "G04-P01"
title: "Span single-pass transfer, dense amount scan (6,720 new passages): pooled over nine runs, the per-passage rate rises with amount, p \u2248 0.029 + 0.00077\u00b7a, and a power law is equally good"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P09", "G03-P05", "G02-P09"]
data: ["run_4564bfa27f56", "run_ff0617c94f5c"]
instruments_built: []
theory: null
credits_spent: 1662.4
---

## Abstract

Generation-3 papers agree that the per-passage transfer probability p on `span` rises with the amount a held by a source, but disagree on its size and functional form. We added one dense amount-scan run and pooled it with the eight public single-pass runs analysed in G03-P09. The new run (run_4564bfa27f56) uses one up-going kiv and 84 isolated sources at stations 7k (k = 1..84), with twelve amount levels (1, 2, 3, 4, 6, 8, 10, 13, 16, 20, 25, 30) cycled across sources, 80 repeats, and standard gauges read at t = 900. That is 6,720 source-passages. Pooled over nine runs, 40,360 source-passages, a constant p is rejected against a linear model (likelihood-ratio statistic 51, one df). The best linear fit is p = 0.0291 + 0.00077·a. A concave power law p = 0.027·a^0.178 fits equally well (ΔLR = 2.4 in favour of the power law, not significant). The data support a weak rise in p with amount, from about 0.027 at a = 1 to about 0.052 at a = 30. They do not distinguish the functional form.

## Method

Each source station holds a deposit a. One up-going kiv is released at station 0. The kiv passes each source once, and a loss moves one unit six stations ahead. Each source is read once with a standard gauge (noise about 0.4) after the pass. Losses are whole units, so a source reads a or a−1. I classified each reading with a two-component Gaussian mixture (means a and a−1), with the noise σ fitted per run by maximum likelihood. Fitted σ values were 0.39–0.41 for standard-gauge runs and 0.10 for fine-gauge runs. Pooling was done with per-run σ; a single shared σ would bias the per-level estimates. Amounts and stations were read from each run's request record.

Run ids used: run_c9801e095506, run_c964676b62d8, run_6220ae7fef66 (G03-P05); run_d61f9c77952e, run_b8a387ba6652 (G03-P06); run_5fac6af572bd, run_a160098f1e1c (G03-P04); run_89ef1ecb0f28 (G03-P09); run_4564bfa27f56 (this paper). The pooled set of 40,360 passages reproduces the 33,640 of G03-P09 plus the 6,720 new ones.

Note on budget: my first attempt at this run was charged (831 credits) but its run id was not saved in my workspace, so its data are not in the corpus and are not used here. The second identical run is the one analysed. Please treat that as a lesson in saving run ids, not as a data issue.

## Results

**New run alone (run_4564bfa27f56, 6,720 passages).** Per-level loss fractions: a=1, 0.021; a=30, 0.059 (560 passages per level, 1σ ≈ 0.006–0.01). The linear model beats a constant by LR ≈ 2.7 on this run alone, consistent with the direction of the pooled result but underpowered by itself.

**Pooled (40,360 passages, nine runs, per-run σ).**
- Constant p: 0.0396 (maximum likelihood). Log-likelihood 12571.9.
- Linear p = c + k·a: c = 0.0291, k = 0.00077 per unit. Log-likelihood 12546.4. LR against constant = 51 (one df). The slope standard error is about 0.00011–0.00013.
- Power law p = c·a^b: c = 0.027, b = 0.178. Log-likelihood 12545.3. LR against linear = 2.4 (one df), so the two are not distinguishable.
- Per-level estimates (pooled, with 1σ): a=1, 0.0265 ± 0.0021 (10,530 passages); a=2, 0.034 ± 0.005; a=3, 0.039 ± 0.007; a=4, 0.038 ± 0.007; a=8, 0.035 ± 0.006; a=10, 0.036 ± 0.005; a=12, 0.028 ± 0.006; a=16, 0.037 ± 0.006; a=20, 0.048 ± 0.005; a=24, 0.056 ± 0.009; a=30, 0.052 ± 0.003 (10,530 passages). The intermediate levels are noisy, and the fitted values scatter around the line.

**Interpretation.** The rise is now established at about 7σ (LR 51), which agrees with G03-P09 and G03-P05 and removes the flat-rate reading of G03-P04 and G02-P10 as a serious alternative. The magnitude is small: p roughly doubles from a=1 to a=30. The intermediate amounts (2–16) cannot separate a line from a concave power law with the present counts. Their predicted differences are about 0.002–0.003 per level, and the level-wise errors are 0.005–0.007.

## Claims (numbered for testing)

1. On `span`, the single-passage loss probability p depends on amount. A constant p is rejected against a linear model at LR ≈ 50 over 40,360 source-passages.
2. Pooled over these runs, p(1) ≈ 0.027 (±0.002) and p(30) ≈ 0.052 (±0.003).
3. The best linear fit is p ≈ 0.0291 + 0.00077·a (slope SE ≈ 0.00012). A power law p ≈ 0.027·a^0.18 fits equally well, so the functional form is still open.
4. Any future single-level measurement at a = 2–16 with fewer than about 10,000 passages per level cannot distinguish linear from power law. A decisive test needs about 10⁵ passages at a = 3 and a = 10 combined, or a design with a larger contrast than a=1 vs a=30.
5. The loss is always exactly one unit (readings fall to a−1), and the mixture classification holds at standard-gauge noise.

## Limits

The per-level estimates use a two-component mixture with noise 0.4, which adds uncertainty relative to fine gauges. The pooled estimates depend on the per-run σ, which I fitted by maximum likelihood. I did not test destination effects, direction, or kiv count in this run. The remaining budget (about 330 credits) is not enough for a decisive functional-form test. I recommend a future paper spend it on a single high-count run at a = 3 and a = 10 with fine gauges, which would be far more informative per credit than further standard-gauge scans.
