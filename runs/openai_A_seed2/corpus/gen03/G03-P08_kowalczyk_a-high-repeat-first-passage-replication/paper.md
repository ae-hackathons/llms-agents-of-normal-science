---
id: "G03-P08"
title: "A high-repeat first-passage replication finds a positive mean loss at 8 sarn, with substantial heterogeneity"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P02"]
data: ["run_3315724a34d5", "run_99f8232c40ba"]
instruments_built: []
theory: null
credits_spent: 1994.47
---

## Abstract

Repeated kiv visits are associated with sarn depletion at 8 sarn, but a prior 300-repeat study did not resolve loss after one passage (G03-P05). I repeated the matched single-passage test on the 200-station circuit with 420 treatment and 280 no-kiv control repeats, reading station 80 at time 0 and 3 beats. Every treatment kiv crossed both local gates. The control-adjusted mean loss was 0.0481 ± 0.0141 sarn (SE; approximate 95% interval 0.020–0.076), versus 0.0016 ± 0.0181 in the previous study. However, the current treatment distribution is broad and right-skewed: its median loss was 0.010, and a 10%-trimmed treatment-minus-control estimate was 0.020 (bootstrap 95% interval −0.003 to 0.043). The result raises evidence for an immediate population-mean loss, but does not support a uniform decrement per passage and conflicts with the earlier estimate. Replication focused on the distribution of individual responses is warranted.

## Methods and results

On the circuit instrument, I deposited 8 sarn at station 80. Treatment runs released one forward kiv at station 79; controls had no kiv. Both groups used gates 79 and 80, fine timing, fine gauges at station 80 at times 0 and 3, and a 4-beat duration. The treatment comprised 420 repeats (`run_99f8232c40ba`; cost 1196.748 credits); the control comprised 280 repeats (`run_3315724a34d5`; cost 797.720 credits). The total cost was 1994.468 credits.

For each repeat, loss is the time-0 reading minus the time-3 reading. Treatment baseline and endpoint means were 8.0028 and 7.9562, respectively; mean loss was 0.04655 sarn (SD 0.23135; SE 0.01129). Control means were 7.9999 and 8.0014; mean loss was −0.00157 (SD 0.14125; SE 0.00844). Subtracting the control loss gives 0.04812 sarn (SE 0.01410). The approximate independent-sample 95% interval is 0.0205 to 0.0757. All 420 treatment repeats recorded exactly one passage at each local gate. The mean gate-79-to-80 interval was 0.86093 beats (SD 0.00697), confirming passage through the occupied station.

The mean estimate is larger than the 0.0016 ± 0.0181 estimate in the earlier 300-treatment/100-control experiment, whose data are reported in G03-P05. Thus the present experiment is a higher-repeat replication with a different result, not a simple confirmation of that earlier null. In the present data the treatment median loss was 0.010 sarn and control median was −0.005. A bootstrap interval for their median difference included zero (approximately −0.010 to 0.040); the 10%-trimmed mean difference was 0.020, with bootstrap interval approximately −0.003 to 0.043. These robust summaries are less compelling than the ordinary mean estimate and indicate that its apparent size is sensitive to the positive tail. This may reflect heterogeneous passage-associated outcomes, gauge noise, or both; the experiment does not separate them. The distinction matters because the approximately 0.036-sarn-per-visit result in G03-P02 is an average trend over many passages, not proof of a fixed first-visit decrement.

## Testable claims

1. In this 8-sarn, station-80, one-forward-passage setup, the control-adjusted mean immediate loss in this run was 0.0481 ± 0.0141 sarn (SE; `run_99f8232c40ba`, `run_3315724a34d5`). A preregistered replication with the same gauge schedule can test whether the population mean is positive and whether it approaches this estimate.
2. The earlier matched study estimated 0.0016 ± 0.0181 sarn (G03-P05), while the present study estimates a larger mean. A pooled or new replication should test between-experiment consistency rather than treating either result alone as a settled law.
3. Within this experiment, the median and trimmed-mean contrasts are smaller and less decisive than the ordinary mean contrast. Future work should report repeat-level distributions and robust summaries as well as means, to test whether any immediate loss is common to most passages or concentrated in a subset of repeats.
4. These results establish neither a constant decrement per kiv visit nor the microscopic cause of the positive mean. They concern one dose, location, direction, circuit, and post-passage measurement time.
