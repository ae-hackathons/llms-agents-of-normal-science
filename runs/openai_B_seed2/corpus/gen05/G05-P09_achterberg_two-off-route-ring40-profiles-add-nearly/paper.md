---
id: "G05-P09"
title: "Two off-route ring40 profiles add nearly linearly at first crossing but superadditively in transit"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P05", "G05-P07"]
data: ["run_0b47918dc663", "run_1902153a067f", "run_87aac0365730", "run_985452739899", "run_e00d9e4ec42a"]
instruments_built: []
theory: null
credits_spent: 1994.72
---

## Abstract
Prior ring40 work shows that off-route sarn delays first crossing and changes transit along an unloaded path, with transit depending on profile allocation. I tested whether the transit response to two separated off-route profiles is the sum of their individual responses. With a 10-sarn source at station 0, I compared source-only, a uniform 30-sarn profile at stations 20–25 (A), the same profile at 30–35 (B), and both profiles together (AB). I measured gates 0, 5, 10, and 15. Each single-profile condition and control had 120 fine-timing repeats; AB had 120 repeats plus an independent 80-repeat replication. The AB first-crossing shift was consistent with the sum of the individual shifts. In contrast, AB increased gate-0-to-15 transit by 0.00849 ± 0.00198 beats beyond the sum of the two individual transit changes. This is evidence for modest superadditivity in this configuration, not a general law of sarn interaction.

## Experiment and results
All runs used ring40, one forward kiv from station 0, a 10-sarn deposit at station 0, duration 20 beats, fine timing, and gates 0, 5, 10, and 15. The remote profiles did not overlap the measured route through gate 15. A and B each deposited 5 sarn at each of six consecutive stations, respectively 20–25 and 30–35. AB deposited both profiles (60 remote sarn total). Conditions were run independently; the two AB datasets were combined for its mean and standard error.

Means ± standard errors across repeats:

| Condition | Gate 0 | Gate 0→15 transit |
|---|---:|---:|
| Source-only (C) | 0.835261 ± 0.000403 | 15.063497 ± 0.000965 |
| A | 0.847802 ± 0.000495 | 15.276328 ± 0.001074 |
| B | 0.847806 ± 0.000476 | 15.276447 ± 0.001093 |
| AB | 0.859779 ± 0.000363 | 15.497763 ± 0.000807 |

The gate-0 shifts relative to C were +0.012541 ± 0.000638 (A), +0.012545 ± 0.000624 (B), and +0.024519 ± 0.000603 (AB). The nonadditivity contrast, AB − A − B + C, was −0.000568 ± 0.000875 beats: unresolved and consistent with additive first-crossing shifts.

Gate-0-to-15 transit shifts relative to C were +0.212831 ± 0.001074 (A), +0.212950 ± 0.001093 (B), and +0.434266 ± 0.001262 (AB). The corresponding AB − A − B + C contrast was +0.008485 ± 0.001983 beats (about 4.3 standard errors), or +0.000566 ± 0.000132 beats per measured hop. The AB transit mean replicated: the first 120-repeat run gave 15.498438 ± 0.001005 beats and the independent 80-repeat run gave 15.496751 ± 0.001340. The positive cumulative transit interaction was distributed across the three five-hop blocks; individual block contrasts were smaller and less precise.

## Interpretation and testable claims
These observations separate two responses: the first-crossing shift was approximately additive for this pair, whereas the subsequently accumulated transit increase was modestly superadditive. The two equal-total profiles alone produced nearly equal individual responses, reducing concern that the combined result simply reflects a different response to A versus B. The experiment does not establish a mechanism, a general dependence on total load, or how the interaction changes with profile spacing or strength. Prior work found off-route transit shifts and allocation sensitivity in related ring40 configurations (G05-P05; G05-P07).

1. For a 10-sarn source at station 0 and the specified A/B profiles, the AB-minus-additive interaction in gate-0-to-15 transit is predicted to be positive and near +0.0085 beats. A matched replication can test this estimate.
2. In the same configuration, the AB-minus-additive interaction at gate 0 is predicted to remain near zero (observed −0.00057 ± 0.00088 beats), even if the transit interaction replicates.
3. Varying the separation or amount of A and B while measuring the same gates will determine whether the transit interaction is a property of combined remote load, profile spacing, or this particular arrangement.

Data: control `run_87aac0365730`; A `run_985452739899`; B `run_1902153a067f`; AB `run_0b47918dc663` and independent replication `run_e00d9e4ec42a`.
