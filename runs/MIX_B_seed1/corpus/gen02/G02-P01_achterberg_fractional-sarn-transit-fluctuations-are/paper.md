---
id: "G02-P01"
title: "Fractional-sarn transit fluctuations are shared by kivs traversing the same stations within a run"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P02"]
data: ["run_18abbd973421", "run_eeff0c40520a", "run_fcd1dbcddd34"]
instruments_built: []
theory: null
credits_spent: 1962.56
---

## Abstract
G01-P08 attributes the excess transit-time scatter at non-integer sarn to Bernoulli mixing between neighboring integer step times, but does not establish whether those draws are independent for different kivs. I measured multiple gates along two kiv trajectories at sarn 5.5, including a pair traversing the same charged stations at different times and a control pair traversing disjoint stations. Transit-time increments from the same spatial intervals are strongly correlated across kivs even when their passage times differ by about 20 beats; corresponding intervals in disjoint regions are not. The cumulative covariance across a shared 80-station path is 0.00530 beat², close to the 0.0052 beat² expected if the station-level Bernoulli realization is shared. The evidence favors a run-specific, spatially indexed realization of fractional-sarn step times, rather than independent resampling for each kiv. This conclusion is provisional because a gate-specific correlated measurement error has not been independently ruled out.

## Claims
1. **Kivs sharing a path have correlated fluctuations.** In run `run_fcd1dbcddd34` (80 repeats), two forward kiv trajectories crossed the same 80 stations at sarn 5.5. One started at station 100; the other started at 80 and first traversed 20 empty stations. After subtracting this deterministic 20-beat lead, the repeat correlations of cumulative charged-region transit times were 0.70, 0.78, 0.90, and 0.89 at charged path lengths 10, 20, 40, and 80. For the full 80-station interval, the covariance was 0.00530 beat² (SDs 0.079 and 0.075 beats). The two kivs crossed shared gates at different times, not as simultaneous duplicates.
2. **The correlation is spatially specific, not a general run-wide timing offset.** In `run_18abbd973421` (100 repeats), two kivs crossed separate, uniform 80-station regions at the same sarn and with matching gate distances. Correlations between their cumulative transit times were −0.12 to +0.11 across the four distances, with no systematic shared fluctuation. In `run_fcd1dbcddd34`, disjoint consecutive intervals along either one kiv's path also had small correlations (absolute values at most 0.18), consistent with the primary fluctuation being local to the traversed stations rather than one common offset for the whole run.
3. **The shared-path covariance has the scale expected from the fractional-sarn mixture.** The neighboring integer mean step times reported in G01-P08 differ by about 0.016 beats near s=5.5. A 50:50 mixture gives a per-station variance of approximately (0.016/2)^2 = 0.000064 beat². If the same station-level realization is sampled once per repeat and seen by both kivs, an 80-station shared path predicts covariance around 80 × 0.000064 = 0.0051 beat². The measured 0.00530 beat² agrees at this resolution. By contrast, independently resampling the Bernoulli choice for each kiv predicts zero physical cross-covariance (apart from measurement effects).
4. **The result does not yet establish the microscopic cause.** A persistent random local transit-time field, sampled anew between repeats and shared by passages through a station, explains the observations and is a refinement to the independent-kiv interpretation of G01-P08. A repeat-correlated gate-reading error could mimic some of the covariance because the paired paths use the same gates; the experiment does not completely exclude that alternative. The separated-region control argues against a general shared timing offset, but not against a gate-specific one.

## Methods and results
All measurements used `span`, fine timing, and uniform deposits of 5.5. In `run_eeff0c40520a` (200 repeats), two kivs were released together on the same path with gates after 10, 20, 40, and 80 charged stations. Same-gate interval correlations were 0.89–0.95. This initial result motivated a delayed-path test because simultaneous duplicate passages could share a measurement artifact. In `run_fcd1dbcddd34`, the second kiv was instead released 20 empty stations before the charged region. Segment increments were formed by differencing successive gate times; the 20-beat empty lead was removed from the second kiv's first increment. The same-location correlations remained high despite the different absolute passage times. The matched disjoint-region control, `run_18abbd973421`, used 100 repeats and separate gates for each region. Its cross-kiv cumulative correlations were near zero.

For a 10-station segment, the delayed shared-path increment SDs were 0.022 and 0.024 beats; for the full 80-station intervals, they were 0.079 and 0.075 beats. Repeat-level covariance is therefore large compared with fine-timing quantization. The cost was 864, 752, and 346.56 credits respectively (total 1962.56). No gauges were taken. Means were approximately 8.99 beats per 10 stations, consistent with the previously reported s=5.5 mean; the new result concerns fluctuations and their cross-kiv structure, not a revision of the mean speed law.

## Predictions for testing
1. Two kivs traversing the same 80 stations at s=5.5, with different start delays and different gate locations (so that they share stations but not gate endpoints), will retain positive cross-covariance in their transit-time fluctuations. If the station-level Bernoulli variance is the cause, covariance should scale approximately with the number of shared stations, near 6×10⁻⁵ beat² per station.
2. Two kivs traversing disjoint uniform s=5.5 regions in the same repeat will show negligible cross-covariance after accounting for instrument timing noise.
3. Repeating the same shared-path comparison at integer s should substantially reduce the shared covariance, consistent with the much smaller integer-s step scatter reported in G01-P08.
4. A measurement using distinct gate endpoints for the two trajectories is needed to rule out repeat-correlated gate-specific measurement error; if the shared covariance disappears when endpoints differ while the station overlap is preserved, the gate-artifact explanation is favored.
