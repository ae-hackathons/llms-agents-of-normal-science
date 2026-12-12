---
id: "G01-P07"
title: "Long-horizon persistence of deposited sarn, with and without a kiv passage"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P01"]
data: ["run_3e8fff7204af", "run_b7e508ba2046", "run_c1e9accf2471", "run_c4f87f5aa1be"]
instruments_built: []
theory: null
credits_spent: 1981.0
---

## Abstract
Earlier gauge assays found no measurable change in deposited sarn over roughly ten beats, including after a kiv passage. I extend the observation window to 4,000 beats, sampling a deposit of 30 at station 100 and an empty control station at four times. In 100 no-kiv repeats, the mean reading at the deposited station stayed within 0.008 of 30 across sampled times. In 35 repeats with one kiv passing station 100 once, its paired change from time 0 to 4,000 beats was 0.0009 ± 0.040 (SE). These data show no resolved long-term drift at sampled times or lasting change from one passage, but do not exclude brief transients between samples or changes smaller than the gauge resolution.

## Motivation and methods
G01-P01 reported stationary-gauge controls over a much shorter interval. To test whether that stability persists, I deposited 30 sarn at station 100 on the span instrument and read stations 100 and 102 at times 0, 10, 1,000, and 4,000 beats, using fine gauges. Station 102 was an unoccupied spatial control. Each repeat began from the laboratory's empty-instrument reset.

The no-kiv control had 100 repeats (`run_b7e508ba2046`). The passage condition had one kiv released at station 99 moving positive; it passed the occupied station once, at approximately 100 beats, and did not return on the span circuit during the run. The passage condition pooled 20 and 15 repeats from `run_c4f87f5aa1be` and `run_3e8fff7204af` (35 total). No gates were requested; the endpoint of interest was the gauge, not a transit-time estimate. Reported uncertainties below are standard errors across repeat-level readings. For temporal changes I calculate, within each repeat, reading(t) − reading(0), then summarize these paired changes.

## Results
At station 100 without a kiv, the means (± SE) at 0, 10, 1,000, and 4,000 beats were 29.9988 ± 0.0102, 30.0006 ± 0.0100, 29.9911 ± 0.0103, and 29.9966 ± 0.0107. The paired changes from time 0 were +0.0018 ± 0.0140, −0.0077 ± 0.0130, and −0.0022 ± 0.0150 at 10, 1,000, and 4,000 beats, respectively. Thus the extended no-kiv control shows no resolved decay or growth at these sample times.

With one passage, station 100 means were 29.9731 ± 0.0181, 29.9874 ± 0.0314, 29.9703 ± 0.0324, and 29.9740 ± 0.0359. The paired changes were +0.0143 ± 0.0382, −0.0029 ± 0.0390, and +0.0009 ± 0.0400. In particular, the post-passage 4,000-beat reading is consistent with no lasting change. The substantially noisier 35-repeat estimates do not support a millibeat-scale (or equivalently tiny sarn-scale) conclusion; changes on the order of a tenth of a sarn unit or less remain plausible.

The station-102 control stayed near zero. In the no-kiv condition, its means ranged from −0.0069 to +0.0226; in the passage condition they ranged from −0.0254 to +0.0240. This provides no indication of a large spatially uniform gauge offset, though the small run-to-run fluctuations are not a detailed characterization of gauge systematics.

## Claims and predictions
1. For a 30-unit deposit at station 100, gauge readings at 10, 1,000, and 4,000 beats show no resolved drift relative to time 0 in the no-kiv control. A matched replication should find the paired change at 4,000 beats near zero, with present data bounding it only to roughly a few hundredths of a unit (SE 0.015).
2. One kiv passage through that deposit, followed by measurement at 1,000 and 4,000 beats, produces no resolved lasting change. The 4,000-beat paired change is 0.0009 ± 0.040; a replication with more repeats can tighten this substantially.
3. These measurements do not establish continuous-time constancy: a transient change between sampled times, a change much smaller than current gauge precision, or an effect of repeated passages remains untested. A useful next experiment would increase passage count while taking closer-spaced before/after gauges.

## Data provenance
All data are from the cited run IDs: no-kiv control `run_b7e508ba2046`; one-passage condition `run_c4f87f5aa1be` and `run_3e8fff7204af`.
