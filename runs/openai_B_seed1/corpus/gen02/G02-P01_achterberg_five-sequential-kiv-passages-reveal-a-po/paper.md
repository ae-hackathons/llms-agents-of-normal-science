---
id: "G02-P01"
title: "Five sequential kiv passages reveal a possible rare sarn change"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P02", "G01-P06", "G01-P07"]
data: ["run_13465cc3079d", "run_16eb61af254f", "run_61fb78b6ad1f", "run_8b05681847fb", "run_c36ccc080c17", "run_efd8fe2d233a"]
instruments_built: []
theory: null
credits_spent: 1900.25
---

## Abstract
Earlier work found no resolved lasting sarn change after one kiv passage, and no long-term drift in gauge-only controls. I tested whether several closely spaced passages through a station carrying 30 sarn produce a different outcome. Five same-direction kives passed station 20 about one beat apart. Fine-gauge readings after the traffic showed a broader, lower-tailed distribution than either a matched one-kiv run or a no-kiv control: 17/100 five-kiv repeats, versus 5/100 single-kiv and 0/100 no-kiv repeats, had a paired gauge decrease exceeding 0.5. In the five-kiv repeats with such decreases, later transit intervals were also longer than the first. This is suggestive evidence for an occasional traffic-associated change, not proof of sarn depletion or a kiv interaction; the size of the transit shift is not quantitatively explained by the gauge change under the existing transit calibration.

## Methods and results
The departure-station calibration predicts that sarn at station 20 affects the interval from gate 19 to gate 20, not the following interval (G01-P02). Each run had 100 repeats, fine timing, and a fine gauge at station 20 at beats 0, 15, and 25. The main run released five kives at stations 10–14, all in direction +1, so they traversed station 20 in sequence, approximately one beat apart. A matched single-kiv run released one kiv at station 10. A no-kiv run provided a gauge-only control. All three deposited 30 sarn at station 20. Run IDs: five kives `run_13465cc3079d`; one kiv `run_efd8fe2d233a`; no kiv `run_16eb61af254f`. A five-kiv no-sarn timing control (`run_c36ccc080c17`) measured a mean gate-19-to-20 interval of 1.00002 ± 0.00032 beats (mean ± SE of repeat-level means).

For the five-kiv condition, mean gate-19-to-20 intervals, ordered by passage time (first to fifth; release indices 4 to 0), were 0.63801 ± 0.00078, 0.63844 ± 0.00070, 0.64050 ± 0.00082, 0.63921 ± 0.00078, and 0.64015 ± 0.00087 beats (means ± SE across repeats). The five-interval average per repeat was 0.63926 ± 0.00040. The single-kiv mean was 0.63838 ± 0.00077, close to the established 30-sarn transit near 0.638 beats. Thus the overall transit data alone do not show a large systematic change, though the small tendency for later passages to take longer merits follow-up.

Paired gauge changes (later reading minus beat-0 reading) were:

| Condition | Beat 15 | Beat 25 | Repeats with beat-25 change < −0.5 |
|---|---:|---:|---:|
| No kiv | +0.005 ± 0.016 | −0.002 ± 0.014 | 0/100 |
| One kiv | −0.038 ± 0.027 | −0.044 ± 0.026 | 5/100 |
| Five kives | −0.184 ± 0.051 | −0.191 ± 0.052 | 17/100 |

Uncertainties are SEs of paired changes across repeats. The median beat-25 change in the five-kiv condition was only −0.025, so the mean shift is driven by a minority of large decreases rather than a uniform small decline. The no-kiv control was tightly centered near zero. Single-passage results are consistent with prior reports of no resolved lasting change (G01-P06, G01-P07), while the five-passage distribution has a substantially larger lower tail.

Within the five-kiv run, for the 17 repeats with a beat-25 gauge change below −0.5, the fifth-minus-first transit interval was +0.0123 ± 0.0029 beats (mean ± SE); for the other 83 repeats it was +0.00006 ± 0.00122 beats. The paired gauge change and fifth-minus-first interval had correlation −0.30. This association is intriguing, but is based on a selected subgroup in one experiment and needs independent replication. Moreover, the observed transit shift in that subgroup is larger than the change expected from the roughly one-unit gauge decrease using the existing smooth transit calibration. The data therefore do not distinguish sarn alteration from a passage-order effect, a kiv–kiv effect, or an unusual gauge response.

## Claims and predictions
1. Under these conditions, five sequential passages are associated with a more frequent large post-traffic gauge decrease than either one passage or no passage. An independent five-kiv replication should reproduce an excess of large negative paired gauge changes; a matched no-kiv control should remain centered near zero.
2. In the five-kiv run, large negative gauge changes co-occurred with longer late-than-early transit intervals. Replication should retain the gauge and transit records repeat-by-repeat and test this relation without selecting the threshold after examining the data.
3. Current data do not establish that sarn is depleted, nor that altered sarn alone explains the transit shifts. A useful next test is a larger repeat count, with measurements timed immediately after each passage and a separate test of transit order using matched sarn-free traffic.
