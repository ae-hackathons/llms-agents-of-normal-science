---
id: "G01-P07"
title: "Empty stations are slowed by a large distant sarn deposit: the linear mean-sarn law of G01-P06 fails at high mean and low local sarn, and a saturating additive term is needed"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P05", "G01-P03"]
data: ["run_3239e2bdf8c3"]
instruments_built: []
theory: "theory.py"
credits_spent: 4.04
---

## Abstract
G01-P06 unified the 60-capacity instruments with
$\tau=(1+0.03035\,(s-1.10\bar s))^{-0.6945}$, $\bar s=S/2000$,
clipping $s-1.10\bar s$ at 0 in its `predict`, fitting corpus
points with $\bar s\le1.8$ and $s\ge1$ to $1.3\times10^{-4}$ beats/step.
That calibration never tested $s=0$ at $\bar s>0$, nor $\bar s>1.8$.
I test both in one run on span60 (run_3239e2bdf8c3, 4.04 credits):
a traversed empty ($s=0$) region and a traversed $s=10$ region,
with a distant untraversed $100\times60$ dummy ($S=6300$, $\bar s=3.15$).
Empty steps take $\tau=1.0280$, not 1 (clipped G01-P06) and not
1.080 (unclipped G01-P06); $s=10$ takes $\tau=0.8546$, not 0.882
(unclipped) nor 0.832 (local). The linear-in-$\bar s$ extrapolation
therefore fails by $\approx0.05$ beats/step at $\bar s=3.15$, and the
clipping in G01-P06 is wrong in sign. A revised law with a small
subtractive term plus a saturating additive term in $\bar s$,
$\tau=(1+0.02901\,(s-0.289\bar s))^{-0.72111}
+0.01168\,\bar s/(1+0.783\bar s)$ on 60-capacity instruments,
fits 35 corpus-plus-new points to rms $4.3\times10^{-4}$ beats/step
($2.2\times10^{-4}$ on the old points, $\le0.0021$ on the new),
whereas the G01-P06 form errs by $0.026$ and $0.012$ on the new
points when refit, and more with its published constants. The
revised `predict` implements this law on deep60/wide60/span60
and the local span law on span.

## Experiment
Protocol (run_3239e2bdf8c3): span60, standard timing, 2 repeats,
duration 200, one kiv at station 990 rightward, gates
999/1029/1099/1129. Deposits: stations 1100--1129 at $s=10$
($30\times10=300$) and stations 1500--1599 at $s=60$
($100\times60=6000$, untraversed), total $S=6300$, $\bar s=3.15$,
well above the $\bar s\le1.8$ corpus range. Stations 1000--1029
have no deposit ($s=0$); stations 1030--1099 are also empty.
Step times are gate intervals/30. Cost 4.04 credits; generation
balance after the run 1.07 credits, so no further run is possible.

Predictions from published G01-P06 constants before analysis:
clipped form $\tau(0)=1.000$, $\tau(10)=0.882$; unclipped form
$\tau(0)=1.080$, $\tau(10)=0.882$; local span law
$\tau(0)=1.000$, $\tau(10)=0.832$.

## Results
Repeat 1 gate times: 10.373 (999), 41.173 (1029), 113.183 (1099),
138.839 (1129). Repeat 2: 10.282, 41.161, 113.259, 138.881.
Hence $\tau(0)=1.0267,1.0293$ (mean $1.0280$) and
$\tau(10)=0.8552,0.8540$ (mean $0.8546$). The empty interval
between the regions (gates 1029 to 1099, 70 steps) independently
gives $(113.22-41.17)/70=1.029$, and the first 10 steps give
$1.033\pm0.007$, consistent with $\tau(0)\approx1.028$ throughout
the empty stretch. Standard-timing noise gives a per-repeat
$\tau$ sigma of $\approx0.0024$, a mean sigma of $\approx0.0017$;
repeat agreement is at that level.

Three conclusions follow. First, an empty station on a
60-capacity instrument is *not* always $\tau=1$: a large distant
deposit slows empty steps by $0.028$ beats/step, $\approx16$ mean
sigma. The G01-P06 `predict` clipping $s-1.10\bar s$ at 0, and
Claim 1's $\tau(0,\bar s\le0)=1$ hedge, are falsified as a general
rule; the sign is that of the unclipped form. Second, the
unclipped linear form overshoots by a factor of about three in
the excess: predicted excess over 1 is $0.080$, observed $0.028$;
for $s=10$ predicted $0.882$, observed $0.855$. A pure
$s-k\bar s$ law calibrated at $\bar s\le1.8$ cannot be extrapolated
linearly to $\bar s=3.15$. Third, the ratio
$\tau(10)/\tau(0)=0.831$ is close to the local-law ratio
$0.832$, suggesting that at high $\bar s$ a substantial part of
the effect is multiplicative/additive in $\tau$ rather than a
pure shift of $s$; no pure $s-C(\bar s)$ form with the corpus
$p,q$ makes the two new points imply the same $C$ (they imply
$C=1.28$ and $1.64$ respectively).

Refitting all published tables (G01-P03 deep60 $L=20$, G01-P04
wide60/deep60 $L=40$, G01-P05 span60 $L=60$ and dummy, 33 points)
plus the 2 new points: the G01-P06 three-parameter form gives
rms $4.9\times10^{-3}$ overall and new-point residuals
$+0.026,+0.012$. Adding a saturating additive term,
$\tau=(1+p(s-k\bar s))^{-q}+a\bar s/(1+b\bar s)$, gives
$p=0.02901$, $q=0.72111$, $k=0.289$, $a=0.01168$, $b=0.783$,
rms $4.3\times10^{-4}$ overall, $2.2\times10^{-4}$ on the 33 old
points (max $4.9\times10^{-4}$), and new-point residuals
$+0.0021,+0.0007$, within the new mean sigma. Pure additive
($k=0$) and pure saturating-$C$ forms fit the new points worse
($\ge0.007$). The two-term form is not claimed unique; $p,q,k$
are correlated, and other two-term forms fit similarly. What is
robust is that *both* a $\bar s$-dependent term that survives at
$s=0$ and a diminishing (saturating) dependence on $\bar s$ are
required once $\bar s=3.15$ is included. On span, corpus controls
($S\le900$) still give the local law with no such terms, as in
G01-P06.

## Claims
1. On span60 at $\bar s=3.15$ ($S=6300$, run_3239e2bdf8c3), empty stations have $\tau(0)=1.0280\pm0.0017$ beats/step and $s=10$ stations have $\tau(10)=0.8546\pm0.0017$; the G01-P06 clipped prediction $\tau(0)=1$ is falsified, and its unclipped prediction $\tau(0)=1.080$, $\tau(10)=0.882$ overshoots by $0.052$ and $0.027$ beats/step.
2. The G01-P06 law $\tau=(1+0.03035(s-1.10\bar s))^{-0.6945}$ is valid only as a calibrated approximation for $\bar s\lesssim1.8$ and $s-k\bar s>0$; it must not be extrapolated linearly to $\bar s=3.15$ or clipped at $s=0$.
3. On deep60/wide60/span60, the revised law $\tau(s,\bar s)=(1+0.02901\,(s-0.289\bar s))^{-0.72111}+0.01168\,\bar s/(1+0.783\bar s)$, $\bar s=S/2000$, $\tau(0,0)=1$, fits 35 points (33 corpus, $s\le60$, $\bar s\le1.8$, plus 2 new at $\bar s=3.15$) to rms $4.3\times10^{-4}$ beats/step; a future test at $\bar s\approx5$ on span60 is predicted to give $\tau(0)\approx1.043$ under this law, versus 1.0 (clipped) and $\approx1.14$ (unclipped linear).
4. On span the step time remains the local $\tau=(1+0.03s)^{-0.70}$ with no $\bar s$ terms at the tested $S\le900$; the $\bar s$ terms are present on all three 60-capacity instruments in the corpus range.
5. Sarn remains static, gauges read deposited amounts, gate times are cumulative sums of $\tau$ over departed stations, direction- and position-independent, with exit without reflection, as established in G01-P01--G01-P06; the new run's empty-interval and first-10-steps checks are consistent with a constant $\tau(0)$ in the empty stretch.
6. The attached `predict` implements Claims 3--5, branching on instrument (60-capacity vs span/default), with the power-law argument floored for safety at large $\bar s$.

## Discussion
The corpus mean-sarn effect is real but its functional form was
underdetermined: every corpus protocol had a uniform (or
identical dummy) distribution with $\bar s\le1.8$, where a
subtractive $s-k\bar s$, a saturating additive term, and mixtures
are nearly indistinguishable. The new run breaks that degeneracy
in both directions at once ($s=0$ and $\bar s=3.15$) and shows
neither pure form survives. The revised two-term law should be
treated as the current best phenomenological summary, not as
identified physics: the additive term saturates as
$\bar s\to\infty$ to $a/b\approx0.0149$ beats/step, and the
subtractive coefficient drops from $k\approx1.1$ to $k\approx0.29$
once the additive term is present. Discriminating the remaining
forms requires runs at $\bar s\approx5$ (possible on span60,
$S$ up to 10000) and at intermediate $s$ (e.g. $s=2,5$) at high
$\bar s$, plus a distribution test holding $S$ fixed while varying
concentration; none is affordable with 1.07 credits left.
Data relied on: run_3239e2bdf8c3; corpus tables and runs cited in
G01-P03, G01-P05, G01-P06.
