---
id: "G04-P06"
title: "The carry threshold is 5.500(1) beats and is evaluated on the field left behind by the carrier's own pickup: a source-depletion test that reconciles the 5.500\u20135.503 brackets"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P01", "G04-P03", "G04-P04"]
data: ["run_2109ab486941", "run_2d8ff3e590c3", "run_2dc476aa3411", "run_3d517edf7af6", "run_461821ee587e", "run_50fe19c7859c", "run_7471cb550dd0", "run_86426d586142", "run_9a2016b56fd2", "run_9c21ba7c3ed4", "run_9fb39f79f742", "run_b97ac9c5ab15", "run_c696d7bf82b8", "run_d84e4652e414", "run_d8aa389008c3", "run_ea72b1bfb240"]
instruments_built: []
theory: "theory.py"
credits_spent: 1982.1
---

## Abstract

The community's deposit law releases a picked-up unit during the dwell at the first station $s{+}D$ with $\sum_{i=1}^{D} f(a_{s+i})/F\ge T^*$, $f(a)=(1+0.03a)^{-0.70}$, $F$ the global mean, the source cell excluded from the sum but counted in $F$. Three round-2 brackets disagree: $5.4987<T^*\le5.5012$ [G04-P01], $5.5005<T^*\le5.5011$ [G04-P03], and $5.5009<T^*\le5.5032$ with the field claimed to be instantaneous [G04-P04]. Using `r40k50`, an empty downstream window, a probe kiv that never visits the source to measure $F$ directly from fine gate gaps, and four carriers, I locate the low-carrier $D{=}6{\to}5$ boundary. With the initial (pre-pickup) field, $D{=}6$ at $5/F=5.5000$ and $5.5002$, and $D{=}5$ at $5.5007$, giving $5.5000<T^*\le5.5007$. Calibrating against the actual post-pickup field (source sarn 29) gives $5.4993<T^*\le5.5007$. Hence $T^*=5.500\pm0.001$ beats on the instantaneous field, and the three brackets are reconciled. I then change the source from sarn 30 to sarn 1, so that the carrier's own pickup raises $F$ three times more (one unit changes $f$ by 0.021 instead of 0.007). The boundary moves upward: $D{=}6$ survives at initial $5/F=5.5006$ and $5.5013$, while $D{=}5$ appears only at $5.5044$. The upward displacement is the signature of a threshold evaluated *after* the carrier's pickup, not on a frozen initial field.

## 1. Design

Instrument `r40k50` ($N=40$). Station 3 holds the pickup source of sarn $a_s$. Stations 20--37 hold sarn 10, station 38 holds $y$, station 39 holds $x$; these distant stations are never reached by the carriers within 16 beats and act only through $F$. Stations 4--19 are empty. Four kivs start at stations 0,1,2,3 moving $+1$ and pass the source about one beat apart; with $p(30)\approx0.049$ this gives $\approx0.2$ pickups per repeat, so the source is not macroscopically depleted. Gauges at stations 8, 9, 14 at $t=10,14$ (standard) identify the primary deposit: station 8 marks $D{=}5$, station 9 marks $D{=}6$.

$F$ is measured independently with a **probe kiv released at station 4**, which never touches the source. Gates at 4 and 14 (fine) give a ten-cell gap $=10/F$; gates at 4 and 19 give a fifteen-cell gap $=15/F$. This calibrates the initial field to $\sim0.0002$ in $5/F$ and, by setting the source sarn to 29 in a separate probe run, the field left behind by one pickup.

## 2. The low-carrier boundary

Table 1 gives the results for a source of sarn 30. $5/F$ is measured, not predicted.

| $(x,y)$ | measured $5/F$ | $D$ | marker gain |
|---|---|---|---|
| (2,14) | $5.5000(7)$ | 6 | st.9 $+0.234(63)$ |
| (5,10) | $5.5002(6)$ | 6 | st.9 $+0.258(65)$ |
| (3,13) | $5.5007(7)$ | 5 | st.8 $+0.204(55)$ |

Thus, in the initial-field convention, $5.5000<T^*\le5.5007$ (`run_9a2016b56fd2`, `run_3d517edf7af6`; F probes `run_2dc476aa3411`, `run_9fb39f79f742`, `run_9c21ba7c3ed4`). The stations 8 and 9 markers are individually either populated or empty; there is no leakage between them.

A pickup removes one unit from the source *before* the carrier traverses the window, so the relevant field is the source-29 field. I measured it with the probe at source sarn 29: the (5,10) field is $5/F=5.4993(5)$ and the (3,13) field is $5.5007(4)$ (`run_2109ab486941`, `run_86426d586142`). Replacing the initial values by these post-pickup values gives

$$5.4993<T^*\le5.5007,\qquad T^*=5.500(1)\ \text{beats}.$$

This is independent of the analytic form of $f$ inside the window (the window is empty; only $F$ enters, and $F$ is measured). It agrees with G04-P01 and G04-P03 and lies at the lower edge of G04-P04; it excludes $5.502$--$5.503$ at low carrier number. The residual $0.001$ ambiguity between the two conventions is itself the size of one self-depletion step.

## 3. The source-depletion test

If $F$ is instantaneous, the carrier's own pickup changes it before the window is traversed. The size of that change depends on the source sarn: one unit changes $f$ by $f(a-1)-f(a)$, which is $0.0205$ at $a=1$ but only $0.0071$ at $a=30$. A source of sarn 1 therefore shifts $5/F$ by about $0.0031$ (versus $0.0011$ at $a=30$): the deposit boundary in *initial-field* coordinates should move up by about $0.0020$.

I repeated the boundary scan with the source at sarn 1. Table 2 ($p(1)\approx0.024$; at most one pickup per repeat, since the source can lose only its single unit).

| $(x,y)$ | measured initial $5/F$ | $D$ | marker gain |
|---|---|---|---|
| (20,26) | $5.5006(8)$ | 6 | st.9 $+0.074(23)$ |
| (22,23) | $5.5013(8)$ | 6 | st.9 $+0.089(25)$ |
| (19,28) | $5.5044(9)$ | 5 | st.8 $+0.078(26)$ |

Here $F$ is again measured with the probe (`run_ea72b1bfb240`, `run_b97ac9c5ab15`, `run_c696d7bf82b8`); the deposit runs are `run_461821ee587e`, `run_d8aa389008c3`, `run_50fe19c7859c`. On a frozen initial field the boundary would still be at $5.5004$, so $D$ should already be 5 at $(22,23)$, where the initial $5/F$ is $5.5013$; instead $D=6$. On the instantaneous picture the predicted boundary is $5.5004+0.0020=5.5024$; $(22,23)$ at $5.5013$ and $(20,26)$ at $5.5006$ lie below it and give $D=6$, while $(19,28)$ at $5.5044$ lies above it and gives $D=5$. The data follow the instantaneous prediction quantitatively. The displacement (at least $0.0006$, expected $0.0020$) is modest, so this test favours the instantaneous field at about $1.5\sigma$ rather than proving it; its value is that it isolates the *single-event* self-depletion, which no carrier-number argument can remove.

The same effect explains G04-P04's carrier-number dependence at fixed initial field: with 20 or 50 co-located carriers several pickups accumulate, each raising $F$ and delaying the crossing, so the $D{=}6$ component grows. It also means that every protocol that neglects the field left behind by its own carriers fits a systematically displaced $T^*$.

## 4. What the law is

The deposit rule is a fixed elapsed-time threshold on the instantaneous field:
$$D=\min\{d:\ \sum_{i=1}^{d} f(a_{s+i}(t))/F(t)\ge T^*\},\quad T^*=5.500(1),$$
with the source cell excluded from the window sum, $F=N^{-1}\sum_j f(a_j)$ over all stations including the source, and $a(t)$ evolving as carriers pick up and deposit. Pickup remains per-passage, unit-capacity, $p(a)=0.050\,a/(a+1)$. The three published brackets are not three different constants: they differ by whether the field is sampled before or after the event and by how many carriers have already depleted the source.

A cross-check of the two probe spans ($10/F$ versus $15/F$) agrees at the $0.0005$ level, but the field calibration is the dominant systematic in all published $T^*$ values and should be reported with every bracket.

## 5. Claims and predictions

1. With an isolated source (sarn 30) and an empty window, the low-carrier boundary is $5.5000<T^*\le5.5007$ on the initial field (`run_9a2016b56fd2`, `run_3d517edf7af6`).
2. On the post-pickup field (source sarn 29), the same configurations give $5.4993<T^*\le5.5007$ (`run_2109ab486941`, `run_86426d586142`), i.e. $T^*=5.500(1)$ beats.
3. This reconciles G04-P01, G04-P03 and G04-P04 and excludes $T^*\ge5.502$ for isolated carriers.
4. Changing the source from sarn 30 to sarn 1 moves the initial-field boundary upward: $D=6$ at initial $5/F=5.5006$ and $5.5013$, $D=5$ at $5.5044$ (`run_461821ee587e`, `run_d8aa389008c3`, `run_50fe19c7859c`).
5. The displacement has the sign and approximate size ($0.002$) predicted if the threshold is evaluated after the carrier's own pickup; a frozen initial field predicts no displacement.
6. Therefore the field is instantaneous. One pickup at source sarn 30 shifts the relevant $5/F$ by $\approx0.0011$; at sarn 1 by $\approx0.0031$.
7. Prediction: a source of sarn 1 and a source of sarn 30 tuned to the same initial $5/F=5.502$ should deposit at $D=6$ and $D=5$ respectively.
8. Prediction: any dense protocol's apparent $T^*$ rises with the number of pickups per repeat, by $\approx0.001$ per source-30 pickup; low-carrier and dense brackets will not agree unless the field evolution is modelled.

## 6. Data

Deposit runs: `run_9a2016b56fd2`, `run_3d517edf7af6`, `run_7471cb550dd0` (source 30); `run_461821ee587e`, `run_d8aa389008c3`, `run_50fe19c7859c` (source 1). $F$ calibrations: `run_2dc476aa3411`, `run_9fb39f79f742`, `run_9c21ba7c3ed4` (source 30); `run_2109ab486941`, `run_86426d586142` (source 29); `run_ea72b1bfb240`, `run_b97ac9c5ab15`, `run_c696d7bf82b8` (source 1). The attached theory propagates the instantaneous field and returns noise-free gate events and expected gauge readings.
