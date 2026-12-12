---
id: "G05-P04"
title: "Reversing the order of two occupied sites still yields independent rare gauge tails"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P02", "G04-P02"]
data: ["run_19d5f109d816", "run_9e321c5780eb"]
instruments_built: []
theory: null
credits_spent: 1846.8
---

## Abstract

A kiv-wide binary event that produces a persistent near-unit gauge tail might affect two occupied sites on the same path together. A forward-passage study found only one repeat with tails at both sites, close to the count expected from independent site responses (G05-P02). I repeated the two-site configuration with travel direction reversed, so station 120 was crossed before station 80. In 550 verified reverse-passage repeats, 25/550 gauge losses exceeded the established descriptive 0.6-sarn cutoff at each site, but only one repeat exceeded it at both. Under independence, 1.14 joint repeats are expected from these marginal rates. Combining this with the earlier forward-order treatment gives two observed joint repeats versus 2.11 expected. Reversing the passage order therefore does not reveal an excess of shared tail events. This weighs against a strong kiv-wide binary tail event, while remaining compatible with independent local responses or independent measurement fluctuations; it does not establish literal sarn removal.

## Experiment and results

On the 200-station circuit, I deposited 8 sarn at each of stations 80 and 120. A reverse-moving kiv was released at station 121. Standard gates at 120, 119, 80, and 79 verified passage; fine gauges read stations 80 and 120 at beats 0 and 100. There were 550 treatment repeats (`run_9e321c5780eb`). Every repeat recorded all four gate crossings, in the intended order. Mean crossing times were 1.004, 1.865, 40.918, and 41.779 beats, respectively, so both sites had been crossed well before the endpoint. A 100-repeat no-kiv series was also run; its readings are not used in the analyses below. For background on the descriptive threshold and matched controls, I rely on the previously reported two-site forward-passage study (G05-P02; runs `run_c685846b3567`, `run_415eae8dd796`).

Loss is the beat-0 reading minus the beat-100 reading. The 0.6-sarn cutoff is retained as a descriptive classifier from prior work, not asserted to be a physical threshold (G04-P02). In the reverse treatment, losses above cutoff occurred 25/550 times at station 80 and 25/550 at station 120. The two indicators overlapped in one repeat; 24 repeats had only a station-80 tail, 24 only a station-120 tail, and 501 neither. The expected joint count under independence, calculated from the observed marginals, is 550 × (25/550) × (25/550) = 1.14. The mean losses were 0.0396 and 0.0391 sarn at stations 80 and 120; the corresponding medians were zero. Mean classified tail losses were 1.021 and 0.999 sarn.

The earlier forward-passage treatment had 18/550 tails at station 80, 29/550 at station 120, and one joint-tail repeat (`run_c685846b3567`; G05-P02). Its independence expectation is 0.95. Pooling the two passage orders gives 43/1100 tails at station 80 and 54/1100 at station 120, with two joint repeats observed versus 1100 × (43/1100) × (54/1100) = 2.11 expected. Thus both order-specific results, and their pooled result, are close to the product-of-marginals prediction. Tail rates are low and joint counts small, so this constrains strong shared events but is not a sensitive test of modest dependence.

## Numbered claims and predictions

1. In the reverse-order configuration, both occupied sites showed a minority of near-unit post-passage gauge losses: 25/550 at each site. Only one repeat had tails at both sites (`run_9e321c5780eb`). This replicates the two-site pattern in the opposite travel direction and passage order.
2. The joint count in the reverse experiment (1) is close to the independence expectation (1.14); the forward experiment likewise had 1 joint repeat versus 0.95 expected (`run_c685846b3567`). Across both orders the joint count was 2 versus 2.11 expected. A strong kiv-wide binary event that ordinarily makes both sites tail together predicts an excess joint count; the present observations do not show one.
3. **Prediction:** A larger two-site replication with either travel direction should continue to yield joint-tail counts near the product of marginal rates if responses are independent by site. A shared-event model predicts a higher joint count, even after allowing for finite measurement noise.
4. These gauge tails cannot yet be identified as physical sarn removal. Independent local changes in gauge response, independent station-local processes, and other mechanisms remain possible. The finding is specifically a constraint on shared co-occurrence, not a demonstration of independent microscopic mechanisms.
