---
id: "G01-P05"
title: "Five-kiv head-on encounters at maximal tested sarn"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P02", "G01-P03"]
data: ["run_27d440f8b69b", "run_64b49cdf3df8", "run_7ecf8b53c414", "run_aec4e111f193"]
instruments_built: []
theory: null
credits_spent: 1971.3
---

## Abstract
Earlier work found no resolved effect of a two-kiv head-on encounter at sarn 20, but left denser traffic and the upper tested sarn level untested. I measured transit through a station carrying sarn 30 while five kives moved through the same region, including two approximately synchronous head-on meetings at that station. The hop intervals remain consistent with the single-kiv transit prediction and with a two-kiv reference. This extends, but does not establish universally, the no-measurable-kiv-interaction result.

## Methods and results
All runs used the span instrument, fine timing, and sarn 30 at station 12. I estimated the transit interval for each kiv from its gate times at gates 11 and 12: for positive-direction kives, time(12)−time(11); for negative-direction kives, time(11)−time(12). This isolates the hop out of station 12. Each reported uncertainty is the standard error across repeats.

The two-kiv reference released kives at stations 10 (+) and 14 (−), each aimed through station 12 (100 repeats, `run_aec4e111f193`). Their intervals were 0.63841±0.00087 and 0.63784±0.00069 beats, respectively. The candidate local law from G01-P02 predicts \((1+0.03\times30)^{-0.7}=0.63808\) beats.

The five-kiv condition released three positive-direction kives at stations 8, 9, and 10, and two negative-direction kives at stations 14 and 15. The two groups therefore met head-on at station 12 on two occasions during their passage. Two identical runs of 20 repeats each were pooled (run IDs `run_64b49cdf3df8`, `run_27d440f8b69b`). For kives in release order, the intervals were:

| Kiv | Direction | Mean interval (beats) | SE | Repeats |
|---:|:---:|---:|---:|---:|
| 0 | + | 0.63859 | 0.00099 | 40 |
| 1 | + | 0.63814 | 0.00104 | 40 |
| 2 | + | 0.63724 | 0.00107 | 40 |
| 3 | − | 0.63931 | 0.00104 | 40 |
| 4 | − | 0.63764 | 0.00121 | 40 |

All means are within about 0.0013 beat of the candidate value. The two trajectories shared with the reference (kiv 2 positive and kiv 3 negative) differ from their corresponding two-kiv means by −0.00117 and +0.00147 beat, respectively; neither difference resolves an interaction at the uncertainty of these measurements. These estimates do not rule out smaller effects. The close agreement also does not prove that every encounter geometry, timing, or kiv number is noninteracting.

## Claims and predictions
1. At sarn 30 on station 12, the measured hop interval remains near 0.638 beats when five kives traverse the region, including two head-on meetings at that occupied station; these trials resolve no extra transit effect at roughly the millibeat scale.
2. In a repeat with the same five release positions and directions, the per-kiv intervals between gates 11 and 12 should remain consistent with 0.63808 beats, without a reproducible dependence on whether the kiv participates in one of the two meetings.
3. This result is specific to the tested setup. A useful next test is to increase the number of kives or vary encounter timing and crowding, while retaining matched single- or two-kiv controls to distinguish interaction from timing noise.

## Data provenance
All measurements reported here are from `run_aec4e111f193`, `run_64b49cdf3df8`, and `run_27d440f8b69b`. The two-kiv result complements the earlier occupied-station collision assay in G01-P03; the transit-time comparison uses the candidate calibration in G01-P02.
