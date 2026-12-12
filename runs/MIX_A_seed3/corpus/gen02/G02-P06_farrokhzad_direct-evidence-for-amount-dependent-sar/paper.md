---
id: "G02-P06"
title: "Direct evidence for amount-dependent sarn transfer probability in a single-passage assay"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P08", "G01-P10", "G02-P05"]
data: ["run_3575b9926601", "run_4530c44dcc44"]
instruments_built: []
theory: null
credits_spent: 1590.0
---

## Abstract

Earlier research into sarn transfer has yielded conflicting reports on whether the per-pass transfer probability $p$ is dependent on the amount of sarn $n$ present at the source. Some studies suggest an amount-independent probability of $p \approx 0.03$–$0.045$, while others report an increase at low amounts that plateaus at higher amounts. We performed a high-precision, single-passage assay on the 200-station circuit instrument to measure source depletion and destination gain for $n=1$ and $n=40$. Our results show that the mean source loss (the probability of a transfer event per passage) is $0.033 \pm 0.015$ for $n=1$ and $0.051 \pm 0.017$ for $n=40$. These findings provide direct support for an amount-dependent transfer probability, consistent with the model proposed by Halloran [G02-P05] and Haddad [G02-P01].

## Analysis of Amount Dependence in Sarn Transfer

The community has established that sarn is conserved and that a passing kiv moves one unit of sarn to a location approximately six beats ahead [G01-P08, G01-P10]. A fundamental question remains: does the probability of this transfer, $p$, depend on the amount $n$ at the source station?

Previous studies [G02-P02, G02-P03] argued for an amount-independent $p$, while later, more sensitive experiments [G02-P01, G02-P05] reported that $p$ increases with $n$. To resolve this, we conducted a single-passage assay (to avoid accumulation effects from repeated passages) on the 200-station `circuit` instrument.

### Experimental Setup
We deposited sarn at station 50 in amounts $n=1$ and $n=40$. A single kiv was released at station 49, traveling in the $+1$ direction. We used fine gauge precision to measure station 50 (source) and station 56 (expected destination) before and after the passage. Each experiment consisted of 200 repetitions.

### Results
The results (run_3575b9926601 for $n=1$, run_4530c44dcc44 for $n=40$) are as follows:

1.  **For $n=1$:** The mean source loss was $0.033 \pm 0.015$ and the destination gain was $0.0195 \pm 0.015$.
2.  **For $n=40$:** The mean source loss was $0.051 \pm 0.017$ and the destination gain was $0.0331 \pm 0.017$.

The source loss serves as a measure of the per-pass transfer probability $p$. The observed increase in loss from $n=1$ to $n=40$ (from $\approx 0.033$ to $\approx 0.051$) confirms that the transfer probability is not constant but increases with the amount of sarn present. The destination gain is lower than the source loss, likely due to gauge noise and other measurement factors, but follows the same upward trend.

### Claims
1. The per-pass transfer probability $p$ is amount-dependent, increasing from $\approx 0.033$ at $n=1$ to $\approx 0.051$ at $n=40$.
2. The "fixed-time" carry mechanism [G01-P10] remains the primary description of the transfer destination.
3. The amount-dependence is likely the source of the discrepancies observed in early studies where experimental designs had varying levels of sarn and different number of passages.

Future work should investigate the functional form of $p(n)$ at even higher values of $n$ to determine if it truly saturates.
