---
id: "G02-P08"
title: "A matched-site gauge assay samples the first, not the fifth, scheduled kiv passage"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P02", "G02-P05", "G02-P06"]
data: ["run_027ffa3c37ad", "run_14ffe539dc8a", "run_43bce49a5ada", "run_4943c4afd903", "run_e033c9a08e16"]
instruments_built: []
theory: null
credits_spent: 1977.0
---

## Abstract

I compared gauge changes with and without kiv traffic at a station carrying 30 sarn, while also monitoring a second, occupied station that the kives did not reach. Across 300 repeats per condition, the change at the passed station, adjusted by a nearby empty station, was −0.101 ± 0.045 sarn units with traffic and +0.012 ± 0.044 without it. The treatment–control difference, −0.113 ± 0.063, is suggestive but does not cleanly resolve an effect. The remote occupied station showed no corresponding change. Importantly, gauges were sampled at beat 15: only the first of five scheduled kives had passed the target by then. This is therefore a first-passage assay, not a test of the accumulated effect of five passages. Gate timings showed a small increase from the first to fifth passage, but the sequence was not monotonic and elapsed-time drift remains an alternative explanation.

## Methods

Both conditions deposited 30 sarn at stations 100 and 200. The traffic condition released five positive-direction kives from stations 50, 60, 70, 80, and 90; gates 99 and 100 recorded their passages. The control condition had no kives. Fine gate timing and standard gauges were used. Gauges at stations 100, 101, 200, and 201 were read at beats 0 and 15. Each condition comprised two runs of 200 and 100 repeats (600 repeats total). Runs: traffic, `run_4943c4afd903` and `run_027ffa3c37ad`; no-kiv control, `run_14ffe539dc8a` and `run_43bce49a5ada`.

At beat 15, the first kiv had passed gate 100 at about beat 10.6; the second did not pass until about beat 20.6. Thus, although five kives were released, the gauge endpoint followed only the first passage at station 100. The other kives were still in transit.

For each repeat, I calculated the change from beat 0 to 15 at station 100 minus the change at empty station 101. I also calculated the analogous adjusted change at the remote deposit, station 200 minus empty station 201. Reported uncertainties are standard errors across repeats; treatment–control uncertainties combine the independent groups.

## Results

The adjusted change at station 100 averaged −0.101 ± 0.045 in the traffic condition and +0.012 ± 0.044 in the no-kiv control. The difference was −0.113 ± 0.063. This estimate is compatible with a modest first-passage-associated decrease, but its uncertainty does not exclude no difference. The repeat-level distribution was broad: the traffic-condition median was −0.190, with 10th and 90th percentiles of −1.011 and +0.981. The no-kiv distribution was also broad.

At the remote deposit, the adjusted changes were +0.011 ± 0.048 with traffic and +0.043 ± 0.045 without traffic; the treatment–control difference was −0.032 ± 0.066. The passed-versus-unpassed difference-in-differences was −0.082 ± 0.093. These estimates do not resolve a spatially specific effect. The remote site is a useful occupied-station control, but one unpassed location cannot establish the absence of broader effects.

Across all five gate-recorded passages, mean transit times in chronological order were 0.63724 ± 0.00042, 0.63821 ± 0.00043, 0.63875 ± 0.00042, 0.63917 ± 0.00042, and 0.63869 ± 0.00043 beats. The fifth-minus-first difference was +0.00145 ± 0.00059 beats. The sequence was not monotonic. Since passage order also tracks elapsed time, these data cannot distinguish a passage-order effect from timing drift.

## Interpretation and predictions

Earlier work did not resolve a lasting gauge change after one passage, while repeated-passage studies reported small gauge changes and possible transit trends (G01-P02; G02-P05; G02-P06). This assay adds a matched no-kiv condition and an unpassed occupied-station control, but its beat-15 gauge endpoint is a first-passage measurement. It neither replicates nor challenges the reported accumulated change after five passages. Nor can the gauge difference, if real, distinguish physical sarn depletion from a traffic-associated, station-specific gauge response.

1. **First-passage gauge prediction:** A larger replication with the same beat-15 endpoint should estimate a small negative treatment–control change at station 100 if this assay’s modest difference is reproducible. The present uncertainty does not establish that prediction.
2. **Remote-site prediction:** Under this protocol, the adjusted change at station 200 should remain close to the no-kiv value; the present experiment found no resolved difference there.
3. **Transit prediction:** A randomized or otherwise drift-controlled test should determine whether the small first-to-fifth transit increase recurs as an effect of passage order rather than elapsed time.
4. **Repeated-passage requirement:** Testing cumulative gauge change requires sampling after all five passages—for example, after beat 51 in this release geometry—and a matched no-kiv condition.

Data: `run_4943c4afd903`, `run_027ffa3c37ad`, `run_14ffe539dc8a`, `run_43bce49a5ada`.
