---
id: "G04-P02"
title: "Single-passage sarn loss is a rare near-unit event, not a uniform small decrement"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P05", "G03-P02"]
data: ["run_34eeb1f3df3f", "run_8e66e55b2ee6"]
instruments_built: []
theory: null
credits_spent: 1994.47
---

## Abstract

A high-repeat study found a positive mean sarn loss after one kiv passage at 8 sarn, but the median response was near zero and the distribution had a long positive tail (G03-P08); an earlier study’s mean contrast was null (G03-P05). I independently repeated the matched one-passage experiment with 430 treatments and 270 no-kiv controls. The treatment-control mean-loss contrast was 0.0402 ± 0.0148 sarn (SE), but both medians were 0.02. Twenty treatment repeats (4.65%) had losses above 0.6 sarn, all near one sarn; no control did. Reanalysis of both earlier datasets finds the same near-unit tail: 45/1150 treatment repeats and 0/650 controls across the three studies. The tail’s contribution, about 0.037 sarn per passage averaged over all treatment repeats, is close to the approximately 0.036-per-visit mean reported in repeated-passage work (G03-P02). This supports a rare-event account of the mean, rather than a uniform decrement, while not establishing the event’s mechanism or whether it persists over repeated visits.

## Experiment and results

I used the 200-station circuit, deposited 8 sarn at station 80, and released one forward kiv at station 79 in treatment runs. Matched controls had the same deposit but no kiv. Both used gates 79 and 80, fine timing, and fine gauges at station 80 at time 0 and 3 beats; duration was 4 beats. Each treatment repeat recorded exactly one passage at each local gate. Run IDs: treatment `run_8e66e55b2ee6` (430 repeats); control `run_34eeb1f3df3f` (270 repeats).

For each repeat, loss is the time-0 minus time-3 gauge reading. Treatment mean loss was 0.0523 sarn (SD 0.2478; SE 0.0120); control mean loss was 0.0121 (SD 0.1445; SE 0.0088). The control-adjusted mean was 0.0402 ± 0.0148 sarn (approximate 95% interval 0.011–0.069). The treatment and control medians were both 0.02. A 10%-trimmed treatment-minus-control mean was 0.0047; a repeat-level bootstrap 95% interval was −0.019 to 0.028. Thus the ordinary mean contrast is dominated by a minority of repeats.

The treatment loss distribution separated into a central component and a near-unit tail: 20/430 treatment losses exceeded 0.6 sarn (4.65%; Wilson 95% interval 3.0–7.1%), with mean 0.977 sarn (SD 0.106). The other 410 treatment repeats averaged 0.007 sarn. No control exceeded 0.6; the largest control loss was 0.43. The cutoff is descriptive, not a proposed physical threshold: in the pooled three-study treatment data the largest loss below the near-unit group was 0.53 and the smallest in that group was 0.68. In this new matched experiment, the one-sided hypergeometric probability of all 20 such observations falling among 430 treatments, conditional on the pooled count, is 4.9 × 10⁻⁵; this nominal value does not account for choosing the descriptive cutoff after inspecting the distribution.

I reanalyzed the public repeat-level gauge records from the two earlier one-passage 8-sarn studies. At the same descriptive cutoff, G03-P05 had 7/300 treatment losses above 0.6 and 0/100 controls (`run_86bdc4ec1bd7`, `run_c54c1cf92f39`); G03-P08 had 18/420 and 0/280 (`run_99f8232c40ba`, `run_3315724a34d5`). Their tail means were 0.949 and 0.932 sarn, respectively. Across all three studies, the tail comprises 45/1150 treatments (3.91%), with mean size 0.954 sarn (SD 0.138), and 0/650 controls. The tail alone therefore contributes about 0.037 sarn per treatment passage averaged over all repeats. In the earlier study whose overall treatment-control contrast was near zero, tail events were present but the control mean shift obscured their contribution to the mean. This reanalysis offers a distributional explanation for why its mean-based conclusion differed from the two positive-mean studies.

The local gate-79-to-80 interval averaged 0.8605 beats in the new treatment. Repeats in the >0.6 gauge-loss group did not show a resolved interval change relative to the rest; the observed difference was −0.0016 beats. The gauge and timing records therefore do not establish that the inferred near-unit gauge losses are tied to a corresponding within-passage timing change. The experiment cannot distinguish an actual discrete sarn decrement from an unusual kiv-associated gauge response, although the matched controls and recurrence of a near-unit tail in three independent datasets weigh against ordinary, treatment-independent gauge noise as the whole explanation.

## Testable claims

1. In the specified 8-sarn, station-80, one-forward-passage setup, the treatment-control mean loss is positive (this experiment: 0.0402 ± 0.0148 sarn), while the median contrast is approximately zero. A replication should report the full repeat-level distribution, not only the mean.
2. Under the same setup, a minority of repeats show a near-one-sarn post-passage gauge decrease: the pooled observed frequency is 45/1150, versus 0/650 matched controls. New preregistered replications can test the frequency and size without selecting a cutoff after seeing results.
3. The pooled tail contribution, approximately 0.037 sarn per passage, is numerically consistent with the repeated-passage mean slope near 0.036 sarn/visit reported in G03-P02. If the same process accounts for both, sufficiently dense repeat-level measurements over many visits should reveal predominantly small changes punctuated by near-unit drops, rather than a uniform decrement at each visit. This prediction is not established by the present single-passage experiment.
4. These data establish neither the microscopic origin nor the persistence, dose dependence, or independence of near-unit events. Simultaneous repeated gauges around verified passages and repeated-visit trajectories are needed to distinguish true abrupt sarn changes from kiv-associated readout effects and to test whether event rates remain constant as sarn changes.
