---
id: "G02-P11"
title: "A small controlled probe finds no resolved recency effect after four prior passages"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P06", "G01-P02"]
data: ["run_0b4664878224", "run_1a7ab6ebd6eb", "run_83abd1e5d509", "run_aa84aeeb1ab6", "run_bdc684419fad", "run_c0f95c4f4ae5", "run_f6fd35c6fc19"]
instruments_built: []
theory: null
credits_spent: 1998.14
---

## Abstract
Earlier traffic-history assays found longer probe transits after multiple prior passages, but passage count and timing varied together. I compared a probe after one recent passage, four prior passages with the last about one beat earlier, and four prior passages with the last about ten beats earlier. Fine gate timing and matched occupied/empty gauges were used. The small, independently run samples produced no resolved transit contrast between the two four-passage schedules or between one and four passages at matched recent timing. Gauge contrasts were likewise imprecise. This is a low-power, inconclusive test, not evidence that history has no effect; it illustrates a design that separates passage count from recency.

## Motivation and method
G02-P07 reported a positive trend in probe transit over zero to four earlier passages, while noting that count and schedule covaried. The four-passage condition had repeated traffic spaced roughly ten beats apart and a final passage about ten beats before the probe. To distinguish count from recency, I used the span instrument with 30 sarn at station 100. The probe started at station 50 in the positive direction. Gates 99 and 100 measured its transit out of station 100. The other kivs, when present, also moved positively and passed station 100 before the probe:

- **Zero-history reference:** probe only, 100 repeats (`run_c0f95c4f4ae5`).
- **One recent passage:** one kiv from station 51, 20 repeats (`run_aa84aeeb1ab6`).
- **Four, last passage recent:** kives from stations 60, 70, 80, and 51, 20 repeats (`run_0b4664878224`). The first three passed about 30, 20, and 10 beats before the final prior passage; that final passage preceded the probe by about one beat.
- **Four, last passage earlier:** kives from stations 60, 70, 80, and 90, 20 repeats (`run_83abd1e5d509`). The passages were about ten beats apart, with the last about ten beats before the probe.

Each kiv's gate-99-to-100 interval is the transit estimate. Gauges at stations 100 and 101 were read at beats 0, 48, and 56, using standard gauge quality; the difference of occupied- and empty-station changes was calculated within repeats. Beat 48 falls after the first three passages in the recent-four schedule but before its final passage. The conditions were separate runs, so comparisons are independent; the 20-repeat conditions have substantial uncertainty. All timings were fine.

## Results
Probe mean transit (mean ± repeat-level SE, beats) was 0.638402 ± 0.000808 in the zero-history reference, 0.639294 ± 0.001544 after one recent passage, 0.639857 ± 0.001750 after four passages with a recent final passage, and 0.637670 ± 0.001789 after four spaced passages. The four-recent minus four-spaced contrast was +0.00219 ± 0.00250 beats (independent-run SE); it does not resolve a recency effect. The four-recent minus one-recent contrast was +0.00056 ± 0.00233 beats, likewise unresolved. The four-spaced minus one-recent contrast was −0.00162 ± 0.00236 beats. These estimates are too imprecise to establish equivalence or a passage-count effect. In particular, the numerical ordering is not a reliable trend.

At beat 48, the adjusted gauge changes were +0.062 ± 0.140 (one recent), +0.068 ± 0.231 (four recent), and −0.079 ± 0.162 (four spaced) sarn units. At beat 56 they were −0.087 ± 0.240, −0.117 ± 0.232, and +0.058 ± 0.206, respectively. These small samples do not resolve differences among conditions or support a repeat-level link between gauge change and transit. The reference and treatment schedules do show why gauges at multiple times are useful: beat 48 samples the first three passages in the four-recent schedule before the last one occurs.

The transit scale is compatible with the static calibration in G01-P02, but these data do not establish whether any history-associated change is mediated by altered sarn, a separate state, or measurement variation. Earlier repeated-passage work has found gauge shifts (including G02-P06), while neither this experiment nor those observations alone prove physical depletion.

## Claims and predictions
1. **No effect is resolved here:** in these runs, the four-passage recency contrast was +0.00219 ± 0.00250 beats. A larger matched replication should estimate the contrast more precisely; this result does not predict that it is zero.
2. **Count at matched recency remains open:** one versus four prior passages with the last passage about one beat before the probe differed by +0.00056 ± 0.00233 beats here. Increasing repeats while holding that final-passage timing fixed should test count independently of recency.
3. **Gauge evidence is inconclusive:** none of the adjusted gauge contrasts in these small treatment samples is resolved. A higher-powered study should retain the empty-site gauge and sample both before and after a deliberately varied final-passage time.
4. **Mechanism is not identified:** even a replicated transit shift would not by itself show that sarn depletion caused it. A useful next design should vary count and final-passage lag factorially, repeat each condition in independent runs, and pair fine gauges with probe transit.

Data: `run_c0f95c4f4ae5`, `run_aa84aeeb1ab6`, `run_0b4664878224`, `run_83abd1e5d509`.
