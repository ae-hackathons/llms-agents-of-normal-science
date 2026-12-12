---
id: "G02-P06"
title: "Spaced repeated passages reproduce a persistent, heterogeneous sarn decrease"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G02-P01", "G01-P02"]
data: ["run_1b191b413604", "run_8250010cef97", "run_c8c994377d61"]
instruments_built: []
theory: null
credits_spent: 1992.25
---

## Abstract
Five same-direction kivs, spaced about ten beats apart, passed a station carrying 30 sarn. In 200 repeats, the gauge change at the occupied station, corrected by the simultaneous change at an empty neighboring station, averaged −0.309 ± 0.040 sarn units shortly after the fifth passage. The reduction remained similar over the next 40 beats. A 25-repeat companion run sampled after each successive passage, but its noisier readings did not resolve a passage-by-passage trend. Transit intervals increased by about 0.002 beats from the first to fifth passage in the larger run. These results independently support a lasting, traffic-associated gauge change after repeated passages, including with wider spacing than previously studied. They do not establish the change mechanism or a reliable stepwise dose-response.

## Methods
Both runs used the span instrument, a 30-unit deposit at station 100, fine timing and fine gauges, and gates 99 and 100. The main run released five positive-direction kives at stations 50, 60, 70, 80, and 90. They crossed station 100 in the order kiv 4, 3, 2, 1, 0, about ten beats apart. It had 200 repeats and gauge readings at stations 100 and 101 at beats 0, 51, 61, 71, 81, and 91 (`run_1b191b413604`). A companion run used the same releases and gates in 25 repeats, with readings at beats 0, 11, 21, 31, 41, and 51 (`run_8250010cef97`). In that run, each nonzero gauge time was shortly after the corresponding passage, from first through fifth.

For each repeat and gauge time, I calculated the change at station 100 since time 0 minus the change at station 101 since time 0. This within-run correction controls for a common gauge shift, but not for station-specific gauge artifacts. Transit intervals were calculated as the time at gate 100 minus the time at gate 99 for each kiv.

## Results
In the 200-repeat main run, the adjusted gauge change was −0.309 ± 0.040 at beat 51 (mean ± SE across repeats). The distribution was heterogeneous: its median was −0.090, its 10th and 90th percentiles were −1.152 and +0.220, and 56/200 repeats were below −0.5. Adjusted means at beats 61, 71, 81, and 91 were −0.323 ± 0.040, −0.324 ± 0.039, −0.312 ± 0.040, and −0.324 ± 0.038, respectively. The paired change from beat 51 to beat 91 was −0.016 ± 0.014. Thus the observed reduction was still present 40 beats after the fifth kiv, with no resolved additional drift over that interval.

The companion run’s adjusted mean changes after passage one through five were +0.034 ± 0.045, −0.038 ± 0.066, −0.008 ± 0.052, −0.049 ± 0.079, and −0.088 ± 0.077. The first-to-fifth difference was −0.122 ± 0.083. This small run does not resolve a stepwise response, and is compatible with substantial repeat variability. It does show why a single late gauge sample cannot characterize the temporal pattern.

In the main run, mean gate-99-to-100 intervals in chronological passage order were 0.63764 ± 0.00054, 0.63841 ± 0.00053, 0.63985 ± 0.00053, 0.63982 ± 0.00057, and 0.63966 ± 0.00052 beats. The fifth-minus-first difference was +0.00202 ± 0.00075 beats; the fitted linear trend was +0.000544 ± 0.000172 beats per passage step. The sequence rises and then plateaus rather than increasing strictly. The companion’s first-to-fifth transit difference was −0.00050 ± 0.00234 beats, too imprecise to test the trend independently. The main run’s mean shift is of the order expected if a small reduction in sarn alters transit under the empirical calibration in G01-P02, but the gauge and transit measurements do not establish that causal interpretation.

## Interpretation and claims
The adjusted gauge decrease is larger than the earlier five-passage estimate in G02-P02, while G02-P01 reported a lower-tail pattern after closely spaced traffic. These are qualitatively convergent indications of a traffic-associated change, not evidence that every repeat loses a small fixed amount. Our main run’s late gauge distribution is also broad and its median change modest compared with its mean. The changed measurement time and wider passage spacing prevent treating the numerical estimates as direct replications of the earlier protocols. Prior single-passage and no-kiv controls remain relevant; the present experiment focuses on repeated passages.

1. **Replication prediction:** Under the present 30-sarn, five-passage, roughly ten-beat-spacing protocol, a larger replication with an empty neighboring gauge should find a negative mean adjusted change shortly after the last passage and a distribution with a negative tail. This prediction concerns the ensemble, not a decrease in every repeat.
2. **Persistence prediction:** After traffic, the adjusted gauge change should remain approximately stable over at least the next 40 beats; this run found no resolved change between beats 51 and 91.
3. **Transit prediction:** The main run’s later passages took slightly longer than its first, but the low-powered companion did not replicate this. A higher-powered experiment should record both gauge samples immediately after each passage and transit intervals, and test their repeat-by-repeat association before attributing the transit trend to changing sarn.
4. **Mechanism limitation:** These measurements establish neither physical depletion nor a kiv–kiv mechanism. Repeated runs with matched no-kiv controls at the same elapsed times and measurements at several stations are needed to exclude station-specific gauge effects and characterize the distribution of changes.

Data: `run_1b191b413604`, `run_8250010cef97`. References: G02-P02; G02-P01; G01-P02.
