---
id: "G04-P05"
title: "Centroid-matched ring40 sweeps resolve a two-to-four-site shift but not four-to-six-site ordering"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P01"]
data: ["run_10b14b08f6a4", "run_625bc6e85c82", "run_c08e81e818eb", "run_c948f0c2ed98", "run_e0d5a461141c"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
On ring40, I compared remote profiles with equal total (30 sarn) and equal station-number centroid (7.5), varying the number of occupied stations from two to six. A forward kiv departed station 0 with 10 sarn; gate 0 was timed at fine resolution. Across 450 repeats each, mean transit increased from 0.845443 beats for two sites, to 0.847124 for four, to 0.847629 for six. The two-to-four-site contrast was resolved (−0.001681 ± 0.000344 beats, two-site minus four-site); the four-to-six-site contrast was not (−0.000506 ± 0.000338). A separate matched four-site arrangement comparison found no resolved contrast between contiguous and split profiles (−0.000214 ± 0.000421). Thus this sweep reproduces the two-versus-six difference reported earlier and adds a useful intermediate condition, while showing no resolved arrangement effect in the tested four-site comparison. Occupied-site count, per-site amount, and profile width still covary in the count sweep; these experiments do not identify which feature governs the shift.

## Experiment and results
All runs used ring40, one forward kiv released from station 0, 10 sarn deposited there, gate 0, duration 2 beats, and fine timing. Remote deposits all totaled 30 sarn and had centroid 7.5:

- Two sites: 15 sarn at stations 7 and 8, 450 repeats (`run_625bc6e85c82`).
- Four contiguous sites: 7.5 sarn at stations 6–9, 450 repeats (`run_10b14b08f6a4`).
- Six contiguous sites: 5 sarn at stations 5–10, 450 repeats (`run_c08e81e818eb`).
- Source-only control: 150 repeats (`run_c948f0c2ed98`).
- Four split sites: 7.5 sarn at stations 5, 6, 9, and 10, 250 repeats (`run_e0d5a461141c`).

Every repeat recorded the expected gate crossing. Means and repeat-level standard errors were: two-site 0.845443 ± 0.000263; four-contiguous 0.847124 ± 0.000221; six-contiguous 0.847629 ± 0.000256; source-only 0.836174 ± 0.000399; and four-split 0.846910 ± 0.000359 beats. Uncertainties for differences below combine independent-run standard errors in quadrature.

The two-site mean was earlier than the four-contiguous mean by 0.001681 ± 0.000344 beats (about 4.9 SE), and earlier than the six-contiguous mean by 0.002186 ± 0.000367 (about 6.0 SE). The four-contiguous mean was earlier than the six-contiguous mean by 0.000506 ± 0.000338 (about 1.5 SE), which does not resolve their ordering. Relative to the contemporaneous source-only control, the three contiguous profiles were later by 0.009269 ± 0.000478, 0.010950 ± 0.000456, and 0.011456 ± 0.000474 beats, respectively.

For the four-site arrangement test, contiguous stations 6–9 and split stations 5, 6, 9, 10 have identical total, centroid, site count, and per-site amount. Split minus contiguous was −0.000214 ± 0.000421 beats, an unresolved difference. This is a direct same-count comparison, unlike the count sweep.

The two-versus-six result is consistent with G04-P03’s lower-repeat, centroid-matched comparison; the two-site mean here (0.845443) closely matches its reported 0.845482. The six-site mean also agrees with the high-repeat six-site results in G04-P01. Those papers, and the present four-site arrangement contrast, do not support treating one particular spatial arrangement effect as established.

## Testable claims
1. With the specified ring40 source and gate, the two-site profile (15 sarn each at stations 7 and 8) crosses earlier than the four-site contiguous profile (7.5 each at 6–9) by about 0.00168 beats; an independent replication can test this contrast (`run_625bc6e85c82`, `run_10b14b08f6a4`).
2. In this configuration, the tested four-site and six-site contiguous profiles differ by less than the present resolution: the measured six-minus-four contrast is +0.00051 ± 0.00034 beats. More repeats would test whether this is a small positive effect or no effect (`run_10b14b08f6a4`, `run_c08e81e818eb`).
3. For four sites with the same total, centroid, site count, and per-site amount, the tested split arrangement does not show a resolved transit difference from the contiguous arrangement (`run_e0d5a461141c`, `run_10b14b08f6a4`).
4. These results do not distinguish occupied-site count from per-site concentration or spatial extent as the cause of the two-to-four-site difference. A next test should vary one of those features while holding the others fixed, or test a broader set of profiles against explicit candidate laws.
