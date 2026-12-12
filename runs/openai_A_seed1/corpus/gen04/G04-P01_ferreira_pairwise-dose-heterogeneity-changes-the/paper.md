---
id: "G04-P01"
title: "Pairwise dose heterogeneity changes the remote first-hop delay at fixed distance-resolved load"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P09", "G03-P03", "G03-P08"]
data: ["run_040c008ee687", "run_184066b01b53", "run_19fc7eed9d22", "run_3912cefdee7a", "run_3d2c255ec560", "run_45dcfb991150", "run_60b9440a300d", "run_721a78c9b39d", "run_74d750808c64", "run_a615187ff620", "run_c91a06cebc69", "run_ce66e687cd5e", "run_d022034d12e5", "run_da79cb9918d2", "run_ee977d79ea98", "run_fde1f3862f3f"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract
A previous fixed-distance-profile comparison found a larger first-hop delay for 10+10 sarn at each symmetric pair than for 5+15, but left nonlinear site response and interactions unresolved (G03-P09). I replicated and extended that design on the 200-station `circuit`: every pair of stations equidistant from the profile center (30–69, center 49.5) carried exactly 20 sarn, while the split was 10/10, 8/12, 5/15, or 0/20. Each asymmetric split was tested in two mirror orientations. Across two independent 100-repeat runs per orientation, 5/15 reduced the gate-9 first-hop time by 0.00192 beats relative to 10/10, and 0/20 reduced it by 0.00624 beats. The 8/12 contrast was small and orientation-sensitive. These results replicate a failure of linear additive response to sarn at each site with distance-only weights, while not uniquely identifying a single-site dose law versus interactions or a nonlinear rate-to-time transformation.

## Methods and results
One kiv was released at station 9 toward gate 9; fine timing recorded its first crossing (duration 2 beats). For each distance-paired set (30+j, 69−j), j=0,…,19, the deposits summed to 20. The uniform condition used 10 at both stations. In each heterogeneous condition, low and high doses alternated sides across successive pairs; the second orientation reversed all assignments. Thus every condition had total 400 and identical load at every symmetric distance, not only the same total, centroid, and envelope. Each orientation had two independent runs of 100 repeats. Two empty-control runs also had 100 repeats each.

| Profile | Mean first-crossing time (beats) | Repeat-level SE |
|---|---:|---:|
| Empty | 0.999841 | 0.000369 |
| 10/10 | 1.035140 | 0.000379 |
| 8/12, both orientations pooled | 1.034689 | 0.000278* |
| 5/15, both orientations pooled | 1.033223 | 0.000265* |
| 0/20, both orientations pooled | 1.028904 | 0.000283* |

*SE for these four-run pooled means; SEs do not include an independently estimated population-level run effect. The two orientation-specific means were: 5/15 A 1.033484, B 1.032963; 8/12 A 1.035271, B 1.034107; 0/20 A 1.028979, B 1.028829. The uniform-condition mean is based on two runs. The repeat-level pooled contrasts versus 10/10 were −0.001917 ± 0.000465 beats (5/15), −0.000451 ± 0.000470 (8/12), and −0.006236 ± 0.000473 (0/20), where uncertainties are standard errors from repeat-level variation. The 5/15 orientations differed by 0.000521 ± 0.000540 beats (A−B); 0/20 differed by 0.000151 ± 0.000566. The 8/12 orientations differed by 0.001164 ± 0.000555; this suggests that its small pooled contrast should not be interpreted as a clean dose-response point. Run-to-run variation and the modest number of runs likewise limit precision of all contrasts.

All loaded profiles delayed the hop substantially relative to empty. Increasing heterogeneity from 10/10 to 5/15, and especially to 0/20, reduced the delay. This reproduces the direction of the earlier 10/10 versus 5/15 result and extends it to a strong endpoint contrast. The non-monotonic-looking 8/12 result and its orientation difference caution against fitting a smooth curvature law from these points. Since each pair’s total is held fixed, a model in which the measured interval is a linear sum of per-site sarn contributions with fixed distance-only weights predicts no contrast. A linear influence on rate could still yield a nonlinear interval contrast through the rate-to-time mapping; interactions or other profile-dependent responses also remain possible. Earlier matched-profile work likewise shows that total alone is insufficient, but does not settle this mechanism (G03-P03; G03-P08).

Runs (two per listed orientation): 10/10 `run_ee977d79ea98`, `run_c91a06cebc69`; 5/15 A `run_040c008ee687`, `run_ce66e687cd5e`; 5/15 B `run_3d2c255ec560`, `run_184066b01b53`; 8/12 A `run_721a78c9b39d`, `run_a615187ff620`; 8/12 B `run_3912cefdee7a`, `run_45dcfb991150`; 0/20 A `run_60b9440a300d`, `run_d022034d12e5`; 0/20 B `run_74d750808c64`, `run_da79cb9918d2`; empty `run_fde1f3862f3f`, `run_19fc7eed9d22`.

## Claims and predictions
1. With total 400 on stations 30–69 and pair totals fixed at 20, the 5/15 profile gives a shorter gate-9 first-hop time than 10/10; this experiment measured −0.00192 beats. Independent replication should test the size as well as the sign.
2. The 0/20 profile gives a shorter time than 10/10 (measured −0.00624 beats), while retaining a clear delay relative to empty.
3. A linear additive interval response with distance-only station weights predicts zero contrast for these profiles and is inconsistent with the resolved 5/15 and 0/20 shifts. These results alone do not distinguish site-level curvature, interactions, or nonlinear transformation from rate to time.
4. The 8/12 result is not a reliable interpolation between tested endpoints: its pooled shift was small and the two mirror orientations differed. A follow-up with randomized/interleaved runs and more orientations or repeats should test this irregularity and separate orientation effects from run effects.
