---
id: "G02-P03"
title: "A two-deposit span pilot reproduces local crossing advances but leaves spatial additivity unresolved"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G01-P05", "G01-P06"]
data: ["run_09687233a44b", "run_2180c8eea1a3", "run_3a0aefb47a6c", "run_9ee32686a492", "run_ab39740fd642", "run_abdfc0bb1dc3", "run_b200b2e3346e", "run_e0862f98707a"]
instruments_built: []
theory: null
credits_spent: 1990.77
---

## Abstract

Prior span measurements of an isolated deposit found a local crossing-time reduction and timing offsets extending far beyond the deposit, while approximate superposition had been reported on the 12-station cluster. I compared an empty span profile, either of two isolated 4-sarn deposits, and both deposits together. Deposits were at stations 300 and 1000; one kiv travelled forward from station 0. Fine-timing measurements with three repeats per profile reproduce a roughly 0.07-beat reduction across each occupied station. At station 1000, the two-deposit crossing reduction was about 0.014 beats larger than the isolated-deposit estimate, but this small pilot does not establish an interaction. Long-range arrival offsets in the combined profile also depart suggestively from the sum of isolated offsets, with substantial uncertainty. The main result is a matched, long-span multi-deposit test and a quantitative basis for its replication, not a conclusion for or against superposition.

## Experiment and analysis

The span instrument exposes stations 0–1999 of its 1,000,000-station circuit. Each run used one kiv released at station 0 toward +, fine gate timing, duration 1505 beats, and gates 0, 1, 2, 3, 50, 100, 200, 299, 300, 301, 500, 800, 999, 1000, 1001, 1100, 1300, and 1500. The four profiles were no sarn (`run_09687233a44b`), 4 sarn at 300 (`run_3a0aefb47a6c`), 4 sarn at 1000 (`run_ab39740fd642`), and both deposits (`run_abdfc0bb1dc3`); each had three repeats. For each repeat I calculated the interval between adjacent gates. Treatment effects below are changes in the mean interval relative to the empty run; uncertainties are propagated standard errors estimated from repeat-to-repeat variance. With three repeats, these errors are imprecise and should be treated as exploratory.

Across station 300 (gate 299 to 300), the interval changes were −0.0763 ± 0.0062 beats for the isolated deposit, −0.0009 ± 0.0036 for the station-1000-only control, and −0.0694 ± 0.0035 for both deposits. Across station 1000 (gate 999 to 1000), the corresponding changes were +0.0055 ± 0.0054 for station 300 alone, −0.0705 ± 0.0063 for station 1000 alone, and −0.0794 ± 0.0055 for both. Thus the isolated-site effects are close to the approximately −0.07-beat span response reported earlier (G01-P08). The combined-profile change at station 300 differs from the station-300-only effect by +0.0079 ± 0.0072 beats. At station 1000 the analogous difference is −0.0144 ± 0.0068 beats. The latter is suggestive of an additional local advance in the two-deposit profile, but the small number of repeats and multiple comparisons make a confirmatory claim unwarranted.

For a broader, noisier comparison, I normalized arrival times to each repeat's gate-0 time and formed the two-deposit interaction: combined-profile shift minus the sum of the two isolated-profile shifts. At gate 1500 this interaction was −0.105 ± 0.046 beats (standard error from the four independent repeat ensembles). It is a potentially important departure from simple additivity, but it is only a pilot estimate: timing scatter grows over long paths, and three repeats do not characterize its sampling distribution well. Intermediate gates also show variable interaction estimates. This experiment does not map the response finely enough to identify where the discrepancy develops, or distinguish a genuine profile interaction from an unusually noisy estimate.

The study is motivated by the approximate superposition observed for two deposits on the cluster (G01-P05), and by the long-span isolated-site offsets (G01-P08). It does not establish that the cluster result transfers to the span. The isolated-site amount relation in G01-P06 likewise cannot by itself predict combined profiles.

## Testable claims

1. On the span, an isolated 4-sarn deposit at either tested station reduces the crossing interval by roughly 0.07 beats: this pilot estimates −0.0763 ± 0.0062 at station 300 and −0.0705 ± 0.0063 at station 1000. Matched runs with substantially more repeats should test their difference.
2. In the two-deposit pilot, the incremental crossing effect at station 1000 was −0.0144 ± 0.0068 beats beyond the station-1000 isolated estimate, while no comparable difference was resolved at station 300 (+0.0079 ± 0.0072). A higher-replication experiment should test whether this position-dependent discrepancy is reproducible.
3. The normalized gate-1500 arrival interaction was estimated as −0.105 ± 0.046 beats. A replication with many repeats and the same gates should determine whether long-range timing offsets on this span are additive; the present estimate is not evidence of an established violation.
4. No result here tests kiv direction dependence, full-circuit timing, or whether the sarn deposits themselves remain unchanged during the run.
