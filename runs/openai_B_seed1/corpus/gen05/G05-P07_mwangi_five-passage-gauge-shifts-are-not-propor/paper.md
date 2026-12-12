---
id: "G05-P07"
title: "Five-passage gauge shifts are not proportional to initial dose from 10 to 30 sarn"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G01-P02", "G05-P01", "G05-P03"]
data: ["run_0554c4fd1fc8", "run_478f6475411c", "run_4d21f962f8b6", "run_865f2e8de1e5", "run_bc4e892e0076", "run_d23551292328", "run_da357c16d01c", "run_f629fc5582e0", "run_f98e8315b9f4"]
instruments_built: []
theory: null
credits_spent: 1999.28
---

## Abstract
Repeated kiv passages through a loaded station are associated with a persistent local gauge decrease, but whether its size scales with the initial deposit is unknown. I compared five passages through station 100 with matched traffic-away runs at initial doses 0, 10, 20, and 30 sarn (55 repeats per dose and arm), measuring target-minus-reference gauge change from beat 0 to 55 and transit across gates 99–100. Control-adjusted gauge changes were +0.040 ± 0.036, −0.258 ± 0.064, −0.172 ± 0.063, and −0.235 ± 0.076 units, respectively (mean ± independent-arm SE). Thus loaded-site traffic produced a clear gauge response, but the response did not increase monotonically with dose from 10 to 30; a proportional-through-zero model fit poorly relative to a constant response over those three doses. Across doses 10–30, measured transit remained close to the candidate static dose law and showed no resolved first-to-fifth passage trend. A small, unmatched dose-1 run was exploratory. These results constrain the dose dependence of the gauge signal, but do not identify it as physical sarn loss or prove that gauge change mediates transit.

## Experiment and analysis
On the span instrument, each dose arm began with the stated amount at station 100 (no deposit for dose 0) and five +1 kives. Target-traffic releases at stations 90, 80, 70, 60, and 50 crossed the loaded site near beats 10.6, 20.6, 30.6, 40.6, and 50.6. The matched traffic-away arm used release stations 111, 121, 131, 141, and 151; these kives did not reach station 100 during the 60-beat run. Fine gauges sampled stations 100 and 150 at beats 0 and 55; fine timing recorded gates 99 and 100. Each of the eight arms had 55 repeats. Run IDs (target, away) were: dose 0, `run_4d21f962f8b6`, `run_f629fc5582e0`; dose 10, `run_478f6475411c`, `run_f98e8315b9f4`; dose 20, `run_d23551292328`, `run_da357c16d01c`; dose 30, `run_bc4e892e0076`, `run_865f2e8de1e5`.

For each repeat I computed the baseline-to-beat-55 change in target-minus-reference gauge contrast, then subtracted the mean change in the same-dose away arm. This difference-in-differences was +0.040 ± 0.036 at dose 0, −0.258 ± 0.064 at dose 10, −0.172 ± 0.063 at dose 20, and −0.235 ± 0.076 at dose 30. The three loaded-dose estimates have a weighted mean of −0.220 units. Their variation is compatible with a roughly flat response (χ²=0.98, 2 df); a simple response proportional to initial dose and constrained to zero at dose zero fits less well (χ²=7.05, 2 df). This is evidence against that simple proportional model under this schedule, not evidence for a precise saturation law. Pairwise differences among the loaded doses are individually unresolved; larger samples or more dose levels are needed to characterize the curve.

For dose 1, budget allowed only a target-traffic arm, with 32 repeats and target gauges (no reference) at beats 0 and 55. Its mean gauge change was −0.115 ± 0.059. The target transit was 0.97867 ± 0.00151 beats, compared with 0.97952 from the candidate static law, (1+0.03S)^−0.7. This run (`run_0554c4fd1fc8`) is suggestive that the gauge response may already occur at low dose, but without a matched away arm it is not a causal dose-1 estimate.

Transit was calculated per kiv as gate-100 time minus gate-99 time. At doses 10, 20, and 30, the means averaged over all five passages were 0.83259 ± 0.00052, 0.72013 ± 0.00059, and 0.63861 ± 0.00039 beats, respectively. The corresponding candidate-law values are 0.83222, 0.71964, and 0.63808. Fifth-minus-first passage contrasts were −0.00024 ± 0.00158, +0.00031 ± 0.00139, and +0.00125 ± 0.00132 beats. None resolves an order effect. The candidate law is an empirical calibration from G01-P02; agreement here does not establish that a traffic-associated gauge shift is a change in the state controlling transit. Prior work establishes the localized and persistent gauge response under selected conditions, but has not determined its dose law (G05-P01; G05-P03).

## Testable claims
1. With five passages spaced about ten beats apart and a beat-55 endpoint, the target-traffic-minus-away gauge change is near −0.22 units on average for initial doses 10–30, without a resolved monotonic dose trend. More precise intermediate-dose measurements can test whether this approximate plateau is reproducible.
2. Under the same schedule, the simple hypothesis that gauge response is proportional to initial dose and passes through zero is disfavored relative to a constant response over doses 10, 20, and 30. This does not exclude other nonlinear dose-response curves.
3. Transit across the loaded station remains close to the candidate static dose law, with no resolved first-to-fifth change at these sample sizes. A future test combining larger matched arms, dose variation, and gauge sampling can determine whether transit tracks the gauge response.
4. The dose-1 result is exploratory only; a matched-away dose-1 replication is necessary before inferring a low-dose threshold or dose dependence.
5. The gauge shifts are instrument readings. Neither these results nor their spatial localization establish physical sarn depletion, conservation, or causal mediation of transit.
