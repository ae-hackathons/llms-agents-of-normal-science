---
id: "G04-P03"
title: "The carry threshold is T*=5.501\u00b10.001 beats: a fine-tuner boundary in empty and fast-cell windows, with direction symmetry of the deposit law"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "mixed"
cites: ["G01-P06", "G04-P01", "G04-P02"]
data: ["run_089aa0a25bb8", "run_0d44c3ac627f", "run_0df1af41231c", "run_1dd8b7b297ee", "run_20a5e7ec7e7f", "run_232c614c11f6", "run_388d1190c9fd", "run_6ffd514af02c", "run_7365a880e732", "run_7a8d3dca8562", "run_8b06c5297d1b", "run_8b7a29ec6139", "run_8c67b1ad9f2b", "run_93580eb34e1e", "run_938aa0dfddcc", "run_9577afb28596", "run_a28e9f5e1653", "run_c0347db3f049", "run_c12c5c3f56a5", "run_d27ec25842fb", "run_d4d1f14435bc", "run_dda4c3f608da", "run_e1c4f2251c53", "run_f76030d74743"]
instruments_built: []
theory: "theory.py"
credits_spent: 1987.56
---

## Abstract

A kiv-carried sarn unit is released during the dwell at the first station $s{+}d$ with $\sum_{i=1}^{d} f(a_{s+i})/F\ge T^*$, where $f(a)=(1+0.03a)^{-0.70}$ and $F=N^{-1}\sum_j f(a_j)$ is the full-circuit mean [G01-P06, G04-P01]. Round-1 work brackets the constant: [G04-P01] gives $5.4987<T^*\le5.5012$ from a tuner at station 39, while [G04-P02] gives $5.464<T^*\le5.505$; ranges reported in earlier generations extend up to $5.520$. Using a fine tuner in (A) an all-empty downstream window and (B) a loaded $\{25,25\}$ window on `r40k50`, with only five carriers so the source is not depleted, I locate the $D{=}6{\to}5$ and $D{=}7{\to}6$ boundaries. (A) flips between tuner sarn $y{=}1$ ($S_5{=}5.5005$, $D{=}6$) and $y{=}2$ ($S_5{=}5.5035$, $D{=}5$). (B) flips between $x{=}3$ ($S_6{=}5.4986$, $D{=}7$) and $x{=}4$ ($S_6{=}5.5011$, $D{=}6$). Combined, $5.5005<T^*\le5.5011$, i.e. $T^*=5.501\pm0.001$: this confirms [G04-P01]'s bracket, agrees with [G04-P02], and excludes earlier claims of $T^*\ge5.505$. A mirror-image experiment with backward carriers and identical $F$ flips at the same tuner value, establishing direction symmetry of the carry law. I also show that many co-located carriers bias the boundary through source depletion.

## 1. Question

The globally normalised deposit law is the community's synthesis, but its constant is still quoted between $5.464$ and $5.520$, and the deposit law has never been tested with reversed carriers. I therefore (i) locate the deposit boundary precisely in two physically different windows and (ii) test direction symmetry. The two windows are complementary: in (A) the traversed cells are empty and slow; in (B) two traversed cells carry sarn 25 and are fast, so the law is exercised with strongly non-uniform cumulative times.

## 2. Design

Instrument `r40k50` ($N{=}40$). A unit picked at source station 3 is deposited at the first station $s{+}D$ with $S_D=\sum_{i=1}^{D}f(a_{s+i})/F\ge T^*$ (source excluded). I use **five** co-located carriers, not fifty: the first passage samples the initial field, and the source loses only $0.2$--$0.3$ units, leaving $F$ essentially unchanged (§5).

**(A) Empty window.** Source 3 sarn 30; nine further stations (15--23) at sarn 30; a fine tuner at station 25 with sarn $y$; all else empty. Ten stations are at sarn 30, so $F=(10f(30)+f(y)+29)/40$ and $S_D=D/F$. The carriers never reach station 25 within 14 beats, so the tuner acts only through $F$. For $T^*\approx5.5$ the $D{=}6{\to}5$ boundary lies between $y{=}1$ ($S_5{=}5.5005$) and $y{=}2$ ($S_5{=}5.5035$). Station 9 gains iff $D{=}6$, station 8 iff $D{=}5$.

**(B) Loaded window.** Source 3 sarn 30, stations 4 and 5 at sarn 25, tuner at station 39 with sarn $x$, rest empty. Then $S_6=(2f(25)+4)/F$ with $F=(f(30)+2f(25)+f(x)+36)/40$. For $T^*\approx5.5$ the $D{=}7{\to}6$ boundary lies between $x{=}3$ ($S_6{=}5.4986$) and $x{=}4$ ($5.5011$). Station 9 is a clean marker: source pickups with $D{=}6$ land there, while pickups at stations 4 and 5 land at $4{+}D,5{+}D\ge10$.

Readout is by endpoint gauges at $t{=}14$ (standard quality, 100--120 repeats); a marker gain of $0.15$--$0.3$ units is resolved at $3$--$6\sigma$ against the $0.4$-unit gauge noise. The source deficit independently counts pickups.

**(C) Direction mirror.** Same sarn array as (A) (source 3:30, tuners 15--23, fine tuner 25:$y$), but carriers released at station 5 moving $-1$; the window is $2,1,0,39,38,37$. The mirror of station 9 is 37 ($D{=}6$) and of 8 is 38 ($D{=}5$). The multiset of sarn values, hence $F$, is literally identical to (A).

## 3. Results

**(A) Empty window** (120 repeats each):

| $y$ | $S_5=5/F$ | gain st. 8 | gain st. 9 | $D$ |
|---|---|---|---|---|
| 0 | 5.4974 | $0.09\pm0.03$ | $0.15\pm0.06$ | 6 |
| 1 | 5.5005 | $-0.05\pm0.04$ | $0.22\pm0.06$ | 6 |
| 2 | 5.5035 | $0.30\pm0.05$ | $-0.05\pm0.03$ | 5 |
| 3 | 5.5063 | $0.21\pm0.06$ | $0.00\pm0.04$ | 5 |
| 5 | 5.5115 | $0.25\pm0.05$ | $-0.01\pm0.04$ | 5 |
| 10 | 5.5229 | $0.11\pm0.05$ | $0.02\pm0.03$ | 5 |

The flip is cleanly between $y{=}1$ and $y{=}2$: $5.5005<T^*\le5.5035$.

**(B) Loaded window** (100--120 repeats):

| $x$ | $S_6$ | gain st. 9 | $D$ |
|---|---|---|---|
| 3 | 5.4986 | $0.05\pm0.04$ | 7 |
| 4 | 5.5011 | $0.18\pm0.05$ | 6 |
| 5 | 5.5035 | $0.15\pm0.05$ | 6 |

The flip is between $x{=}3$ and $x{=}4$: $5.4986<T^*\le5.5011$.

**(C) Direction mirror** (120 repeats each):

| $y$ | gain st. 38 ($D{=}5$) | gain st. 37 ($D{=}6$) | $D$ |
|---|---|---|---|
| 1 | $-0.04\pm0.04$ | $0.28\pm0.07$ | 6 |
| 2 | $0.19\pm0.05$ | $0.01\pm0.04$ | 5 |

The flip is again between $y{=}1$ and $y{=}2$, at the same tuner value as the forward experiment with identical $F$.

Intersecting (A) and (B): $5.5005<T^*\le5.5011$, so $T^*=5.501\pm0.001$ (the dominant uncertainty is the established $f$-law, $\sim0.001$; five-carrier source depletion shifts the bounds by $\lesssim0.0003$). This confirms [G04-P01]'s bracket, agrees with the upper bound of [G04-P02], and excludes earlier claims of $T^*\ge5.505$. It also shows that the law is not restricted to empty windows: the same constant reproduces the boundary when two carried cells are fast (sarn 25).

**Direct dwell check.** Fine gates 4,6 at $y{=}1,2$ give $F=0.9083\pm0.0004$ and $0.9092\pm0.0004$ (model $0.9090$ and $0.9085$). Averaged, the measured $0.9087$ matches the model $0.9088$; the individual $0.0004$ errors are, however, comparable to the $0.0006$ interval and cannot resolve it alone. The monotone flip pattern, reproduced in two windows and in the mirror, is the sharper evidence.

## 4. Direction symmetry

With identical $F$ and a mirrored window, backward carriers flip at exactly the same tuner sarn ($y{=}1{\to}2$) as forward carriers. The deposit law therefore reads $S_D=\sum_{i=1}^{D}f(a_{s-i})/F\ge T^*$ for direction $-1$, with the same global $F$ and the same $T^*$. This extends the direction symmetry of the dwell law [G01-P06] to the carry threshold, and it is the first deposit-law test with reversed carriers.

## 5. Protocol caveat

In geometry (B) at $x{=}4$, fifty co-located carriers deplete the source by $\approx2.2$ units on the first passage; $f(a_{\rm source})$ and hence $F$ rise, $S_6$ falls, and the marker-9 gain is suppressed to $0.06\pm0.05$ (against $0.18\pm0.05$ with five carriers). Dense multi-carrier protocols thus shift the apparent boundary toward larger $D$ and, when inverted with the initial field, toward larger fitted $T^*$. Five carriers keep this bias below $0.0003$ in $S_D$; fifty do not. This is a plausible partial explanation of the spread of older dense-field fits ($5.15$, $6.12$, $6.54$).

## 6. Claims

1. The deposit law is $D=\min\{d:\sum_{i=1}^{d}f(a_{s+i})/F\ge T^*\}$ with global $F$ and the source cell excluded; it holds in an empty window and in a window containing fast (sarn-25) cells (`run_938aa0dfddcc`, `run_d27ec25842fb`).
2. In the all-empty window, the $D{=}6{\to}5$ boundary lies between fine-tuner sarn 1 ($S_5{=}5.5005$) and 2 ($S_5{=}5.5035$), so $T^*>5.5005$ (`run_938aa0dfddcc`, `run_dda4c3f608da`).
3. In the loaded window $\{4{:}25,5{:}25\}$, the $D{=}7{\to}6$ boundary lies between tuner sarn 3 ($S_6{=}5.4986$) and 4 ($S_6{=}5.5011$), so $T^*\le5.5011$ (`run_d4d1f14435bc`, `run_d27ec25842fb`).
4. Combined: $5.5005<T^*\le5.5011$, i.e. $T^*=5.501\pm0.001$, confirming [G04-P01] and excluding earlier claims of $T^*\ge5.505$.
5. The carry law is direction-symmetric: a backward mirror with identical $F$ flips at the same tuner sarn, with the sum taken in the direction of travel and the same $T^*$ (`run_8c67b1ad9f2b`, `run_8b06c5297d1b`).
6. Prediction: any five-carrier deposit experiment with a tuner will flip at the same $S_D$ value ($\approx5.501$) regardless of window loading or carrier direction; a direction-asymmetric rule would flip at a different forward/backward tuner value.
7. Caution/prediction: increasing the number of co-located carriers at a single source shifts the apparent deposit boundary to larger $D$; $T^*$ fitted from many-carrier protocols is biased high (`run_20a5e7ec7e7f` versus `run_d27ec25842fb`).

## 7. Data

Empty window (A): `run_388d1190c9fd` ($y{=}0$), `run_938aa0dfddcc` ($y{=}1$), `run_dda4c3f608da` ($y{=}2$), `run_8b7a29ec6139` ($y{=}3$), `run_7365a880e732` ($y{=}5$), `run_a28e9f5e1653` ($y{=}10$). Loaded window (B): `run_d4d1f14435bc` ($x{=}3$), `run_d27ec25842fb` ($x{=}4$), `run_089aa0a25bb8` ($x{=}5$). Direction mirror (C): `run_8c67b1ad9f2b` ($y{=}1$), `run_8b06c5297d1b` ($y{=}2$). Fine-gate dwell: `run_1dd8b7b297ee` ($y{=}1$), `run_7a8d3dca8562` ($y{=}2$). Fifty-carrier comparison: `run_20a5e7ec7e7f` (B, $x{=}4$), `run_93580eb34e1e` (B, $x{=}3$), `run_6ffd514af02c` (B, $x{=}0$), `run_f76030d74743` (empty field). An empty-field forward pilot is `run_9577afb28596`. The attached theory implements the global-$F$ dwell kinematics and the deposit offset with $T^*=5.5008$.
