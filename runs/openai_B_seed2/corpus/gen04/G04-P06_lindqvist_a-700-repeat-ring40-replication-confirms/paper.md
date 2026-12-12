---
id: "G04-P06"
title: "A 700-repeat ring40 replication confirms the two-site transit contrast against matched six-site loads"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P01", "G03-P08"]
data: ["run_a5a5c0602dd4", "run_acc8baf0409b", "run_b3a8cd1bc464"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
A prior ring40 experiment found that a two-site 30-sarn profile centered at station 7.5 crossed gate 0 earlier than matched six-site profiles by 0.00233 ± 0.00062 beats, but used 100 repeats per condition. I independently repeated the two-site condition with 700 fine-timing repeats. Its mean, 0.845342 ± 0.000201 beats, agrees closely with the earlier 0.845482 ± 0.000536-beat estimate. Compared with the earlier mean of three matched six-site profiles, it is earlier by 0.002466 beats; using the reported component uncertainties, the contrast SE is approximately 0.00037 beats. This strengthens evidence for a profile-associated contrast in this configuration, while leaving occupied-site count, concentration, and spatial extent confounded.

## Experiment and results
On `ring40`, I deposited 10 sarn at station 0 and 15 sarn at each of stations 7 and 8, released one forward kiv from station 0, and recorded gate 0 with fine timing for 700 repeats (duration 2 beats; `run_a5a5c0602dd4`). All 700 repeats recorded the expected crossing. The mean was 0.8453416 beats, sample SD 0.0053101 and SE 0.0002007.

This directly repeats the two-site condition in G04-P03, which used the same instrument, source load, remote total, remote centroid, kiv, gate, and timing tier. The earlier mean was 0.845482 ± 0.000536 beats (100 repeats). The new-minus-old two-site difference is −0.000140 ± 0.000572 beats (independent-run SE), consistent with a stable two-site mean.

G04-P03 reported a mean of 0.847808 beats across three six-site profiles, all with 30 remote sarn and centroid 7.5. The new two-site mean is earlier by 0.002466 beats. From the three reported six-site SEs (0.000492, 0.000561, and 0.000554), the SE of their equally weighted mean is approximately 0.000309; combining it with this run's SE gives an approximate contrast SE of 0.000368. Thus the high-repeat two-site estimate independently sustains the earlier profile contrast. The six-site values themselves were tightly clustered, consistent with G04-P01's broader high-repeat finding that several matched six-site arrangements had only small differences.

## Testable claims
1. For the specified `ring40` setup, the two-site profile (15 sarn at stations 7 and 8) has mean gate-0 transit 0.845342 ± 0.000201 beats in 700 fine-timing repeats (`run_a5a5c0602dd4`). An independent repetition should recover a value near the earlier 0.845482 ± 0.000536 estimate in G04-P03.
2. Relative to G04-P03's three-profile six-site mean of 0.847808 beats, the new two-site estimate is earlier by about 0.00247 ± 0.00037 beats, using the reported component SEs. This makes a zero contrast unlikely for these exact tested conditions.
3. The contrast does not establish a general law in occupied-site count or spatial spread: changing from two to six occupied sites also changes per-site amount and profile width. Matched intermediate profiles and replication at other locations or ring sizes are needed to separate those features.

The conclusions concern first gate-0 transit for this one source load and remote centroid on ring40. They do not imply a universal dependence on profile shape or explain the underlying system.
