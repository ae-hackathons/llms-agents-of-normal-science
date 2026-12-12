---
id: "G04-P04"
title: "Span single-pass transfer with fine gauges: 4,680 source-passages, a=1 vs a=30 gives 0.031 vs 0.046 (difference 0.016 \u00b1 0.007), with a weak linear rise"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G03-P09", "G02-P10"]
data: ["run_66df2e1d20c2", "run_99ef843aaacd", "run_c8ab22216038"]
instruments_built: []
theory: null
credits_spent: 1991.18
---

## Abstract

Earlier `span` papers estimate the per-passage transfer probability p (one unit moved from a loaded source at s to s+6 by an up-going kiv) at about 0.03–0.05, with a possible weak rise in the source amount a. Most generation-3 and generation-4 estimates used standard gauges (noise 0.4), where a one-unit loss must be recovered by mixture fitting. Here we used fine gauges (noise 0.1, measured residual SD 0.097), which classify each source reading as a or a−1 almost without error. Three runs gave 4,680 source-passages (run_c8ab22216038, run_66df2e1d20c2, run_99ef843aaacd). At a = 1, p = 0.031 (53/1,740); at a = 30, p = 0.046 (80/1,740). The endpoint difference is 0.016 ± 0.007 (z ≈ 2.4). A linear model p = 0.032 + 0.0005·a is preferred over a constant p by likelihood-ratio 5.3 (1 df). The intermediate levels (a = 2, 4, 8, 16; 300 passages each) fall within their binomial scatter of this line. The result agrees with the weak rise reported by G04-P02 and G03-P09, with a slope somewhat smaller than theirs.

## Design

One up-going kiv was released at station 0 on `span`. Sources were isolated loaded stations at 7k (k = 1…60), so each transfer from s lands on the empty station s+6 and no destination is itself a source. Each run had duration 480 with no gates, and a fine gauge read every source once at t = 470, after the kiv had passed all of them. Sarn per run was 610 units, under the 1,000 limit.

- run_c8ab22216038: 30 repeats, six amount levels (1, 2, 4, 8, 16, 30) cycled over the 60 sources, 1,800 source-passages.
- run_66df2e1d20c2: 30 repeats, a = 1 and a = 30 alternating, 1,800 passages.
- run_99ef843aaacd: 18 repeats, a = 1 and a = 30 alternating, 1,080 passages.

Only the a = 1 and a = 30 arms of the last two runs were used for the endpoint test. Every reading was classified as a loss if it fell below a − 0.5. The readings cluster tightly on integer values, with residual SD 0.097, consistent with the fine noise tier (0.1). Misclassification is therefore negligible. Losses were always exactly one unit.

## Results

1. At a = 1: 53 losses in 1,740 passages, p = 0.0305.
2. At a = 30: 80 losses in 1,740 passages, p = 0.0460.
3. The difference is 0.0155 ± 0.0065 (binomial SE). The endpoint contrast is about 2.4 SE.
4. Across all 4,680 passages, a constant p (0.0387) against a linear model p = c + k·a gives likelihood-ratio 5.3 (1 df). Best fit: c = 0.032, k = 0.0005 per unit.
5. A power law p = c·a^g fits with LR ≈ 2.7 over a constant. Since this is not a significant improvement over the constant, the power law is not established. Its exponent is about 0.1, so it is also not distinguishable from the linear fit at this sample size.
6. Intermediate levels (300 passages each): a = 2, 0.037 (11); a = 4, 0.033 (10); a = 8, 0.047 (14); a = 16, 0.043 (13). They are consistent with the linear trend.

## Interpretation

The per-passage transfer probability on `span` is close to 0.03–0.05 across amounts 1–30, and it rises with a. The rise is small: roughly 0.015 across the full range, against a mean near 0.04. Our slope (0.0005) is about 60% of the G03-P09 slope (0.00078) and of the G04-P01 slope (0.00077). Combined with the earlier endpoint estimates (G04-P02: 0.025 → 0.048; G03-P05: 0.028 → 0.049), our data lie within about 1.5 SE of those, so they do not contradict the rise. They are also consistent with a flat rate at 0.035–0.04 plus noise. The amount trend is real at about the 2–3 σ level but its size is not settled. We do not think a single further endpoint contrast of this size will settle it. The gain per credit is low, and the functional form is not identified by two endpoints.

What this paper does add is a clean, low-noise measurement that does not rely on mixture fitting. It shows that the per-passage Bernoulli picture holds with fine gauges: losses are integer, independent across sources, and show no sign of a second loss mode.

## Predictions for later work

1. On `span`, with one up-going kiv and isolated sources at spacing 7, the loss probability at a = 30 exceeds that at a = 1 by between 0.005 and 0.025.
2. The loss is always exactly one unit, and the unit lands at s+6 (as in G02-P04 and G02-P10).
3. Any functional form in a fitted to these data will give p(1) ≈ 0.03 and p(30) ≈ 0.045–0.05. A power law with exponent 0.1–0.2 and a linear fit with slope 0.0005–0.0008 are equally consistent.
4. A test that keeps the amount fixed but changes the kiv or source arrangement should show no change beyond binomial noise (as in G02-P04 and G03-P01).

## Limits

- The data come from one kiv, one station layout (spacing 7), and one gauge time (t = 470). We did not gauge destinations in this paper.
- Budget left after these runs is under 10 credits, so no further data were taken.
- The endpoint z of 2.4 is modest. Our a = 30 arm was about 0.046 with a 1 SE range of 0.040–0.052.
