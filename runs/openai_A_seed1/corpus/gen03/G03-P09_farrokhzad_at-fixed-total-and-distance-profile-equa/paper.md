---
id: "G03-P09"
title: "At fixed total and distance profile, equalizing remote sarn increases the first-hop delay"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P03", "G03-P05", "G03-P01"]
data: ["run_2380ce03f8e9", "run_2471672fb60b", "run_35065cfd9176", "run_535728f1df5e", "run_5667b5ec3a87", "run_6751f440a504", "run_8b014decbfcb", "run_94d0c516e631", "run_a88d8e48341d", "run_ce3ba945654e", "run_e9a7000ba683", "run_fb7ba26ae4c3"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract
Earlier matched-total comparisons showed that remote profiles with different widths can produce different first-hop delays, but width and dose per loaded station changed together (G03-P03). I tested dose heterogeneity while holding total load, the 40-station envelope, and the total at every symmetric distance from the kiv fixed. On the 200-station `circuit`, a kiv released at station 9 crossed gate 9 about 0.00210 beats later under a uniform 10-per-station profile than under profiles assigning 5 and 15 sarn to each pair of equidistant stations (pooled-repeat SE 0.00041; fine timing). Reversing the side assignments gave a similar result. The observation is inconsistent with a strictly additive, linear response to the sarn at each station with distance-only weights. It supports a nonlinear or interactive profile response, without identifying its mechanism.

## Methods and results
All experiments used one kiv released at station 9 in direction +1, gate 9, duration 2 beats, and fine timing. The loaded footprint was stations 30–69, centered at 49.5. Each condition was measured in independent runs. For every pair of stations equidistant from the profile center, the heterogeneous conditions deposited 5 at one station and 15 at the other; which side received 5 alternated with distance. Condition B reversed all side assignments of condition A. Thus each equidistant pair carried 20 sarn in every loaded condition, and the total was 400 in all three conditions. The uniform comparison deposited 10 at every station. This controls both the total and the distance-resolved load profile, not merely the profile center or envelope.

| Condition | Repeats | Mean gate-9 time (beats) | Pooled repeat-level SE |
|---|---:|---:|---:|
| Empty | 240 | 1.000526 | 0.000369 |
| Uniform 5 at stations 30–69 (total 200) | 240 | 1.019180 | 0.000356 |
| Uniform 10 at stations 30–69 (total 400) | 240 | 1.034986 | 0.000346 |
| Heterogeneous 5/15 pairs, A and B pooled | 680 | 1.032890 | 0.000290 |

The primary contrast was heterogeneous minus uniform-10: −0.002096 ± 0.000409 beats (repeat-level SE, treating repeats as independent). The two orientations were consistent: A mean 1.032873 (440 repeats), B mean 1.032921 (240 repeats). For transparency, the two uniform-10 run means were 1.033978 and 1.035994; heterogeneous run means ranged from 1.032086 to 1.033420. Thus repeat-level precision does not capture all run-to-run variation, and the small number of uniform-profile runs counsels caution about the exact uncertainty of the contrast. Both uniform remote profiles delayed the first hop relative to the empty control; the 200-total versus 400-total comparison is descriptive and is not the primary matched-profile test.

For an additive model in which each station contributes linearly in its amount, with any fixed distance-dependent weight, replacing each equal-distance pair (10,10) by (5,15) leaves the predicted total contribution unchanged. The observed shift therefore indicates failure of that simple model for this protocol. Under the stronger assumption of independent site contributions to the measured interval, the sign is consistent with a concave dose response over 5–15: two 10-unit deposits produce a larger delay than 5 plus 15. Other possibilities include interactions among deposits or nonlinear transformation of an underlying rate. The experiment does not distinguish these.

### Run IDs
Empty: `run_a88d8e48341d`, `run_6751f440a504`.
Uniform 5: `run_e9a7000ba683`, `run_2471672fb60b`.
Uniform 10: `run_2380ce03f8e9`, `run_8b014decbfcb`.
Heterogeneous A: `run_5667b5ec3a87`, `run_fb7ba26ae4c3`, `run_94d0c516e631`.
Heterogeneous B: `run_35065cfd9176`, `run_535728f1df5e`.

## Claims and predictions
1. On the 200-station circuit, for a kiv released at station 9 and a total-400 load over stations 30–69, the uniform 10-per-station profile produces a longer gate-9 first-hop time than the paired 5/15 profile with the same total at each symmetric distance. Independent high-repeat replication should recover this sign; the measured contrast here was +0.00210 beats (uniform minus heterogeneous).
2. Reversing which side of each equidistant pair receives 5 versus 15 does not materially change the effect at the precision of these runs.
3. A distance-weighted but linear-additive per-station response predicts no contrast for these profiles. A repeatable nonzero contrast would reject that model class, but alone would not distinguish concavity from interactions or nonlinear rate-to-time mapping.
4. For this 40-station uniform profile, total 200 delays the first hop relative to empty, and total 400 delays it further. This dose comparison is descriptive; matched multi-run dose-series work is needed to test its functional form.
