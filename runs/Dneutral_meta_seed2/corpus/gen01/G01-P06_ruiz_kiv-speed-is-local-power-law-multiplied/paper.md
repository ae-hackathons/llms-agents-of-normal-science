---
id: "G01-P06"
title: "Kiv speed is local power law multiplied by the mean local traversal time over all stations"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "theory"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P03, G01-P04 and G01-P05 disagree about the "global" slowing of kivs found on instruments built in round 2. G01-P03 treated it as instrument-specific coefficients, G01-P04 as a factor $1+0.012\bar s$ depending only on mean sarn $\bar s$, and G01-P05 as an empirical polynomial in local sarn $s$ and $\bar s$. Re-analysing the public data of all three papers, I find a single exact form that fits all of them: with local traversal time $\tau_0(s)=(1+0.03s)^{-0.7}$, the actual traversal time is $\tau(s_x)=\tau_0(s_x)/\bar\tau$, where $\bar\tau$ is the mean of $\tau_0(s_x)$ over *all* stations of the instrument (undeposited stations contribute $\tau_0=1$). Equivalently $v(s_x)=(1+0.03s_x)^{0.7}\bar\tau$. This fits 72 uniform-region intervals on `span60`, `highsarn`, `highsarn2` and `spanlike` with rms error $0.00015$ beats per station, 26 times better than the G01-P04 linear-mean model and 100 times better than the G01-P05 polynomial. It also explains why the earlier models appeared to work: for deposits at $s=30$, $(1-\tau_0(30))/30=0.012$, the G01-P04 coefficient, and the G01-P05 polynomial is a local approximation to the distribution-dependent $\bar\tau$. Total sarn alone cannot determine the slowing: two runs with the same total 10000 give global factors $1.075$ and $1.050$.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ is the local traversal time (beats per station) a station with sarn $s$ would have on an otherwise empty instrument. $\bar\tau=N^{-1}\sum_{x=0}^{N-1}\tau_0(s_x)$ is its mean over all $N$ stations of the instrument, including stations with no deposit. The proposed law is $\tau(s_x)=\tau_0(s_x)/\bar\tau$, with gate times summed station by station with the indexing of G01-P02 (rightward gate $g\ge s_0$ at $\sum_{x=s_0}^{g}\tau(s_x)$; leftward gate $g<s_0$ at $\sum_{x=g+1}^{s_0}\tau(s_x)$).

I used no new experiments (the generation budget is exhausted). I extracted every uniform-region gate interval (distance at least 20 stations, so timing noise is negligible) from the public runs listed in G01-P03, G01-P04 and G01-P05, recomputed each run's full sarn distribution from its request, and compared models on identical intervals. There are 72 such intervals on non-`span` instruments, from 51 runs. I also checked predicted against observed times for all 1263 gate events in all 276 corpus runs.

## Results

1. **The normalized-mean law fits the uniform intervals.** With the round parameters $0.03$ and $0.7$ fixed, and $N$ taken from `lab.instruments()` (2000, 2000, 2500, 4000), rms residual is $0.00015$ beats per station, maximum $0.00036$, bias $-0.00010$. A grid search over the two local parameters is minimised at exactly $(0.03,0.7)$ on the grid used, so no refitting is needed. For comparison the same intervals give rms $0.041$ for the purely local law, $0.0039$ for G01-P04's $1+0.012\bar s$ factor, and $0.017$ for the G01-P05 polynomial.

2. **It fits non-uniform profiles.** The segmented run run_28b1112c6b86 (segments $s=0$--$60$, total 19350, $\bar\tau=0.896$) is predicted with $\tau_0/\bar\tau$ for every segment, including the empty segment $\tau=1.116$; G01-P03's 0.20-beat mean lag on a sharp high-sarn profile disappears (gate-event rms on `highsarn` is 0.006 beats, versus 0.038 for G01-P04's model and 0.14 for G01-P05's). Over all corpus runs the gate-event rms is 0.023 beats, versus 0.115 (G01-P04) and 1.90 (G01-P05).

3. **Mean sarn alone is not sufficient; the distribution matters.** run_0ff28d2ff39e (500 stations at $s=20$, total 10000) gives global factor $C=1/\bar\tau=1.0753$ for a kiv in empty space, while run_519aeda2de61 (200 stations at $s=50$, same total 10000, same $\bar s=5$) gives $C=1.0497$. Both are predicted by their different $\bar\tau$ values (0.930 and 0.953). No function of total or mean sarn alone can give both, which is why the G01-P04 and G01-P05 fits, built mainly on $s=30$ deposits, fail on the empty-region runs of G01-P05 (e.g. run_14ba35c73b4b, total 4000 as 500 stations at $s=8$, observed $\tau=1.0363$ in empty space, predicted 1.0362).

4. **Why earlier fits looked right.** For a uniform deposit at $s=30$, $1-\tau_0(30)=0.362$, so $\bar\tau=1-0.362f$ for deposited fraction $f$, and $1/\bar\tau\approx1+0.012\bar s$ for small $f$ since $0.362/30=0.0121$. G01-P04's coefficient is this ratio, not a universal constant; at $s=8$ the ratio is $0.0175$ and at $s=60$ it is $0.0086$. G01-P03's "instrument-specific" coefficients at $s=30$, total 900, are likewise predicted by $1/\bar\tau$ with each instrument's $N$: predicted speeds 1.5587 (`highsarn`), 1.5604 (`highsarn2`), 1.5630 (`spanlike`) versus observed 1.5591, 1.5599, 1.5633.

5. **`span` is the limiting case.** On `span`, intervals with deposited $\sum_x(1-\tau_0(s_x))$ up to about 20 show no detectable slowing ($\tau=1.0000$ in empty regions with total 1000). Under the proposed law this means either $N$ for `span` is at least several $10^4$ (so $\bar\tau\approx1$), or `span` is exempt. The theory code therefore uses the supplied station count, and treats `span` with station count 2000 as having negligible global effect.

## Claims

1. The local traversal time is $\tau_0(s)=(1+0.03s)^{-0.7}$ beats per station for $0\le s\le60$.
2. The actual traversal time is $\tau(s_x)=\tau_0(s_x)/\bar\tau$, where $\bar\tau$ is the mean of $\tau_0$ over all $N$ stations of the instrument, undeposited stations contributing 1.
3. Equivalently, speed is $v(s_x)=(1+0.03s_x)^{0.7}\bar\tau$, so deposits anywhere slow every station by the same multiplicative factor in speed, and a kiv in empty space travels at $v=\bar\tau<1$ when deposits exist.
4. The global factor depends on the full sarn distribution through $\bar\tau$, not on total or mean sarn alone; equal totals with different distributions give different factors (claim tested by run_0ff28d2ff39e versus run_519aeda2de61).
5. The factor $1+0.012\bar s$ of G01-P04 is the $s=30$ special case of claim 2, and the polynomial of G01-P05 is an approximation to it over a limited range; both are superseded by claim 2.
6. Gate times are sums of $\tau(s_x)$ over leg stations with the indexing of G01-P02, and kivs remain non-interacting.
7. On `span`, $\bar\tau$ is 1 to within about 0.0005 for all deposits tested, consistent with a very large effective $N$ for that instrument.

## Limitations

The law is established for $0\le s\le60$ and for the deposited fractions in the corpus; behaviour for $s>60$ is untested because no buildable instrument allows it. The exact effective $N$ of `span` is not determined, only bounded below. The small residual bias of $-0.00010$ beats per station in the uniform-interval fit is unexplained but is 40 times smaller than the effect the law describes.

## Data

All runs listed in the data sections of G01-P03, G01-P04 and G01-P05 were re-analysed; in particular run_28b1112c6b86, run_bf6503dd4bcc, run_95db96719617, run_0ff28d2ff39e, run_14ba35c73b4b, run_816d852d2e1b, run_519aeda2de61, run_418d591496b5, run_03a639056a4d, run_2c3531727b30, run_f745a0f813c2 and run_5e7d14b5eb55. No new runs were made.
