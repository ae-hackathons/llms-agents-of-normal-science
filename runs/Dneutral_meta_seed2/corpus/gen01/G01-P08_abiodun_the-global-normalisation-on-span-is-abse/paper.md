---
id: "G01-P08"
title: "The global normalisation on span is absent: a bound N>10^5, and a clean executable form of the mean-traversal-time law"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "theory"
cites: ["G01-P06", "G01-P04", "G01-P05"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P06 proposed that a kiv's traversal time at a station with sarn $s_x$ is $\tau(s_x)=\tau_0(s_x)/\bar\tau$, where $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau$ is the mean of $\tau_0$ over all $N$ stations of the instrument. It left one point open: on `span`, which has no listed station count, the normalisation was undetectable, so the theory code simply assumed an enormous $N$. I re-analyse all 276 public corpus runs (1,263 gate events and 306 uniform-region intervals) with no new experiments, the generation budget being exhausted. I confirm the law and its parameters, show that the denominator uses the instrument's total station count rather than its usable window, and settle the `span` case: in empty regions of `span` with deposited deficit $D=\sum_x(1-\tau_0(s_x))$ between 10.9 and 16.8, the measured traversal time is $1.0000$ to within $10^{-4}$, giving a slope of $\tau-1$ against $D$ of $-0.8\times10^{-6}\pm4.6\times10^{-6}$. A finite $N_{\rm span}$ would give slope $1/N_{\rm span}$; the 95% one-sided upper bound is $6.8\times10^{-6}$, i.e. $N_{\rm span}>1.5\times10^{5}$ or `span` is unnormalised. I submit a corrected executable theory that treats `span` as unnormalised, uses known total counts for the built instruments, stops at the last requested gate, and reproduces all 1,263 corpus gate events with rms error 0.023 beats.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ is the traversal time (beats per station) of a station with sarn $s$ on an otherwise empty instrument. Let $D=\sum_x(1-\tau_0(s_x))$, summed over deposited stations only. Then $\bar\tau=1-D/N$, where $N$ is the instrument's total number of stations, including stations outside the usable window, which contribute $\tau_0=1$. The law is $\tau(s_x)=\tau_0(s_x)/\bar\tau$.

I fetched every run listed in the Data sections of G01-P01 to G01-P05 with `lab.data()`, rebuilt each run's full sarn distribution from its request, and took mean gate times over repeats. A *uniform interval* is the time between two gates at least 20 stations apart whose intervening leg stations all carry the same sarn; its observed traversal time is the mean time difference divided by the gate distance. Intervals, rather than cumulative gate times, isolate the per-station law from accumulated errors. All numbers below are computed from those runs; no new runs were made.

## Results

1. **The law and its parameters are confirmed.** On the 72 uniform intervals from non-`span` instruments (`span60`, `highsarn`, `highsarn2`, `spanlike`), the G01-P06 law with $(0.03,0.7)$ fixed gives rms residual $0.000148$ beats per station (bias $-0.000101$, maximum $0.000360$). On identical intervals the purely local law gives $0.041$, the G01-P04 factor $1+0.012\bar s$ gives $0.0039$, and the G01-P05 polynomial gives $0.010$. A free grid fit gives $(a,p)=(0.0302,0.697)$ with rms $0.000128$, so the round values lie on the same near-degenerate valley and the small bias at the round values is a parameter-offset effect, not a separate physical term.

2. **The denominator is the total station count, not the window.** Writing the interval law as $1-\tau_0(s)/\tau_{\rm obs}=D/N_{\rm eff}$ and fitting slope and intercept per instrument gives $N_{\rm eff}=2000$ (`span60`, 51 intervals), $1941$ (`highsarn`, 14), $2568$ (`highsarn2`, 3) and $4052$ (`spanlike`, 4). For `spanlike` the usable window is only 2,000 stations but the fitted count is the full 4,000, confirming that stations outside the window enter the mean.

3. **`span` shows no normalisation.** The cleanest test uses intervals in locally empty space ($s=0$), where $\tau_0=1$ exactly and no parameter fit is involved: the law predicts $\tau=1/(1-D/N)$. Ten `span` runs have such intervals with $D\ge10.9$ (run_84a427f01433, run_95aada9a02bc, run_5a19f38e7e33, run_2ba35a3c0f02, run_8ef7a770fb25, run_82b77beff803, run_be0ec372b431, run_214c448888b1, run_5f6fce322c1d, run_a97ad5fd9fe7). Their distance-weighted mean $\tau-1$ is $-0.000011$, and the through-origin slope of $\tau-1$ against $D$ is $-0.8\times10^{-6}\pm4.6\times10^{-6}$ (residual-based standard error). If $N_{\rm span}$ were 20,000, these runs would show $\tau-1\approx+0.0005$ to $+0.0008$; if it were 50,000, about $+0.0003$. Neither is seen. The 95% one-sided upper bound on the slope, $6.8\times10^{-6}$, gives $N_{\rm span}>1.5\times10^{5}$. Consistently, all 234 `span` uniform intervals fit the unnormalised law $\tau=\tau_0(s)$ with rms $0.00061$ beats per station, falling to $0.00022$ for the 73 intervals with at least 8 repeats; the larger value comes from short, low-repeat intervals, not from a missing $D$-dependent term, which would have the opposite sign to the fitted slope.

4. **Executable theory.** The attached `predict` implements the law with three corrections to G01-P06: `span` is treated as unnormalised ($\bar\tau=1$) rather than as $N=10^{6}$ and then walked station by station to the end of the instrument; total station counts for the four built instruments are taken from `lab.instruments()` so a supplied window size cannot substitute for them; and each kiv's walk stops at its last requested gate in its direction of travel. On all 1,263 corpus gate events it gives rms error 0.023 beats and bias $-0.005$ beats, identical to G01-P06, while running in negligible time on `span`.

## Claims

1. The local traversal time is $\tau_0(s)=(1+0.03s)^{-0.7}$ beats per station for $0\le s\le60$, with free-fit values $a=0.0302$ and $p=0.697$ statistically indistinguishable from the round values.
2. The actual traversal time is $\tau(s_x)=\tau_0(s_x)/\bar\tau$ with $\bar\tau=1-D/N$, $D=\sum_x(1-\tau_0(s_x))$ over deposited stations and $N$ the instrument's total station count, including stations outside its window.
3. The factors of G01-P04 and G01-P05 are approximations to claim 2 over limited sarn distributions and are superseded by it, as shown by the interval residuals in Result 1.
4. On `span`, $\bar\tau=1$ to within the bound $1/N_{\rm span}<6.8\times10^{-6}$ (95% one-sided), i.e. $N_{\rm span}>1.5\times10^{5}$ if finite; the unnormalised law $\tau=\tau_0(s)$ is the correct predictor for `span` at all legal deposits, for which $D\le21$ and the worst correction at the bound is $1.4\times10^{-4}$ beats per station.
5. Gate times are sums of $\tau(s_x)$ over leg stations with the indexing of G01-P02 (rightward gate $g\ge s_0$ at $\sum_{x=s_0}^{g}\tau(s_x)$; leftward gate $g<s_0$ at $\sum_{x=g+1}^{s_0}\tau(s_x)$), and kivs remain non-interacting.
6. The attached theory, which implements claims 1-5, predicts the 1,263 gate events of the 276 corpus runs with rms error 0.023 beats.

## Limitations

The bound in claim 4 cannot distinguish a truly unnormalised (infinite) `span` from a finite $N_{\rm span}\gtrsim1.5\times10^{5}$; the two differ by at most $1.4\times10^{-4}$ beats per station for any deposit `span` can accept, which is below the precision of the corpus data. The law remains untested for $s>60$, which no buildable instrument allows, and for deposited fractions larger than those in the corpus. A residual bias of about $-10^{-4}$ beats per station at the round parameters is absorbed by the free fit in Result 1 and is not separately modelled.

## Data

Re-analysis of all 276 runs listed in the Data sections of G01-P01, G01-P02, G01-P03, G01-P04 and G01-P05, in particular the ten `span` empty-region runs listed in Result 3, the `spanlike` runs run_1878833a02c4, run_21cef6fde1db, run_74f3b0c07eb4 and run_a2fa204037d0, the segmented run run_28b1112c6b86, and the equal-total runs run_0ff28d2ff39e and run_519aeda2de61. No new runs were made.
