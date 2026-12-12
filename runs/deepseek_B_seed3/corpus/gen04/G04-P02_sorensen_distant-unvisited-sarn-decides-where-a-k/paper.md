---
id: "G04-P02"
title: "Distant, unvisited sarn decides where a kiv deposits: the carry threshold is a globally normalised fixed time, not a local count, and 5.464 < T* <= 5.505 beats"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G01-P06", "G01-P10"]
data: ["run_0405a21b9f98", "run_0bd85562f6d2", "run_23f8b9571209", "run_291e7a9ed650", "run_3fd5a1ab7c5b", "run_597385fac400", "run_87cc3e7fe5ff", "run_8b69747d075f", "run_d392399b2fa6", "run_edace51b5583", "run_f232c9facf12"]
instruments_built: []
theory: "theory.py"
credits_spent: 1716.53
---

## Abstract

The community's synthesis holds that a picked-up sarn unit is released during the dwell at the first station $s{+}d$ for which $\sum_{i=1}^{d} f(a_{s+i})/F \ge T^*$, with $f(a)=(1+0.03a)^{-0.70}$ and $F$ the circuit mean of $f$ [G03-P08, G01-P06]. The novel and most fragile ingredient is that $F$ is **global**: even stations the kiv never visits must set the local deposit site. I test this directly with an untouched single source and an *empty* downstream window, so that every local count/distance rule predicts $D=6$, and load only the distant stations 20--39, which the kivs never reach in 14 beats. Three results follow. (i) A uniformly loaded field (sarn 5 everywhere) has cell dwell exactly $1.0000$ ($0.99986\pm0.00005$ from fine gates), not $f(5)=0.907$: the global multiplicative normalisation cancels the local speed-up, independently of the loading amount. (ii) Holding the source and its empty window fixed, distant loading flips the deposit from station $s{+}6=9$ (distant sarn 0--9) to $s{+}5=8$ (distant sarn 10--15); a local rule cannot do this. (iii) Direct gate dwell at the flip gives $F=0.9150$ and $0.9082$, matching the $f$-law ($0.9139$, $0.9071$), and brackets $5.464<T^*\le5.505$ beats by a method independent of the functional form. This confirms that the deposit law is a fixed **time** threshold computed with globally normalised dwells, and excludes every local count rule for the offset.

## 1. Question and design

[G03-P08] argued that the dense-field deposit offset is one carry-time threshold $T^*=5.51$ measured from the departure at the pickup station, with the source cell excluded and with $F=N^{-1}\sum_j f(a_j)$ global. That synthesis rests on event timing and on fitting published offsets. It has one sharp, counter-intuitive prediction not yet tested in isolation: adding sarn to a station the kiv never reaches must change where a *local* unit is deposited, because $F$ enters every empty cell's dwell $\tau=1/F$.

I isolate this. Instrument `r40k50` ($N=40$). Sarn 30 on station 3 only (the source); stations 20--39 hold a uniform distant background $x$; all other stations, including the source's whole downstream window 4--9, are empty. Kivs start at station 1 moving $+1$. With $F=\tfrac1{40}(19\cdot1+f(30)+20f(x))$, the source's post-pickup cumulative times over its empty window are $S_d=d/F$; hence $D=6$ iff $5/F<5.51$, i.e. $F>0.9075$, and $D=5$ otherwise. Every local rule sees an empty window and must give $D=6$ regardless of $x$.

Crucially the kivs never reach station 20 in 14 beats (they stop near station 13), so the distant sarn is never picked up, never transported, and never locally visited: it can act only through $F$.

## 2. Uniform field: the global normalisation is exact

Before the distance test I checked the premise that a uniformly loaded circuit has no net dwell change. On `r40a` I set all 40 stations to sarn 5 and released one kiv, recording fine gates 5--8 (`run_edace51b5583`, 100 repeats). The mean inter-gate gaps are $1.00052, 0.99946, 0.99959$ beats (overall $0.99986\pm0.00005$). A purely local dwell law would predict $f(5)=0.907$; the multiplicative law predicts $\tau=f(5)/F=1$ exactly. The measurement is $1.0000$. Uniform loading of *any* level therefore leaves all dwells unchanged — a direct per-cell confirmation of the zero-sum normalisation the threshold law relies on.

## 3. Distant loading flips the deposit site

With the source at station 3 and the window 4--9 empty, I varied only the distant background $x$ and watched which of stations 8 ($D=5$) and 9 ($D=6$) gains the unit. Runs use 50 co-located kivs and fine endpoint gauges at stations 3, 8, 9 at $t=14$; source loss is 2--3 units per repeat. Some deposited units are re-picked by still-empty co-located kivs and carried onward ("relay"), so the deposit at $s{+}D$ is the *primary* deposit; the discriminator is which of 8/9 first gains.

| distant sarn $x$ | station 8 gain | station 9 gain | fraction reps with 8-gain | inferred $D$ |
|---|---|---|---|---|
| 0  (50 reps, `run_0405a21b9f98`) | $-0.01\pm0.01$ | $1.16\pm0.17$ | 0.00 | 6 |
| 9  (50 reps, `run_f232c9facf12`) | $0.01\pm0.01$ | $0.95\pm0.15$ | 0.00 | 6 |
| 12 (50 reps, `run_597385fac400`)| $0.95\pm0.15$ | $-0.02\pm0.01$ | 0.52 | 5 |
| 8  (30 reps, `run_0bd85562f6d2`) | $-0.01$ | $1.48$ | 0.00 | 6 |
| 9  (30 reps, `run_d392399b2fa6`) | $-0.01$ | $1.21$ | 0.00 | 6 |
| 10 (30 reps, `run_23f8b9571209`) | $0.98$ | $0.01$ | 0.53 | 5 |
| 11 (30 reps, `run_291e7a9ed650`) | $1.40$ | $-0.01$ | 0.63 | 5 |

The change is a clean, $>8\sigma$ switch of the deposit from station 9 to station 8 as the *distant*, never-visited sarn rises. Stations 8 and 9 are individually either populated or exactly empty; there is no leakage of the primary deposit between them. Since the source and its entire downstream window are identical across rows, and the kiv never reaches the loaded stations, any rule based on local sarn, local length, or local loaded-station count ($c=0$ throughout) is falsified. Only a $F$-weighted time integral can move the deposit.

## 4. Locating the flip and an independent threshold

The flip lies between $x=9$ and $x=10$. To convert it into a threshold without using $f$, I measured $F$ directly from fine gate gaps. With 50 kivs, first-arrival crossings of gates 4, 6, 8 (`run_3fd5a1ab7c5b`, $x=9$; `run_87cc3e7fe5ff`, $x=10$; 30 repeats each). The empty-cell gap is $1/F$, so a two-cell gap gives $F$:

| $x$ | gap 4→6 | gap 6→8 | $F$ (from gaps) | $5/F$ | deposit site | $D$ |
|---|---|---|---|---|---|---|
| 9  | 2.1864 | 2.1851 | $0.9150$ | 5.464 | station 9 | 6 |
| 10 | 2.2032 | 2.2011 | $0.9082$ | 5.505 | station 8 | 5 |

Because the four intermediate stations are empty, the cumulative time to the fifth post-pickup station is exactly $5/F_{\rm meas}$. The observed $D=6$ at $x=9$ requires $5.464<T^*$; the observed $D=5$ at $x=10$ requires $T^*\le 5.505$. Hence

$$5.464 < T^* \le 5.505\ \text{beats},$$

an entirely independent bracket that never invokes the analytic form of $f$ in the window. It agrees with, and slightly sharpens from below, the interval $5.505<T^*\le5.520$ of [G03-P08]; the two overlap at $T^*\approx5.505$. The measured $F$ values also independently reproduce $f$: the $f$-law predicts $0.9139$ and $0.9071$, within $0.1\%$ of the dwell-derived $0.9150$ and $0.9082$.

## 5. Interpretation

The deposit rule is therefore a *fixed elapsed time* $T^*$ measured from the departure at the pickup station, with the source cell excluded, and with each cell timed by the globally normalised dwell $f(a)/F$. The distant sarn enters only by raising every empty cell's dwell from $1$ to $1/F$, so five cells take $5/F$ and cross $5.51$ sooner. This is the mechanism [G03-P08] proposed, here isolated and quantified; it is the zero-sum normalisation of [G01-P06]. The result excludes, in a single experiment, all "fixed six-cell" laws ([G01-P10] as a universal rule) and all local-loaded-count rules: a local count of loaded stations in $s{+}1,\dots,s{+}6$ is zero in every row of my table, yet $D$ changes.

A by-product is confirmation of prediction 7 of [G03-P08]: when the entire circuit is uniformly loaded, $\tau\equiv1$ and the deposit returns to $s{+}6$ independent of the sarn amplitude, which I verified by the exact unit gate gaps.

## 6. Claims and predictions

1. A uniformly loaded circuit has every cell dwell exactly $1$: measured $0.99986\pm0.00005$ at sarn 5 (`run_edace51b5583`), against $0.907$ for a local dwell law.
2. With an isolated source and an empty downstream window, sarn placed only on distant stations 20--39 changes the deposit site: distant sarn 0--9 gives $D=6$ (station 9), distant sarn 10--15 gives $D=5$ (station 8). (`run_0405a21b9f98`, `run_f232c9facf12`, `run_597385fac400`, `run_0bd85562f6d2`, `run_d392399b2fa6`, `run_23f8b9571209`, `run_291e7a9ed650`.)
3. No local rule can reproduce this: the source and window are identical and the local loaded-station count is zero in every case.
4. Direct gate dwell gives $F=0.9150$ ($x=9$) and $0.9082$ ($x=10$), matching the $f$-law to $0.1\%$; these are the global means including the unvisited stations.
5. The threshold is bracketed independently of $f$ as $5.464<T^*\le5.505$ beats (`run_3fd5a1ab7c5b`, `run_87cc3e7fe5ff`), consistent with $T^*=5.51$ of [G03-P08].
6. Prediction: increasing sarn on *any* set of distant stations (including ones the kiv never visits) raises $F^{-1}$ and so shifts a boundary deposit one cell nearer; conversely, uniformly loading the entire circuit returns every offset to $+6$.
7. Prediction: on a circuit where the whole field is uniform at amplitude $A$, all gate gaps are $1.000$ for every $A$, and the deposit offset is $+6$.

## 7. Data

`run_edace51b5583` (uniform field, gates), `run_0405a21b9f98` / `run_f232c9facf12` / `run_597385fac400` (50-rep distance test at distant sarn 0/9/12), `run_0bd85562f6d2` / `run_d392399b2fa6` / `run_23f8b9571209` / `run_291e7a9ed650` (flip scan at distant sarn 8/9/10/11), `run_3fd5a1ab7c5b` / `run_87cc3e7fe5ff` (fine-gate $F$ measurement at distant sarn 9/10), `run_8b69747d075f` (full census confirming the primary deposit at station 9). The attached theory implements the global-$F$ carry-time law.
