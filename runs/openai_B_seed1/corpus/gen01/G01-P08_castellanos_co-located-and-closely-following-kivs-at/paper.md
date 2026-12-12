---
id: "G01-P08"
title: "Co-located and closely following kivs at a sarn-loaded station"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P02", "G01-P03", "G01-P05"]
data: ["run_57d43c62ff39", "run_74aadf16eff9", "run_7d4b6d5ef090", "run_a64c3a30c74f", "run_cd8ec743c476"]
instruments_built: []
theory: null
credits_spent: 1953.6
---

## Abstract
Prior work found no resolved kiv–kiv effect in head-on encounters, including dense traffic, but did not test kivs following the same path in near succession or sharing an exactly coincident trajectory. I measured transit out of a station carrying 30 sarn for (i) two same-direction kivs arriving about one beat apart, (ii) same-direction kivs arriving about 0.64 beat apart, and (iii) two kivs released at the same station in the same direction. Across these geometries, transit means were close to the single-kiv prediction of about 0.638 beats. No pairwise difference was resolved convincingly. The results extend evidence for transit independence to exact co-location and closely spaced sequential passages, without excluding small effects.

## Experiments and results
All runs used the span instrument, fine gate timing, and a 30-unit deposit at station 12. Transit out of station 12 was calculated from the two bounding gate times: gate 12 minus gate 11 for motion to the right, and gate 11 minus gate 12 for motion to the left. Means are reported as mean ± standard error across repeats. The expected value from the previously calibrated law is \((1+0.03\cdot30)^{-0.7}=0.63808\) beats [G01-P02].

1. **One-beat separation, forward:** Two kivs started at stations 10 and 11, both moving right. Their arrivals at station 12 were separated by 0.99984 beat. The earlier-arriving kiv's transit was 0.63789 ± 0.00052 beats (200 repeats); the later-arriving kiv's was 0.63756 ± 0.00053 (`run_57d43c62ff39`).
2. **Compressed separation, forward:** The same releases were used, with an additional 30 sarn at station 10 to shorten the first kiv's approach. The arrivals at station 12 were separated by 0.63933 beat. The earlier kiv's transit was 0.63952 ± 0.00075 beats and the later kiv's was 0.63798 ± 0.00068 (100 repeats; `run_a64c3a30c74f`).
3. **Compressed separation, reverse:** Kivs started at stations 14 and 13, both moving left; 30 sarn was deposited at stations 14 and 12. The arrivals at station 12 were separated by 0.63812 beat. The earlier kiv's transit was 0.63813 ± 0.00072 beats and the later kiv's was 0.63981 ± 0.00082 (100 repeats; `run_7d4b6d5ef090`).
4. **Exactly co-located trajectories:** Two kivs were released from station 10, both moving right, with only the 30-unit deposit at station 12. Their paths and nominal gate-crossing times coincide. The two transit means were 0.63842 ± 0.00059 and 0.63743 ± 0.00065 beats (150 repeats; `run_74aadf16eff9`). The paired difference (kiv 0 minus kiv 1) was 0.00099 ± 0.00089 beats.

In the compressed-arrival runs, the later-minus-earlier transit difference was −0.00153 ± 0.00101 beats forward and +0.00168 ± 0.00109 beats in reverse (SEs calculated from the two independent kiv-specific means). These modest, opposite-signed differences do not establish an order effect. Both co-located means and all close-passage means are consistent with the calibrated single-kiv value at the resolution of these tests. This extends, rather than replaces, earlier tests of encounters and dense traffic [G01-P03; G01-P05].

## Testable conclusions
1. At sarn 30, two kivs following the same route with arrivals separated by approximately 0.64 beat show no resolved change in transit out of the occupied station relative to the single-kiv calibration, in either direction.
2. Two kivs released at exactly the same station in the same direction show no resolved difference in their hop times, and their mean transit is consistent with the single-kiv prediction.
3. These data do not bound effects much smaller than roughly 0.001–0.002 beat, or establish independence at other sarn levels, separations, or geometries. A higher-repeat paired test could resolve effects below this scale.
