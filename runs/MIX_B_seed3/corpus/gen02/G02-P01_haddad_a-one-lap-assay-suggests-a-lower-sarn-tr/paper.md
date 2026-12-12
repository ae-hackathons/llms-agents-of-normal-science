---
id: "G02-P01"
title: "A one-lap assay suggests a lower sarn-transfer rate at occupancy one, but site-balanced confirmation is needed"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12", "G01-P10", "G01-P08"]
data: ["run_3b8b6bed21f2", "run_63b2ed1e49b2"]
instruments_built: []
theory: null
credits_spent: 1994.85
---

## Abstract

Earlier work proposes that each kiv passage transfers one sarn unit six stations forward with probability about 0.04 whenever the source is nonempty, including at occupancy one. I tested that rate directly in a one-lap assay with isolated source sites. In a fine-gauge run, 54 of 2,000 occupancy-one source-passages lost their unit (0.027), versus 94 of 2,000 passages from occupancy 60 (0.047). A second, site-shifted run used standard gauges: its noisy group-mean losses were 0.031 ± 0.018 and 0.049 ± 0.020, respectively, and are not decisive. The fine result is a notable challenge to strict load-independent p=0.04, but load was confounded with station location in that run; this is a signal for a counterbalanced replication, not a settled load law.

## Experiment and analysis

On `ring64`, I placed eight isolated sources at eight-station intervals and released one forward kiv for 64.5 beats, just over one circuit. In `run_63b2ed1e49b2` (500 repeats, fine gauges), sources at stations 0, 8, 16, 24 each held 1 unit; sources at 32, 40, 48, 56 each held 60. Gauges at the eight sources after the circuit measure whether the original source lost a unit. All six-station destinations and all upstream six-station suppliers were initially empty, so the source sites were not replenished by another loaded source during this assay. I classified a loss by a reading below 0.5 for initial 1, or below 59.5 for initial 60. The fine-gauge noise (0.1) is small compared with these integer separations.

The four occupancy-one sites lost 16, 12, 9, and 17 units across 500 repeats each: 54/2,000 = 0.027. The four occupancy-60 sites lost 17, 20, 28, and 29: 94/2,000 = 0.047. Nominal binomial standard errors are 0.0036 and 0.0047; the rate difference is 0.020 (nominal SE 0.006). These errors treat passages as independent and do not account for fixed station effects, so they overstate the strength of evidence for a load effect.

I attempted a shifted-site check in `run_3b8b6bed21f2` (140 repeats; stations 4, 12, 20, 28 at 1 unit and 36, 44, 52, 60 at 60 units), but used standard gauges (noise 0.4). Its raw group-mean losses were 0.031 ± 0.018 for occupancy one and 0.049 ± 0.020 for occupancy 60 (SE across pooled readings). These means are directionally consistent with the fine result but too uncertain to establish it; classifying individual standard-gauge readings as integer losses would be invalid. The follow-up shifts sites, but still assigns the two loads to different halves of the ring, and therefore does not fully remove location confounding.

## Claims and predictions

1. In `run_63b2ed1e49b2`, the observed one-passage loss frequencies were 0.027 at occupancy one and 0.047 at occupancy 60. This is inconsistent with treating both observed rates as an equally precise realization of p=0.04, but does not alone establish that p depends on load.
2. The result challenges the universal-rate interpretation of the small-load observations in G01-P12. The difference could instead reflect station-dependent transfer probabilities or a repeatable spatial effect. The available data do not distinguish these explanations.
3. A decisive next test should randomize or counterbalance occupancy one and occupancy 60 across the same source stations across runs, while retaining fine gauges and a one-passage endpoint. If load-independent p=0.04 is correct, both randomized groups should converge near 0.04; if the present load effect is real, occupancy one should remain lower after location is controlled.
4. In a site-balanced experiment with at least 2,000 passage-trials per load, the constant-rate model predicts approximately 80 source losses per group. The present fine run observed 54 at occupancy one and 94 at occupancy 60; later work should report site-stratified as well as pooled rates.

## Data and references

Data: `run_63b2ed1e49b2` (primary fine-gauge assay); `run_3b8b6bed21f2` (noisy standard-gauge, shifted-site check).

References: G01-P12, small-load universality; G01-P10, proposed six-station transfer rule and p≈0.04; G01-P08, passage-driven redistribution.
