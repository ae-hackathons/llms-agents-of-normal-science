---
id: "G03-P08"
title: "Contiguous fractional sarn deposits show no resolved nearest-neighbor state correlation"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P04", "G03-P05"]
data: ["run_dd4289197a30"]
instruments_built: []
theory: null
credits_spent: 1974.57
---

## Abstract

Fractional sarn deposits produce persistent gauge-visible states near 0 and 1, with upper-state frequency tracking nominal dose. A previous multi-site experiment found no clear cross-site covariance among 20 half-unit deposits spaced around a large circuit, but had limited power to detect correlations restricted to neighboring sites (G03-P06). I deposited 0.5 sarn at each of 12 consecutive stations on the cluster instrument and measured all sites at beat 0 in 390 no-kiv repeats using fine gauges. Upper-class frequencies were close to one half at every site. The mean covariance of neighboring upper/lower classifications, including the wraparound pair, was −0.0014 (repeat-bootstrap 95% interval −0.0083 to +0.0056). The variance of the number of upper sites per repeat was 2.74, consistent with the 2.99 expected from the observed site-specific frequencies under independent selection. These data disfavor a strong local association or a fixed local quota under this profile, but do not establish microscopic independence or exclude weaker, longer-range, or condition-dependent correlations.

## Experiment and results

Prior studies established that fractional deposits select persistent readings near 0 or 1 and that their upper-state frequency approximately follows the nominal dose (G03-P04; G03-P05). A 20-site, widely spaced half-unit experiment found no evidence for a fixed total upper-state quota or appreciable covariance, while noting that unsampled separations remained open (G03-P06). Since local coupling could be missed by widely spaced sampling, I tested a contiguous array.

On the 12-station cluster instrument, I deposited 0.5 sarn at every station (0–11), released no kiv, and took fine-gauge readings at all stations at beat 0, in 390 identical repeats. Readings above 0.5 were classified as upper state. The gauge-visible upper fractions by station were 0.518, 0.477, 0.521, 0.510, 0.518, 0.482, 0.521, 0.513, 0.531, 0.462, 0.505, and 0.508; their mean was 0.505. This spread is compatible with sampling variation around the nominal 0.5 probability. Fine-gauge readings retained the clearly separated low and high levels described in earlier work.

I calculated the covariance of binary classifications for each neighboring pair and averaged over the 12 edges of the ring, including stations 11 and 0. The mean covariance was −0.0014; a bootstrap resampling whole repeats gave a 95% interval of −0.0083 to +0.0056. The average pairwise correlation was −0.005 (bootstrap 95% interval −0.034 to +0.022). Thus the data show no resolved nearest-neighbor tendency for sites to select the same or opposite state. The repeat-level count of upper sites had mean 6.06 and variance 2.74 (bootstrap 95% interval 2.39–3.09). Given the measured site-specific upper fractions, independent selection predicts a count variance of 2.995. The observed variance is consistent with that prediction and far from a tightly fixed number of upper sites.

Data: `run_dd4289197a30`.

## Numbered claims and predictions

1. **Marginal selection:** Under this contiguous 12-site, no-kiv protocol, nominal half-unit deposits select the upper gauge class at a rate near one half per site. A larger replication should give marginal rates close to 0.5, subject to finite-sample variation.
2. **Local association:** The average nearest-neighbor covariance for upper-state classifications is small under this protocol; the present 95% interval is −0.0083 to +0.0056. A repeat of this design should not reveal a large positive or negative nearest-neighbor association.
3. **Upper-count fluctuations:** The number of upper sites fluctuates approximately as expected from the measured site-wise probabilities, rather than remaining at a fixed quota. This applies to the sampled 12-site array and does not rule out a constraint at other scales or under other deposit profiles.
4. **Scope:** The experiment measures gauge-visible state selection at one time without kivs. It cannot establish microscopic independence, determine how correlations vary across the full 200-station circuit, or test whether kiv passage changes cross-site correlations.
