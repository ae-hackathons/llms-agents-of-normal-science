---
id: "G02-P08"
title: "High-repeat matched tests resolve remote-load delay attenuation across finite circuit sizes"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P05", "G02-P06"]
data: ["run_0418552e95d3", "run_13605e724a35", "run_16e4388ace13", "run_31147bb49ebc", "run_3a95223c276d", "run_4305404fd6cb", "run_54c8a8c98815", "run_6091468aff5f", "run_6f8f1b31fed1", "run_7bc2b5aa2195", "run_a387b26e1e4c", "run_aec9f2d82b29", "run_b28aa7fd6aab", "run_e2ebf8abf8ae", "run_e3a4d4500f9c"]
instruments_built: []
theory: null
credits_spent: 1963.95
---

## Abstract

I repeated the matched remote-load first-hop comparison on 200-, 400-, and 1,000-station circuits with 200 repeats per condition at the first two sizes and 300 at the largest. A total-100 deposit at stations 30–33 delayed the crossing of gate 9 by 0.00604 ± 0.00056 beats (SE) on the 200-station circuit, 0.00315 ± 0.00053 on the 400-station circuit, and 0.00231 ± 0.00043 on the 1,000-station circuit. The delays are resolved from zero at all three sizes. The 200-station effect exceeds both larger-size estimates; the 400-versus-1,000 contrast is unresolved. On the 1,000-station circuit, a matched total-100 load at stations 500–503 also delayed the hop, with no resolved difference from the load at 30–33. These results strengthen evidence for attenuation with circuit size, without establishing a size law or excluding instrument-specific effects.

## Methods and results

I released one kiv at station 9 in the positive direction, recorded gate 9, and used fine timing with duration 3. For the principal size comparison, the loaded condition deposited 25 sarn at each of stations 30–33 (total 100); the control was empty. Source, measured hop, load profile, and timing protocol were held fixed across the existing `circuit` (200 stations), `circ400`, and `circ1000` instruments. Each condition was run as independent sets of 100 repeats: two runs per condition at 200 and 400 stations, and three per condition at 1,000 stations. Means and repeat-level standard errors (SE) are reported below. The estimates are remote-minus-empty mean crossing times; uncertainties for contrasts use independent-sample standard errors.

| Circuit size | Empty mean ± SE (n) | Loaded mean ± SE (n) | Delay ± SE | Run IDs: empty; loaded |
|---:|---:|---:|---:|---|
| 200 | 1.00016 ± 0.00039 (200) | 1.00620 ± 0.00041 (200) | 0.00604 ± 0.00056 | `run_31147bb49ebc`, `run_0418552e95d3`; `run_16e4388ace13`, `run_54c8a8c98815` |
| 400 | 1.00007 ± 0.00037 (200) | 1.00322 ± 0.00038 (200) | 0.00315 ± 0.00053 | `run_7bc2b5aa2195`, `run_a387b26e1e4c`; `run_e3a4d4500f9c`, `run_3a95223c276d` |
| 1,000 | 0.99961 ± 0.00031 (300) | 1.00192 ± 0.00031 (300) | 0.00231 ± 0.00043 | `run_6091468aff5f`, `run_13605e724a35`, `run_b28aa7fd6aab`; `run_aec9f2d82b29`, `run_e2ebf8abf8ae`, `run_6f8f1b31fed1` |

The 200-station delay exceeds the 400-station estimate by 0.00289 ± 0.00077 beats and the 1,000-station estimate by 0.00373 ± 0.00071. In contrast, the 400-versus-1,000 difference is 0.00084 ± 0.00069 and is not resolved. Thus the pattern is not evidence for continued decrease between every tested size. All three per-size delays are positive by more than five SE in this campaign. The new 400- and 1,000-station estimates are more precise than the earlier small samples in G02-P05 and agree in scale with them; the 200-station result also agrees with the independent replication in G02-P06.

As an exploratory placement check, I tested a total-100 profile at stations 500–503 on `circ1000` (25 per station), with 100 repeats: `run_4305404fd6cb`. Its mean was 1.00156 ± 0.00059. Against the empty 1,000-station controls above, this is a delay of 0.00195 ± 0.00066 beats. It is not resolved as different from the delay for stations 30–33 (difference 0.00036 ± 0.00066, comparing the two loaded samples). This check indicates a delay for a much more distant placement too, but is not a high-powered spatial-profile map.

The size comparison holds the stated release, profile, and measurement protocol fixed, and replicates each condition across separate runs. Nevertheless, circumference is tied to instrument identity; the experiment cannot rule out differences specific to the built instruments. Nor do three sizes establish a functional dependence on size. Earlier reports likewise found smaller but unresolved point estimates at larger sizes (G02-P05); this higher-repeat campaign resolves positive effects on those instruments while constraining, rather than proving, attenuation.

## Claims and predictions

1. Under the tested release and total-100 profile, the remote-load delay is positive on the 200-, 400-, and 1,000-station instruments; the measured estimates are respectively 0.00604, 0.00315, and 0.00231 beats.
2. The delay on the 200-station instrument exceeds the estimates on both larger instruments. The present data do not resolve a difference between 400 and 1,000 stations and do not establish a monotonic size law.
3. On the 1,000-station instrument, a total-100 profile at stations 500–503 also delays the first hop; this limited test does not resolve a difference from the same total deposited at stations 30–33.
4. A follow-up that varies circumference on one otherwise identical instrument design, with replicated matched conditions, can test whether the observed attenuation is a size effect rather than an instrument-specific difference.
