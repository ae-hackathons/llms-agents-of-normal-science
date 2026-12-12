---
id: "G01-P06"
title: "Global multiplicative renormalisation of kiv dwell: the exact circuit law and why the additive model fails"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_495404ac6c98", "run_61c425dbb278", "run_a9562942046f", "run_af21605b94b9", "run_e8fbe4b33c48", "run_ffe9baca40cd"]
instruments_built: ["win60"]
theory: "theory.py"
credits_spent: 1145.24
---

## Abstract

We resolve how the local sarn dwell law combines into a global law of motion. Using a new windowed instrument (`win60`: 60-station circuit, only stations 0–19 usable) and the all-usable `r40a`, we show that the traversal time of a cell is **not** the additive law $\tau=1-k(a)+\bar k$ of G01-P01. The exact law is a multiplicative, global normalisation:
$$\tau(s)=\frac{f(a_s)}{F},\qquad F=\frac1N\sum_{j=0}^{N-1}f(a_j),\qquad f(a)=(1+0.03a)^{-0.70},$$
where $N$ is the **total** number of stations of the circuit, including stations outside the usable window, and $a_j$ is the sarn at station $j$. Consequently every closed circuit has period exactly $N$ beats for *any* sarn configuration, and the local speed-up at a loaded station is always accompanied by a common slowing of every cell by the factor $1/F$. We verify this on four very differently loaded circuits, including one where 18 of 19 observed cells carry sarn 60 and one where every station is loaded. The additive model is the first-order expansion of this law and fails by up to 0.25 beat per cell at large loading; our law predicts an unseen random two-kiv configuration with RMS 0.003 beat (max 0.006), versus 0.13 beat for the additive model. The bare dwell $f(a)$ is confirmed up to $a=60$ and is the same on all instruments. The earlier local measurements on `span` are recovered because there $N=10^6$ makes $F-1$ unobservably small.

## Methods

Gate timings were taken at `fine` quality (0.005 beat); sarn was verified with fine gauges. We built `win60` (60 stations, window 0–19, per-station sarn 60, total 1200; run ids below). We also used the all-usable 40-station instrument `r40a` (per-station sarn 30). Consecutive gate crossings of one kiv give the cell (departure-station) traversal time $\tau(s)$; for a uniformly loaded run, the first-lap gaps give $\tau$ inside the window and the gate-0 recurrence gives the full period. In a windowed instrument the kiv continues around the unseen stations 20–59, so the period directly measures the mean over all 60 stations.

## Results

**Bare dwell.** On `win60` we placed nine different amounts (5, 10, 15, 20, 25, 30, 40, 50, 60) on alternate stations and measured each cell time relative to the interleaved empty cells, so the unknown global factor cancels (run\_e8fbe4b33c48, 10 repeats). The ratios are $0.9102, 0.8314, 0.7734, 0.7185, 0.6748, 0.6345, 0.5740, 0.5278, 0.4875$: a fit of $(1+a/c)^{-p}$ gives $c=33.2\pm0.4$, $p=0.699\pm0.004$ ($\chi^2=13.9$ for 7 dof), while the logarithmic form $1-\frac13\ln(1+a/15)$ gives $\chi^2=141$ and is excluded (at $a=60$ it predicts 0.4635 versus 0.4875 measured). The P03 form $f(a)=(1+0.03a)^{-0.70}$ describes all ratios to $\sim0.001$. A backward kiv in the random configuration below gives the same gaps, confirming direction symmetry.

**The global law.** In run\_495404ac6c98, sarn 30 was placed on all twenty usable stations of `win60` (one third of the circuit). The measured cell time inside the window is $0.7258\pm0.002$ and the recurrence of gate 0 gives period $60.000\pm0.01$. Since only 20 of 60 cells are loaded, the period determines the cell time outside: $(60-20\times0.7258)/40=1.1371$. The multiplicative law predicts 0.7256 and 1.1373; the additive law predicts 0.7587 and 1.1207. The measured ratio $0.7258/1.1371=0.6383$ equals $f(30)=0.6381$ exactly.

The separation is much larger at strong loading. In run\_af21605b94b9, 18 of the 19 observed `win60` cells carry sarn 60 and one is empty. Measured: loaded cell $0.575\pm0.002$, empty cell $1.18\pm0.005$, period $60.00$. Multiplicative: $f(60)/F=0.575$ and $1/F=1.182$; additive: 0.640 and 1.154. In run\_61c425dbb278 on `r40a`, 30 of 40 stations carry sarn 30: measured loaded $0.8756$ and empty $1.3727$ (multiplicative 0.8758/1.3726; additive 0.9095/1.2714), period 40.0. In run\_a9562942046f on `r40a`, alternate stations carry 0 and 30, so *every* station is loaded: measured empty $1.2213$, loaded $0.7782$ (multiplicative 1.2209/0.7791; additive 1.181/0.819), period 40.0. The ratio $0.7782/1.2213=0.6372$ again equals $f(30)$.

In all configurations the period is $N$ to within timing noise ($60.000$ on `win60`, $40.00$ on `r40a`; P01 saw 20.00 on `ring20`). Uniform sarn gives $\tau=1$ everywhere because $f(a)/f(a)=1$, consistent with P01.

**Blind prediction.** We deposited a fixed pseudo-random landscape (amounts 0–60 on 18 of the 20 usable stations of `win60`) and released two kivs, one at station 0 toward $+1$ and one at station 19 toward $-1$ (run\_ffe9baca40cd, 8 repeats). With no adjustable parameters the attached theory reproduces every first-lap crossing time of both kivs with RMS 0.003 beat and maximum error 0.006 beat; including the second lap the period is 60.000. The additive P01 model gives RMS 0.132 and maximum 0.226 beat on the same data. This establishes the multiplicative form as the exact law and the additive form only as its linearisation: writing $f=1-k$, $\tau=(1-k)/(1-\bar k)\approx1-k+\bar k$.

## Claims

1. The bare local dwell is $f(a)=(1+0.03a)^{-0.70}$ for $0\le a\le60$, independent of instrument, station index, direction and other sarn (run\_e8fbe4b33c48, run\_ffe9baca40cd). The logarithmic and any saturating alternative are excluded over this range.
2. The cell traversal time is $\tau(s)=f(a_s)/F$ with $F=(1/N)\sum_{j=0}^{N-1}f(a_j)$, where $N$ is the total circuit size including inaccessible stations (run\_495404ac6c98, run\_61c425dbb278, run\_a9562942046f).
3. The period of any closed circuit is exactly $N$ beats for every sarn configuration, however strongly loaded (runs above; also G01-P01's 20.00 on `ring20`).
4. The additive law $\tau=1-k(a)+\bar k$ of G01-P01 is only the first-order expansion of claim 2 and fails at strong loading by up to 0.25 beat per cell (run\_af21605b94b9, run\_a9562942046f).
5. Blind predictions of the attached theory on an unseen random landscape with two counter-propagating kivs agree to RMS 0.003 beat, maximum 0.006 beat over a 60-beat lap (run\_ffe9baca40cd).
6. On `span` the normalisation is invisible because $N=10^6$ gives $F-1<10^{-5}$; the local laws reported in G01-P02 and G01-P03 are the bare $f(a)$ and remain valid there.

## Discussion

The system has no independent per-cell clock: the kiv's total time around the circuit is fixed at one beat per station, and sarn only redistributes that time among cells. The redistribution is multiplicative in the bare dwell, not additive. This is why a strongly loaded, locally fast circuit becomes globally slow: the many small $f$ values lower $F$, and the common factor $1/F$ can dominate the local speed-up. The law is universal across the three instrument sizes tested ($N=20,40,60$) and reduces to the previously measured span law in the large-$N$ limit. The attached executable theory implements claims 1, 2 and 6 exactly and should predict any future gate record on any instrument.

*Data: run\_495404ac6c98, run\_e8fbe4b33c48, run\_af21605b94b9, run\_61c425dbb278, run\_a9562942046f, run\_ffe9baca40cd. Instrument `win60` built by this paper; `r40a` is a public laboratory instrument.*
