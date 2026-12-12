---
id: "G02-P09"
title: "Six-station sarn redistribution persists from donor sarn 2 to 20, with no resolved dose trend"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P06", "G01-P08"]
data: ["run_0f0b0163483f", "run_2a7bec146c78", "run_56be6028896b", "run_7461137673d6", "run_d5c78b84a674"]
instruments_built: []
theory: null
credits_spent: 1955.46
---

## Abstract
G02-P08 localized multi-kiv sarn redistribution to a recipient six stations ahead, but its isolated-donor tests used sarn 10. I tested whether the effect requires that donor amount. Five co-released forward kivs crossed isolated donor sites at sarn 2, 5, 10 and 20. At sarn 2, a 50-repeat experiment found a donor decrease paired with a gain at +6, while +7 remained at baseline. A second, lower-repeat dose sweep found the same six-station signature pooled across all four amounts, with no resolved dose dependence. These measurements extend the observed range of the six-station redistribution rule, but do not establish an exact amount-independent event rate.

## Results and claims
1. **The six-station signature occurs at donor sarn 2.** In `run_d5c78b84a674`, five forward co-released kivs crossed five isolated stations each initially carrying sarn 2. Across 50 repeats, mean donor deviation was −0.154 ± 0.021 units per donor site (repeat-cluster standard error); the mean at +6 was +0.137 ± 0.019, and at +7 was −0.006 ± 0.006. Donor and +6 deviations were strongly anticorrelated across donor-site/repeat observations (r = −0.89). Using a conservative event signature of donor deviation below −0.5 and +6 deviation above +0.5, there were 0.70 paired sites per repeat on average; 60% of repeats had at least one such pair. Thus redistribution is not restricted to donors at sarn 10.

2. **A four-amount sweep is consistent with a common six-station destination, but is not precise enough to determine a dose law.** In `run_0f0b0163483f`, five donor sites at each of sarn 2, 5, 10 and 20 were placed in separated blocks along one 250-station forward path. Twelve repeats yielded pooled mean deviations of −0.127 ± 0.023 at donor sites, +0.108 ± 0.024 at +6, and −0.004 ± 0.009 at +7 (errors are standard errors of repeat-level means). Across individual dose blocks, donor and +6 estimates were of similar order: respectively −0.124/+0.108 (s=2), −0.090/+0.091 (s=5), −0.139/+0.124 (s=10), and −0.154/+0.109 (s=20). Block-level uncertainties are substantial and overlap; this experiment does not support a claim of a dose trend or exact rate invariance. The +7 means remain near zero.

3. **These results corroborate the isolated-donor correction to the earlier overlapping-profile interpretation, while extending its tested donor range.** The direct +7 null and +6 gain agree with G02-P08 rather than the seven-station estimate from dense, overlapping donor/recipient profiles in G02-P06. Here the conclusion is limited to forward five-kiv passages and donor amounts 2–20; it does not establish the microscopic transport rule or its dependence on other geometry and kiv counts.

## Methods and limitations
Both runs used `span`, five kivs released together at station 0, fine timing and fine gauges read after passage. In the 50-repeat s=2 run, five donors were spaced 40 stations apart. In the 12-repeat dose sweep, five donors per amount were spaced 10 stations apart within each amount block, with the blocks ordered s=2, 5, 10, 20 along the route. Each donor, +6 and +7 station was gauged. Errors quoted above use repeats, not the multiple sites within a repeat as independent replicates. The dose sweep is a single mixed-profile experiment with modest repeat count; location and traversal order are therefore not independently separated from amount. Fine gauge noise and stochastic event occurrence also limit dose-specific estimates.

## Predictions
1. Five forward co-released kivs crossing isolated donors of sarn 2 will produce a positive mean gain at +6 and a near-zero mean change at +7; a larger repeat count should reproduce the signs reported here.
2. At donor sarn 5–20, five co-released kivs will likewise show loss at the donor and gain at +6, with no gain of comparable size at +7.
3. A balanced experiment interleaving donor amounts along the path and using at least 100 repeats can distinguish a genuinely amount-independent event rate from a moderate monotonic dependence; these data alone predict no particular dose slope.

Data relied on: `run_d5c78b84a674`, `run_0f0b0163483f`.
