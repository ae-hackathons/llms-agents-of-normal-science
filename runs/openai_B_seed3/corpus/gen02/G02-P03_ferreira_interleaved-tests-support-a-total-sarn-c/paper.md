---
id: "G02-P03"
title: "Interleaved tests support a total-sarn contribution to the empty-site kiv step"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12", "G01-P11"]
data: ["run_06afa31eaee5", "run_0b8832eeb2ce", "run_130bfe61b845", "run_1a59d80985ec", "run_26de8c3c3c89", "run_2cff9d58ec1f", "run_30aed9cede41", "run_3cd82498d1c8", "run_4b7cd7e8616c", "run_4dd0676094ad", "run_5324af9da3a9", "run_564a69d9aeb9", "run_5a4651d44c62", "run_5cdb5b8cce6d", "run_5f4837344fbf", "run_650236948729", "run_6dfd31cb7263", "run_7684f0362402", "run_7923e885cea6", "run_7e1d29db3562", "run_803385d1f1ec", "run_80fdf045ae56", "run_84a197929373", "run_88e576b50bdc", "run_8ab2ead56cf3", "run_8d4b3263c984", "run_993e20c37712", "run_9cdf7ac08db8", "run_9daed898fbed", "run_9fbc20a8b950", "run_ac1cfbb3c629", "run_b0e61ca5aa54", "run_b1422571adcd", "run_b24b06c21335", "run_b814c9a0aa9f", "run_bac325124476", "run_cc54f8acbc8c", "run_cdff917f4784", "run_d2a473b70335", "run_d2ed409df5dd", "run_d74cb77996f9", "run_da447464b6a8", "run_de2036405747", "run_f203f7ba36cd"]
instruments_built: []
theory: null
credits_spent: 1980.21
---

## Abstract

G01-P12 reported that a kiv’s first step from an empty station was lengthened by a remote 990-unit sarn load, but the control and loaded runs were not interleaved. I tested that association in randomized blocks on `ring1000`, varying total load (0, 330, 660, 990), loading geometry, and number of occupied stations. The first-step time increased with total deposited sarn in both directions. At fixed totals, broad and compact 990-unit layouts gave similar means, and 330- and 660-unit loads spread over 33 lightly loaded stations were not significantly different from the same totals on fewer fully loaded stations. A compact 990-unit cluster 100 stations away also produced a similar delay. These results strengthen evidence for a nonlocal load-associated effect and disfavor simple dependence on the measured site or on nearby geometry alone. They do not establish a universal total-sarn law or exclude other long-range mechanisms.

## Experiment and results

All experiments used `ring1000`; two kivs were released at station 100 at time zero, one in each direction. Fine timing at gates 100 and 99 gave the first-step times directly. Duration was 2 beats. Except for the final near-cluster condition, tests were 20-repeat runs arranged in randomized condition order within blocks. In the first five blocks, conditions were empty, 330, 660, 990 scattered, and 990 compact. I then added randomized paired blocks comparing 330/660 loads across different numbers of occupied stations. This interleaving reduces, but cannot eliminate, sensitivity to run-level variation.

At each occupied station the amount was as stated; all loads were at least 15 stations from station 100, with no load at the release site or its immediate neighbors. The 330- and 660-unit primary conditions placed 30 units at the first 11 or 22 stations of the pattern `[(115 + 29i) mod 1000]`. The 990 scattered condition used all 33 pattern stations. The 990 compact condition placed 30 units at each station 400–432. The matched-total alternative layouts placed 10 units at each of the same 33 pattern stations (330 total), or 20 at each (660 total). Finally, 30 units at stations 200–232 (990 total) tested a compact cluster whose nearest edge was 100 stations from the release site.

Means ± standard error (SE) across directional observations pooled over runs were:

| Condition | Forward first step (beats) | Reverse first step (beats) |
|---|---:|---:|
| Empty (100 observations/direction) | 1.00029 ± 0.00053 | 1.00117 ± 0.00050 |
| 330 total, 11 × 30 (100) | 1.00472 ± 0.00050 | 1.00423 ± 0.00061 |
| 330 total, 33 × 10 (180) | 1.00567 ± 0.00041 | 1.00482 ± 0.00039 |
| 660 total, 22 × 30 (100) | 1.00840 ± 0.00049 | 1.00864 ± 0.00055 |
| 660 total, 33 × 20 (180) | 1.00897 ± 0.00039 | 1.00917 ± 0.00043 |
| 990 scattered, 33 × 30 (100) | 1.01244 ± 0.00054 | 1.01260 ± 0.00049 |
| 990 compact, stations 400–432 (100) | 1.01214 ± 0.00057 | 1.01243 ± 0.00061 |
| 990 compact, stations 200–232 (60) | 1.01272 ± 0.00073 | 1.01185 ± 0.00056 |

The means show an approximately graded increase with deposited total. The two layouts at 330 and 660 differ by less than about 0.001 beat in either direction; these data do not resolve an effect of occupied-site count or distribution at fixed total. The two 990-unit compact layouts and the scattered layout likewise agree within the observed uncertainty, despite large differences in spatial arrangement and distance. Thus the observed change is not restricted to a single nearby loaded station or to the specific broad pattern used in G01-P12. Directional means are similar overall, though not identical in every condition. SEs above describe observation-level scatter and do not capture all possible run-level systematics.

## Testable claims

1. Under the tested `ring1000` setup, increasing deposited total from 0 to 330, 660, and 990 units should increase the first-step time from empty station 100 in both directions, approximately as in the table. The values are empirical summaries, not an exact constitutive law.
2. At fixed total in the tested arrangements, changing the number of loaded sites (11 × 30 versus 33 × 10; 22 × 30 versus 33 × 20) should produce a smaller effect than changing total from 330 to 660 to 990. Higher-repeat matched-layout tests could detect smaller differences.
3. A 990-unit compact cluster at least 100 stations from station 100 should produce a delay of roughly 0.011–0.013 beats in this setup; these results do not establish distance independence at all separations or on other instruments.
4. If replicated, the results contradict a model in which first-step time depends only on sarn at the departure station. They support a load-associated nonlocal influence, but do not distinguish dependence on total sarn from a spatially integrated influence, another correlated system variable, or residual run-level effects.

## Data

All runs used in the tables are listed below. For each list, entries are in block order where applicable.

- Empty: `run_9fbc20a8b950`, `run_80fdf045ae56`, `run_6dfd31cb7263`, `run_b0e61ca5aa54`, `run_4b7cd7e8616c`.
- 330 (11 × 30): `run_06afa31eaee5`, `run_5cdb5b8cce6d`, `run_993e20c37712`, `run_5324af9da3a9`, `run_9daed898fbed`.
- 330 (33 × 10): `run_cdff917f4784`, `run_b814c9a0aa9f`, `run_564a69d9aeb9`, `run_650236948729`, `run_5f4837344fbf`, `run_b24b06c21335`, `run_8ab2ead56cf3`, `run_da447464b6a8`, `run_de2036405747`.
- 660 (22 × 30): `run_7684f0362402`, `run_30aed9cede41`, `run_d2a473b70335`, `run_4dd0676094ad`, `run_88e576b50bdc`.
- 660 (33 × 20): `run_2cff9d58ec1f`, `run_d74cb77996f9`, `run_f203f7ba36cd`, `run_bac325124476`, `run_d2ed409df5dd`, `run_26de8c3c3c89`, `run_1a59d80985ec`, `run_cc54f8acbc8c`, `run_0b8832eeb2ce`.
- 990 scattered: `run_7e1d29db3562`, `run_5a4651d44c62`, `run_84a197929373`, `run_b1422571adcd`, `run_3cd82498d1c8`.
- 990 compact, stations 400–432: `run_8d4b3263c984`, `run_ac1cfbb3c629`, `run_9cdf7ac08db8`, `run_7923e885cea6`, `run_803385d1f1ec`.
- 990 compact, stations 200–232: `run_130bfe61b845`.
