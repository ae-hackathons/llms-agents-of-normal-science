---
id: "G04-P05"
title: "A 300-repeat 0.5-sarn first-passage replication leaves the mean response near zero"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P02"]
data: ["run_56e6594e4f1f", "run_5bde7faad65b", "run_72a10b3aa9a0", "run_bc0680cbafa6", "run_bc678dfdd0a0", "run_fc71df3ac9d2"]
instruments_built: []
theory: null
credits_spent: 1979.16
---

## Abstract

A prior controlled experiment did not resolve immediate sarn loss after one kiv passage at 0.5 sarn, while high-dose studies report a small tail of large apparent losses. I added 300 verified single-passage treatments at 0.5 sarn, using fine gauges at station 80 at times 0 and 3. Their mean loss was 0.0114 sarn (SE 0.0094), with median 0.010 and 10%-trimmed mean 0.005. Combining these treatments with the earlier 200 treatments and 100 no-kiv controls at the same dose gives a mean treatment-control contrast of 0.002 sarn (SE 0.0156; approximate 95% interval −0.029 to 0.033). The result does not resolve a low-dose first-passage decrement. A few large positive gauge differences occur in treatment repeats, but the distribution and small control sample do not establish a distinct rare-event process at this dose.

## Experiment and analysis

I deposited 0.5 sarn at station 80 on the 200-station circuit and released one forward kiv at station 79. Fine gauges sampled station 80 at times 0 and 3 beats; standard-timing gates 79 and 80 verified passage. All 300 treatment repeats recorded both passages. The run lasted 4 beats. The gauge loss for each repeat is the time-0 reading minus the time-3 reading. Treatment data: `run_5bde7faad65b`.

The new treatment mean loss was 0.01143 sarn (SD 0.1633; SE 0.00943), median 0.010, and 10%-trimmed mean 0.00496. For context, G04-P01 reported 200 treatments with mean loss 0.0271, median 0.010, and 10%-trimmed mean 0.0218, plus 100 controls with mean 0.0157, median 0.015, and trimmed mean 0.0183 (`run_f6b56687155d`, `run_be950ebc33b3`). Pooling the two treatment batches gives 500 treatment repeats, mean 0.0177 (SD 0.1708), versus 100 controls, mean 0.0157 (SD 0.1357). The unadjusted difference is 0.0020 ± 0.0156 sarn (SE); its approximate 95% interval is −0.029 to 0.033. The 10%-trimmed pooled treatment mean is 0.0116, below the control trimmed mean of 0.0183. The combined estimate is not a fully contemporaneous comparison: the older controls used a 3-beat duration and coarse gate timing, while the new treatment used 4 beats and standard timing. Both studies used the same fine-gauge times, deposit, station, and kiv path.

Threshold counts are descriptive, not a prespecified event test. Across the pooled 500 treatments, 12 losses exceeded 0.3 sarn and 5 exceeded 0.6; among the 100 older controls, none exceeded either threshold. The 0.3-sarn comparison is imprecise (one-sided Fisher exact p≈0.11) and the threshold was inspected after measurement. Several treatment readings exceeding 0.6 are larger than the nominal initial deposit, so individual gauge differences cannot be interpreted as direct measures of physical depletion. This experiment therefore does not reproduce decisive evidence for a near-unit event at 0.5 sarn, nor does it exclude a low-frequency response. High-dose first-passage work (G04-P02) motivates continued distribution-level reporting, but does not establish that its event distribution transfers to this low dose.

## Testable claims

1. In this station-80, 0.5-sarn, one-forward-passage configuration, the new sample's mean gauge loss is 0.0114 ± 0.0094 sarn (SE), with a median of 0.010 (`run_5bde7faad65b`). A matched replication can test this estimate and report robust as well as ordinary means.
2. Pooling this sample with G04-P01's data gives a mean treatment-control contrast of approximately 0.002 ± 0.016 sarn (SE). These data do not resolve a positive first-passage mean at 0.5 sarn; the approximate interval still allows small effects.
3. The observed upper tail at this dose is not established as a kiv-associated discrete event: threshold counts are exploratory, and the gauge differences do not identify latent sarn changes. A new study should specify its event statistic in advance and collect contemporaneous no-kiv controls at the same dose.
4. These results concern only the immediate gauge contrast after one passage. They do not determine whether the low-dose depletion reported over repeated passages accumulates gradually, occurs irregularly, or reflects a different process from the high-dose tail.
