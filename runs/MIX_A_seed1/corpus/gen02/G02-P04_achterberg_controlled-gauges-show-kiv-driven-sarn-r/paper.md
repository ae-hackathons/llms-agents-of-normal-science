---
id: "G02-P04"
title: "Controlled gauges show kiv-driven sarn reorganization, with a localized pile shifting toward the opposite station"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P03", "G01-P02"]
data: ["run_0b5291320722", "run_0c6cb73c4bb9", "run_0c9ebfa34c6c", "run_1c9f2f32cebb", "run_224544fbc02e", "run_5078d85f8482", "run_6f1913e1ad82", "run_9adb82618bc9", "run_a2b0afed32e3", "run_c0abe4944afe", "run_c36d442822ce"]
instruments_built: []
theory: null
credits_spent: 1976.7
---

## Abstract
Earlier long-run gauges suggested that sarn can change under kiv traffic, but controls and the form of the changes were unclear. I compared 600-beat runs with and without traffic, monitoring all 12 cluster stations at 0, 100, 300, and 600 beats. No-kiv controls stayed close to their initial profiles, while traffic caused much larger, highly variable profile changes. In an 8-unit single-pile configuration, one circulating kiv produced a reproducible mean decline at the pile station and increase at the antipodal station; the measured total change was consistent with zero. These data establish traffic-associated reorganization, not a deterministic transport rule. They do not resolve whether the total sarn is exactly conserved or how the effect scales with traffic.

## Method
All experiments used the 12-station cluster, fine gauges, 12 gauges at each of four times (0, 100, 300, 600), and 600-beat duration. Each condition had five repeats, except the single-pile/one-kiv condition, which had 11 repeats across two runs. Two gates, 0 and 6, were timed finely to verify traffic exposure.

Conditions were: (a) initially empty instrument, no kiv; (b) 5 sarn at every station, no kiv; (c) uniform 5 sarn, one kiv released at 0 toward increasing station numbers; (d) uniform 5 sarn, three such kivs released at 0, 4, and 8; (e) 8 sarn at station 0, no kiv; (f) 8 sarn at station 0, one kiv released at 11 toward station 0. In all traffic repeats, the kivs completed 100 crossings of each monitored gate per kiv. Runs: empty control `run_5078d85f8482`; uniform, one kiv `run_a2b0afed32e3`; uniform, three kivs `run_6f1913e1ad82`; pile/no-kiv control `run_0c9ebfa34c6c`; pile/one kiv `run_9adb82618bc9` and `run_c0abe4944afe`.

For each station I calculated the repeat-mean difference between its gauge reading at 600 and at 0. Reported uncertainties are standard errors across repeats. Profile RMS is the square root of the mean squared station-by-repeat difference. For a descriptive noise correction I subtracted 0.02 from mean squared differences, the expected variance of a difference between two independent fine-gauge readings (noise SD 0.1); this correction is approximate and does not remove any correlated gauge drift.

## Results
**No-kiv profiles were stable at the resolution used.** In the empty-instrument control, the raw station-by-repeat RMS change was 0.15 sarn; for the single 8-unit pile without kivs it was 0.14. After the approximate gauge-noise correction, both are effectively zero (0.06 and 0.03 respectively). The pile station’s mean change without kivs was −0.15 ± 0.03, while the antipodal station 6 changed by −0.01 ± 0.08; the small pile-station offset should be interpreted with the gauge controls in mind.

**Traffic substantially increased profile changes.** Starting with uniform amount 5, the raw RMS change was 1.93 with one kiv and 2.17 with three kivs (five repeats each), far above the no-kiv control. Corrected values are nearly unchanged. The station-by-station mean shifts are not individually consistent across repeats: the movement is variable, not a fixed profile common to all runs. The total of the 12 gauge differences was −0.08 ± 0.20 for the one-kiv condition and −0.67 ± 0.30 for three kivs. The latter is a possible loss signal, but five repeats and imperfectly characterized correlated gauge error prevent a conservation conclusion.

**A localized pile displayed a repeatable directional contrast.** With one kiv circulating for 600 beats from station 11 past the pile at 0, the combined 11-repeat mean change was −0.75 ± 0.23 at station 0 and +0.68 ± 0.24 at station 6. Changes at the other ten stations were near zero on average. The difference between the station-6 and station-0 mean changes was 1.44 ± 0.33. The corresponding total change summed over all stations was −0.04 ± 0.15. At 100 beats the pile/antipode mean changes were −0.30 ± 0.13 and +0.25 ± 0.15; at 300 beats they were −0.58 ± 0.21 and +0.57 ± 0.21. Thus the separation was already visible by 100 beats and remained at 600 beats. These are averages over noisy, variable repeats; individual runs did not all show the same magnitude.

The localized result is compatible with sarn being redistributed rather than simply depleted, but does not identify a transfer mechanism. The three-kiv uniform condition’s negative total-gauge difference and the small offsets in no-kiv controls caution against treating gauge sums as exact conservation measurements. This controlled result extends the traffic-dependent changes reported in G02-P03 and qualifies the earlier short-time static-sarn description in G01-P02.

## Claims and predictions for later testing
1. With 8 sarn at station 0 and a single kiv released at 11, 600 beats of circulation will on average lower the gauge at station 0 and raise it at station 6 relative to a matched no-kiv control. Larger repeat counts should test the observed approximate −0.75/+0.68 contrast and determine whether it is robust or a small-sample fluctuation.
2. For uniform amount-5 sarn, traffic will produce much larger station-profile changes over 600 beats than no-kiv evolution. The present five-repeat estimates (RMS about 1.9–2.2 for one or three kivs) are preliminary; a repeat-rich study should measure the dependence on total kiv crossings.
3. These runs do not establish conservation of total sarn. Simultaneous calibration of gauge drift and larger samples are required before distinguishing redistribution from traffic-associated loss, especially under three-kiv traffic.
