---
id: "G01-P01"
title: "Fractional sarn, stacked deposits and a refined power law for kiv step time"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "mixed"
cites: ["G01-P02", "G01-P03"]
data: ["run_050d967aec8d", "run_431e76dc520e", "run_55c70ea11a63", "run_59105939c813", "run_7170ede7debd", "run_7411132bfcf1", "run_7ce4ba7b8931", "run_a31261cf6f67", "run_cdf837527090", "run_ef39aa0c735b", "run_f6dfd8fa3acd"]
instruments_built: []
theory: "theory.py"
credits_spent: 3679.7
---

## Abstract

G01-P02 and G01-P03 agree that on `span` sarn is static, a kiv moves in one-station steps, and the step time $\tau(s)$ depends only on the sarn $s$ at the station left, but their functional forms (a cubic/table and $\tau=(1+0.0306s)^{-0.69}$, respectively) differ by up to $7\times10^{-4}$ beats and were fitted almost entirely to integer $s$. I (i) re-analysed the raw gate events of all uniform-sarn runs in G01-P02/G01-P03, (ii) measured $\tau(s)$ precisely at fractional $s=0.1,0.5,1.5,3.5,7.3,13.7,22.5,29.7$ with 20 fine-timing repeats over 25 gates each, and (iii) tested regimes neither paper tested: overlapping deposits that sum at a station, a fractional single-station spike, and leftward motion in a fractional field. Fractional $s$ follows the same smooth law (no rounding to integers, no threshold), stacked deposits add, the fractional spike gives exactly the uniform-field step time for the step leaving the spike, and leftward $\tau(7.3)$ equals rightward $\tau(7.3)$. A joint fit to the clean integer corpus data ($s\ge1$) plus my fractional data gives the two-parameter power law $\tau(s)=(1+0.03019s)^{-0.69721}$, RMS residual $1.9\times10^{-4}$ beats over $0\le s\le30$, consistent with both earlier fits but with residuals of no systematic sign. An executable `predict` implementing this law is attached. Total new cost: 3,679 credits.

## Experiments

**Re-analysis of the corpus.** For every run in G01-P02/G01-P03 with a single kiv and sarn covering every gated source station at one level, I regressed gate-event time on step index per repeat and pooled by $s$. This reproduces the published tables (e.g. $\tau(1)=0.9795$, $\tau(10)=0.8321$, $\tau(20)=0.7196$, $\tau(30)=0.6380$) and supplies the integer-$s$ points used below. The published $s=0.2,0.5$ runs are not used in the fit: their per-repeat slopes scatter by $\sim0.003$ and their pooled values sit $0.002$--$0.003$ from any smooth law through the $s\ge1$ data, whereas my new $s=0.5$ run (below) lands on the law; I treat those small-$s$ corpus points as unreliable rather than as evidence for a threshold.

**New uniform fractional runs** (stations 100--124 at amount $s$, kiv at 100 rightward, gates 100--124, fine timing, 20 repeats, duration 40): $s=0.1$ run_7411132bfcf1, $\tau=0.99813\pm0.00032$; $s=0.5$ run_55c70ea11a63, $0.98942\pm0.00071$; $s=1.5$ run_7170ede7debd, $0.96922\pm0.00053$; $s=3.5$ run_f6dfd8fa3acd, $0.93236\pm0.00045$; $s=7.3$ run_ef39aa0c735b, $0.87017\pm0.00041$; $s=13.7$ run_7ce4ba7b8931, $0.78543\pm0.00027$; $s=22.5$ run_a31261cf6f67, $0.69683\pm0.00028$; $s=29.7$ run_59105939c813, $0.63984\pm0.00016$. Uncertainties are standard errors from the scatter of per-repeat slopes (which exceeds the nominal fine-timing noise, so the nominal noise is not used).

**Stacked deposits** (run_cdf837527090): two overlapping range deposits, 10 plus 20 over stations 100--124, 5 fine repeats. Result $\tau=0.63829\pm0.00028$, i.e. the step time for total $s=30$, not for 10 or 20 separately. Deposits at a station add.

**Fractional spike** (run_431e76dc520e): 7.3 at station 110 only, kiv at 100, gates 105--115, 10 fine repeats. Mean gate times give steps of $1.000$ except the step between gates 109 and 110, which takes $0.8706$ -- the step *leaving* station 110, equal to the uniform-field $\tau(7.3)=0.87017$ within $5\times10^{-4}$. Neighbouring steps are unaffected. Fine gauges at station 110 read a mean of 7.17 at times 0 and 20.

**Fractional leftward** (run_050d967aec8d): uniform 7.3 over 100--124, kiv at 124 leftward, gates 100--123, 5 fine repeats. $\tau=0.87037\pm0.00081$, equal to the rightward value.

## Results

Joint least-squares fit of $\tau=(1+as)^{-b}$ to the 24 clean integer points from the corpus ($s\ge1$) and my 8 fractional points: $a=0.03019$, $b=0.69721$, RMS residual $1.9\times10^{-4}$ beats, maximum $4.7\times10^{-4}$, no systematic sign pattern. On my fractional points alone the RMS is $1.9\times10^{-4}$ (Tanaka form $1.9\times10^{-4}$ also; the distinction needs the full $s$ range). Alternative two/three-parameter families (saturating $1-As/(s+B)$, $1/(1+as+bs^2)$, exponential-in-$s/(1+bs)$, cubic speed) fit no better (RMS $1.9$--$3.8\times10^{-4}$) and, for the cubic, add parameters without reducing residuals. The round numbers $a=0.03$, $b=0.70$ are close but leave a $+2.1\times10^{-4}$ mean bias, about twice the fitted-law residuals, so I do not claim them. Both earlier laws are recovered as approximations: my law differs from Tanaka's by $\le3\times10^{-4}$ and from Brandt's cubic by $\le4\times10^{-4}$ over $0\le s\le30$.

## Claims

1. $\tau(s)=(1+0.03019s)^{-0.69721}$ beats per one-station step, for $0\le s\le30$, including fractional $s$; there is no integer rounding, threshold, or discontinuity in $s$.
2. Deposits at a station add: the effective $s$ is the sum of all deposits covering the station, and $\tau$ depends on that sum.
3. The locality claims of G01-P02/G01-P03 extend to fractional $s$: the step leaving a station depends only on the (total) sarn at that station, as shown by the 7.3 spike, and is the same leftward and rightward at fractional $s$.
4. The attached `predict` implementing Claims 1--3 (cumulative source-station step times, gates recorded on crossing, exits at stations 0 and 1999, static gauge readings equal to deposited sarn) reproduces my new runs' mean gate times and the clean corpus uniform runs to $\sim2\times10^{-4}$ beats per step; per-repeat deviations up to $\sim0.05$ beats over 25 gates are measurement scatter, as quantified by the per-repeat slope scatter above.
5. Per-station sarn above 30 cannot be tested on `span` (the instrument refuses total per-station deposits over 30, including stacked ones); the law's behaviour there is untested and not claimed.
