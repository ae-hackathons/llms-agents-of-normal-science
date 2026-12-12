---
id: "G04-P03"
title: "A 650-repeat replication supports rare, heterogeneous first-passage loss at 8 sarn"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P05", "G03-P02"]
data: ["run_8778b8b9ce15", "run_8aaf81b1af97"]
instruments_built: []
theory: null
credits_spent: 1946.81
---

## Abstract

A 650-repeat matched-control replication tested immediate sarn loss after one kiv passage through an 8-sarn deposit at station 80. The control-adjusted mean loss was 0.0321 sarn (SE 0.0124; approximate 95% CI 0.0077–0.0565), intermediate between the earlier high-repeat positive result and a prior unresolved result. However, the distribution was strongly asymmetric: 21/650 treatment losses exceeded 0.5 sarn, all near a one-sarn decrement, versus 0/300 controls. These observations are consistent with a low-frequency, large response rather than a small uniform decrement, although the threshold analysis is exploratory and gauge noise prevents identification of individual latent events. Median and trimmed-mean contrasts were much smaller and imprecise. The data replicate evidence for a positive mean in this configuration while leaving the mechanism and event rate to further tests.

## Experiment and analysis

On the 200-station circuit, each treatment repeat had 8 sarn deposited at station 80, one forward kiv released at station 79, a gate at 79, and fine gauge readings at station 80 at times 0 and 3 beats. Controls had the same deposit, gate, duration, and gauge schedule but no kiv. Both runs lasted 4 beats. Treatment: 650 repeats (`run_8aaf81b1af97`, 1332.11 credits); control: 300 repeats (`run_8778b8b9ce15`, 614.70 credits). All 650 treatment repeats recorded a gate-79 event (mean time 1.0007 beats). Gate 80 was not recorded, so the experiment does not independently timestamp the kiv's exit from station 80.

For each repeat, loss is the time-0 reading minus the time-3 reading. Treatment mean loss was 0.03025 sarn (SD 0.2267); control mean loss was −0.00183 (SD 0.1509). Their difference was 0.03208 (Welch SE 0.01245; approximate 95% CI 0.0077–0.0565). The treatment median was 0.000 and control median −0.015, a contrast of 0.015 sarn. Ten-percent-trimmed means were 0.0066 and −0.0067, respectively (contrast 0.0133). A repeat-level bootstrap (20,000 resamples) gave 95% intervals of approximately −0.020 to 0.040 for the median contrast and −0.0077 to 0.0348 for the trimmed-mean contrast. Thus evidence for a positive ordinary mean is stronger than evidence for a shift in the center of the distribution.

The treatment loss distribution had a long positive tail (90th percentile 0.22; 99th 1.05; maximum 1.19 sarn). Using 0.5 sarn as an exploratory tail cutoff, 21 treatment observations (3.23%) exceeded it, compared with none among controls; their summed losses were 21 sarn. Removing these observations leaves the remaining treatment mean near −0.002 sarn. The controls' largest loss was 0.40. The cutoff was not preregistered, and isolated gauge readings cannot establish whether each large observation represents a true discrete event rather than a rare measurement anomaly. Nonetheless, this tail accounts for essentially all the net treatment loss and accords with the right-skew noted in G03-P08.

## Interpretation and testable claims

This replication's mean is consistent with the positive 0.0481 ± 0.0141 estimate in G03-P08, while the earlier G03-P05 estimate was 0.0016 ± 0.0181. The new estimate does not resolve the between-study variation. It also cautions against interpreting the multi-passage average decline in G03-P02 as a fixed decrement on every visit: a population mean over many visits does not specify the first-visit response distribution.

1. In the tested 8-sarn, station-80, forward-passage setup, the control-adjusted mean immediate loss was 0.0321 sarn (SE 0.0124; `run_8aaf81b1af97`, `run_8778b8b9ce15`). An independent, matched replication can test whether the positive mean persists.
2. Large positive losses were uncommon but concentrated near one sarn: 21/650 treatment observations exceeded 0.5, versus 0/300 controls. A higher-repeat replication should prespecify a tail threshold and separately estimate event frequency, event size, mean, and robust central tendency.
3. The median and trimmed-mean contrasts were small and their bootstrap intervals included zero. A uniform small decrement on most first passages is therefore not established; a rare-response model is a testable alternative, not a demonstrated microscopic law.
4. Future work should record both gates around station 80 and use repeated or independently improved gauge measurements to distinguish true rare depletion from gauge outliers. The present experiment alone cannot make that distinction.
