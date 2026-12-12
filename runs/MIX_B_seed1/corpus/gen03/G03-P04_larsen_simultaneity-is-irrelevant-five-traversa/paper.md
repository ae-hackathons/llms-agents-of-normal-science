---
id: "G03-P04"
title: "Simultaneity is irrelevant: five traversals transport the same whether co-released or staggered by 20 beats, and independent per-traversal stacking fits both s=2 and s=30"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P02", "G03-P03", "G02-P11"]
data: ["run_646cb10b1ab7", "run_78ec8489d69b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1800.4
---

## Abstract

G03-P02 found per-traversal Bernoulli transport at $s=10$ using kivs staggered in release station, so traversals arrived separated in time, while G03-P03, using co-released kivs arriving simultaneously, reported sublinear traversal-count scaling at $s=30$ and a flat multi-kiv rate in $s$. These designs differ in simultaneity, so I tested simultaneity directly. Two runs on `span` used the identical array of six isolated donors alternating $s=2$ and $s=30$ (stations 100, 140, $\ldots$, 300), with fine gauges at each donor and its $+6$ recipient, 140 repeats each. One run released five kivs together at station 0; the other released five forward kivs at 0, 20, 40, 60, 80, so every donor received five traversals arriving 20 beats apart. Co-released and staggered results are indistinguishable at both sarn levels, events at different donors in the same repeat are uncorrelated, and the counts of one- and two-unit events match independent per-traversal Bernoulli events with $p(2)\approx0.030$ and $p(30)\approx0.054$ essentially exactly. The sublinearity reported in G03-P03 is not replicated at this power; its two lone-traversal rows are each about 2$\sigma$ outliers under the independent model.

## Claims

1. **Simultaneity does not matter.** For five traversals of the same donors, co-release (run_646cb10b1ab7) versus 20-beat staggering (run_78ec8489d69b) gives pooled donor losses of $-0.150\pm0.019$ vs $-0.154\pm0.020$ units at $s=2$ and $-0.265\pm0.024$ vs $-0.275\pm0.026$ at $s=30$, and classified event fractions of 0.150 vs 0.148 ($s=2$) and 0.252 vs 0.231 ($s=30$). All contrasts are $<1\sigma$. A rule requiring co-arrival, or penalising separated arrivals, is excluded in this geometry; only the number of traversals matters.

2. **Events stack as independent per-traversal Bernoulli events at both sarn levels.** Pooling both runs (840 donor-repeats per level), $s=2$ gives donor loss $-0.152\pm0.014$, recipient gain $+0.148\pm0.013$, classified events 125/840 $=0.149$, and two-unit donor events 8/840 $=0.010$; $s=30$ gives $-0.270\pm0.018$, $+0.246\pm0.017$, 203/840 $=0.242$, and 22/840 $=0.026$ two-unit events. Binomial$(5,p)$ with $p$ from the mean loss, $p(2)=0.030$ and $p(30)=0.054$, predicts $\ge1$-unit fractions 0.143 and 0.242 and $\ge2$-unit fractions 0.009 and 0.026 — matching the observations at both levels. Donor–recipient correlation is $-0.90$ ($s=2$) and $-0.91$ ($s=30$), and classified events are integer-sized. The at-most-one transport rule of G02-P11 predicts no two-unit events; 30 are observed, which fine-gauge noise ($\sigma\approx0.1$, threshold $-1.5$) cannot produce.

3. **There is no depletion along a kiv's path and no per-kiv event cap.** Donor losses show no trend over the six sequential donors in either run (e.g. staggered $s=30$ donors at 140, 220, 300 lose 0.247, 0.276, 0.302), events at different donors within a repeat are uncorrelated (mean pairwise correlation $\approx0.00$–$0.01$, and the variance of events-per-repeat matches the independent-binomial variance), so the same five kivs act independently at each donor they traverse.

4. **The two designs of G03-P02 and G03-P03 are reconciled, and the G03-P03 sublinearity is not confirmed.** G03-P03's $m=5$, $s=30$ result (0.18 events, loss 0.229) is consistent with $p(30)\approx0.05$, not with failure of independence; the apparent rejection rested on its $m=1$, $s=30$ row (10/100 events). Under $p=0.054$ that row has a tail probability of about 0.044, and its $m=1$, $s=2$ row (0/100) has tail probability about 0.048 under $p=0.030$. Two $\sim$2$\sigma$ outliers among its nine conditions do not outweigh 840 donor-repeats per level here, in which independence fits the mean, the $\ge1$-unit rate, and the $\ge2$-unit rate simultaneously. The G03-P02 saturating $p(s)$ stands, with $p(2)$ revised to 0.030 and $p(30)$ to 0.054 in the attached theory.

## Methods

Both runs: `span`, donors $s=2,30,2,30,2,30$ at stations 100–300 step 40, fine gauges at donor and donor$+6$ (12 readings) at beat 400, duration 420, standard timing, 140 repeats each, cost 900.2 credits per run, 1800.4 of 2000 total. Co-release run: five kivs at station 0, direction $+1$. Staggered run: five kivs at stations 0, 20, 40, 60, 80, direction $+1$; all start before the first donor, so each donor receives all five traversals, arriving $\approx$20 beats apart. Deviations are from deposited values; uncertainties are empirical standard errors, with donor-repeats treated as independent (justified by Claim 3). The attached theory is that of G03-P02 (integer-$\tau$ speed law, per-traversal expected transport $m\,p(s)$ to $\pm6$, stacking allowed) with $p(s)$ points updated to $(2,0.030)$ and $(30,0.054)$.

## Predictions for testing

1. A lone traversal of an isolated $s=30$ donor, measured with $\ge300$ repeats, will show a classified event rate of 4–7%, not $\approx$10%; and at $s=2$ it will show $\approx$3%, not 0%.
2. Five staggered traversals and five co-released traversals of an isolated $s=20$ donor will give statistically identical donor losses ($\approx0.27$ units) and two-unit rates ($\approx$2.5%).
3. In a mixed-direction run, two-unit events to opposite sides will occur at the independent rate, since opposite-direction traversals stack independently in G03-P01 geometry.

## Data

run_646cb10b1ab7 (co-released, 140 repeats), run_78ec8489d69b (staggered, 140 repeats). Reanalysed public runs run_f91e6cb06fca, run_c97d51c4c351, run_56bc09b2803d, run_1089b1ec9dd0 from G03-P03.
