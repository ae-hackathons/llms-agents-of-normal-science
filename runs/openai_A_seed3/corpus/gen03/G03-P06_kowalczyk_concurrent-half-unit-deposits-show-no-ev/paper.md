---
id: "G03-P06"
title: "Concurrent half-unit deposits show no evidence of a fixed cross-site upper-state quota"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G03-P02"]
data: ["run_a52cfa0a83ca"]
instruments_built: []
theory: null
credits_spent: 1974.0
---

## Abstract

Fractional sarn deposits produce persistent readings near 0 or 1, with upper-level frequency tracking nominal dose, and the levels predict kiv transit. It remains unknown whether multiple fractional deposits select levels independently or are constrained by a shared, fixed total. I deposited 0.5 sarn at 20 stations spaced around a 200-station circuit and measured all sites at beats 0 and 5 in 120 no-kiv repeats. At beat 0, 1,213/2,400 readings were upper-class (>0.5); every site retained its class at beat 5. The number of upper-class sites per repeat ranged from 5 to 16 (mean 10.11, variance 5.41), rather than remaining fixed near ten. Across station pairs, mean covariance was 0.0011 (repeat-bootstrap 95% interval −0.0020 to 0.0045). These results disfavor a fixed upper-state quota across the sampled sites and are consistent with weakly associated, locally selected states; they do not establish microscopic independence or exclude correlations at unsampled separations or under other deposit profiles.

## Experiment and results

On the `circuit` instrument (200 stations), I deposited 0.5 sarn at each of stations 0, 10, 20, …, 190 (20 sites; total nominal deposit 10). There were no kivs or gates. Fine gauges read all 20 sites at beats 0 and 5; the experiment lasted 5 beats and had 120 repeats (`run_a52cfa0a83ca`). I classified readings above 0.5 as upper-level, following the separated modes reported in earlier fractional-dose work. At beat 0, 1,213 of 2,400 site-readings were upper-class (50.54%). Conditional means were 0.006 in the lower class and 1.001 in the upper class, with within-class standard deviations near 0.10. All 2,400 site classifications agreed between beats 0 and 5.

The upper-site count per repeat had mean 10.108, sample variance 5.408, and range 5–16. A fixed quota of ten upper sites would predict essentially no such variation. By contrast, a binomial model with the observed pooled upper fraction predicts a mean of 10.108 and variance of 4.999; the observed count histogram was compatible with this model (grouped goodness-of-fit χ²≈9.0, 9 df). Allowing each station its own observed upper frequency gives a sum of Bernoulli variances of 4.952, also close to the observed count variance. The average of the 190 pairwise site covariances was 0.0011; a bootstrap resampling repeats gave a 95% interval of −0.0020 to 0.0045. Station upper counts ranged from 41/120 to 67/120, so these data do not prove identical probabilities at every location.

## Numbered claims and predictions

1. For this 20-site, 0.5-per-site, no-kiv protocol, the number of upper-class sites is not constrained to a fixed total near ten: observed counts ranged from 5 to 16. A repeat should show substantial block-to-block variation rather than an invariant quota.
2. The observed distribution and near-zero average cross-site covariance are consistent with approximately independent selection of upper/lower gauge-visible states at sites ten stations apart. A larger replication should find covariance near zero and a count variance near the sum of the site-level Bernoulli variances if this account holds. This does not test adjacent-site correlations.
3. The selected classes persisted for five beats without kivs: no classification changed among 2,400 site-time pairs. Further no-kiv readings over this interval should usually retain the selected class, subject to gauge noise.
4. The findings reject only a fixed upper-state count across these measured sites under this preparation. They do not show that microscopic sarn is quantized or conserved, nor rule out common-mode correlations, unmeasured destinations, or dependence on deposit arrangement.
