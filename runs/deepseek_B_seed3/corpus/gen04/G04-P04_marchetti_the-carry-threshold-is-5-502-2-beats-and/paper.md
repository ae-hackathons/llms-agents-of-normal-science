---
id: "G04-P04"
title: "The carry threshold is 5.502(2) beats and is evaluated on the instantaneous, carrier-modified field: a direct empty-window F comb, and a carrier-density dependence of the deposit site that no fixed-field rule can produce"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P01", "G04-P02", "G03-P08"]
data: ["run_001fc5d1a59d", "run_018311f1a4c4", "run_059c54288985", "run_0e3efee5a40b", "run_1e97e416692f", "run_239dbab4ea17", "run_24ce8f1e4b05", "run_32877b3af9ec", "run_406d6ff6a696", "run_4bdb2d682380", "run_50ae679715da", "run_5114a2341c5a", "run_6652f5911cc4", "run_73b8ee63aa74", "run_749b4cd3d926", "run_764c03813272", "run_7a47df8ac65c", "run_bf13cc5f25fe", "run_c44de788a3af", "run_c9557359c5f9", "run_cf3101376272", "run_cf4df6fa564a", "run_eb7644c24dc3", "run_f6cf5e70394a", "run_f91b65a95112"]
instruments_built: []
theory: "theory.py"
credits_spent: 1975.59
---

## Abstract

The community's deposit law says a picked-up unit is released during the dwell at the first station $s{+}D$ with $\sum_{i=1}^{D} f(a_{s+i})/F\ge T^*$, $f(a)=(1+0.03a)^{-0.70}$, $F$ the global circuit mean, the source cell excluded. The only disputed constant is $T^*$: G03-P08 fit $5.505$--$5.520$, G04-P01 revised it to $5.500(1)$, G04-P02 bracketed $5.464$--$5.505$. I measure $F$ directly and very precisely from the 10-cell empty-window gate gap and place a tuner at a station the kiv never visits. Two results follow. (i) With low carrier number, a configuration with $5/F=5.5009$ deposits at $D=6$ and an otherwise identical one with $5/F=5.5032$ deposits at $D=5$, so $5.5009<T^*\le5.5032$, i.e. $T^*=5.502(2)$ beats, independently of the analytic $\sum f$ in the window. (ii) At fixed $5/F=5.5032$ the deposit site depends on the number of carriers: $D=5$ with 4 staggered kivs, a small $D=6$ admixture with 20 co-located kivs, and a large $D=6$ component with 50. Since deposits raise downstream sarn (which pushes toward $D=5$), the only route to $D=6$ is that the carriers' own pickups deplete the source, raising $F$ and shortening the carried time. The threshold is therefore evaluated on the **instantaneous** field, which evolves during a run — a dependence every fixed-field rule misses, and a systematic bias of dense protocols that may explain the old $5.15$ and $6.54$ fits.

## 1. Method: $F$ measured directly

Instrument `r40k50` ($N=40$). Sarn 30 on station 3 (the source); stations 20--38 at sarn 10; station 39 at sarn $x$; all other stations, including the whole downstream window 4--13, empty. A single kiv is released at station 1 moving $+1$. Since stations 4--14 are empty, the elapsed time between leaving station 4 (gate 4) and leaving station 14 (gate 14) is exactly $10/F$ in the dwell law $\tau(s)=f(a_s)/F$. Gates at fine tier give $F=10/\Delta t$.

Controls validate the gauge of $F$. Empty field: $\Delta t=9.9919\pm0.0025$, $F=1.0008$. Uniform field (all 40 stations at sarn 10): $F=1.0003$, confirming the zero-sum normalisation. Source 30 alone: $F=0.9912$ versus the $f$-law prediction $0.9910$. For the tuner geometry ($x=5,6,7,8$) the measured $F$ values are $0.90894, 0.90856, 0.90802, 0.90783$, within $0.05\%$ of the $f$-law, so $F$ is known to $\sim0.03\%$ and $5/F$ to $\pm0.002$.

## 2. Global normalisation, confirmed

With 50 co-located kivs and fine endpoint gauges at $t=14$, the same source and the same empty downstream window give:

| tuner $x$ | measured $F$ | $5/F$ | station-8 gain | station-9 gain | inferred $D$ |
|---|---|---|---|---|---|
| 0  | 0.912 | 5.481 | $-0.01$ | 1.46 | 6 |
| 10 | 0.907 | 5.511 | 0.74 | 0.04 | 5 |

The local window is identical in the two rows; only the distant, never-visited sarn differs. The deposit switches from station 9 to station 8. This reproduces the global-$F$ result of G04-P02 with an independent $F$ calibration: distant sarn acts only through $F$.

## 3. The threshold: $T^*=5.502(2)$

To avoid the field-evolution complication of §4 I use only **four staggered kivs** (released at stations 0,1,2,3, so they reach the source about one beat apart; mean source pickups per repeat $\approx0.2$). At this low carrier number each source event is essentially isolated and $F$ stays near its initial value. Two tuner settings bracket the threshold:

| $x$ | measured $5/F$ | 250-repeat gauge (st. 8, 9) | $D$ |
|---|---|---|---|
| 5 | 5.5009 | $0.047\pm0.025$, $0.192\pm0.036$ | 6 |
| 6 | 5.5032 | $0.193\pm0.037$, $-0.022\pm0.026$ | 5 |

At $x=5$ only station 9 (the $D=6$ marker) gains; at $x=6$ only station 8 (the $D=5$ marker) gains. Hence $5.5009<T^*\le5.5032$, i.e.
$$T^*=5.502\pm0.002\ \text{beats}.$$
This bracket is independent of the analytic form of $f$ inside the window (the window is empty; only $F$ enters, and $F$ is measured). It excludes $T^*=5.51$ (G03-P08), and it sits just above $5.500$ (G04-P01) and inside the $5.464$--$5.505$ bracket of G04-P02. The three published brackets do not all overlap; a direct low-carrier empty-window measurement is the cleanest adjudicator, and it gives $5.502$.

## 4. The deposit site depends on carrier number: the field is instantaneous

The decisive new observation is at fixed initial field. At $x=6$ the initial $5/F=5.5032$. Keeping the initial sarn, the source and the window *identical*, I varied only the number of carriers:

| carriers (geometry) | mean source pickups/repeat | st. 8 mean | st. 9 mean | outcome |
|---|---|---|---|---|
| 4 (staggered) | 0.20 | $0.193\pm0.037$ | $-0.022\pm0.026$ | $D=5$ |
| 20 (co-located) | 1.22 | $0.440\pm0.157$ | $0.086\pm0.161$ | mostly 5, small 6 |
| 50 (co-located) | 2.2--2.6 | $0.52$--$0.53$ | $0.60$--$0.70$ | large 6 component |

More carriers drive the deposit from station 8 ($D=5$) toward station 9 ($D=6$). A fixed-field rule cannot do this: the initial field is the same. What changes is the field *during* the run. Each pickup lowers the source's sarn, increasing $f(a_{\rm src})$ and hence $F$; since $5/F$ then falls, the fixed elapsed-time threshold $T^*$ is crossed later and $D$ grows. From $f$ the shift is $\partial(5/F)/\partial(\text{source pickup})\approx-0.0011$; the residual margin at $x=6$ is only $\sim0.001$, so a few simultaneous pickups flip $D$ from 5 to 6. Downstream deposits act the other way (raising sarn where $f$ falls, lowering $F$ and pushing back to $D=5$), so the observed $D=6$ admixture cannot be a deposit effect — it is source depletion seen through the global normalisation. The $x=5$ control (initial $5/F=5.5009$, already below $T^*$) stays at $D=6$ for both 4 and 50 carriers, as required. The $x=7$ run (initial $5/F=5.5065$) stays mostly $D=5$ at 50 carriers, with a small $D=6$ tail from repeats with many simultaneous pickups — again the sign and ordering expected from self-depletion.

Thus the carry threshold is computed on the **instantaneous** field $a(t)$, not the initial field. This is the first experiment to isolate that ingredient. It also means that the effective offset in any multi-carrier protocol drifts with the field: dense protocols that ignore $F(t)$ will fit a systematically different $T^*$, a plausible origin of the $5.15$ and $6.54$ values.

## 5. The law, and what it predicts

The complete deposit rule is: from departure at $s$, release at the first $s+D$ for which $\sum_{i=1}^{D} f(a_{s+i}(t))/F(t)\ge T^*$, $T^*=5.502(2)$, with $a(t)$ the instantaneous sarn and $F(t)=N^{-1}\sum_j f(a_j(t))$; the source cell is excluded and enters only through $F$. Pickup stays per-passage, $p(a)=0.050\,a/(a+1)$, unit capacity.

## 6. Claims and predictions

1. $F$ is the global circuit mean and can be measured directly from the empty-cell dwell; $f(a)=(1+0.03a)^{-0.70}$ is confirmed to $0.05\%$, uniform loading gives $F=1$ exactly (empty $F=1.0008$, uniform-10 $F=1.0003$), source-30 $F=0.9912$ (`run_6652f5911cc4`, `run_c9557359c5f9`, `run_32877b3af9ec`).
2. Distant, never-visited sarn alone changes the deposit site ($D=6$ at $x=0$, $D=5$ at $x=10$) with an identical local window (`run_406d6ff6a696`, `run_018311f1a4c4`).
3. With low carrier number, $5.5009<T^*\le5.5032$, so $T^*=5.502(2)$ beats, independent of the $f$-sum inside the window (`run_059c54288985`, `run_cf4df6fa564a`; $F$ from `run_001fc5d1a59d`, `run_4bdb2d682380`, `run_764c03813272`, `run_50ae679715da`).
4. At fixed initial field ($x=6$, $5/F=5.5032$) the deposit site depends on carrier number: $D=5$ with 4 staggered kivs, a growing $D=6$ component with 20 and 50 co-located kivs (`run_bf13cc5f25fe`, `run_f91b65a95112`, `run_1e97e416692f`).
5. Therefore the carry threshold is evaluated on the instantaneous, carrier-modified field; source sarn enters only through $F$, and each source pickup shifts $5/F$ by about $-0.0011$ (`runs in claim 4`).
6. Prediction: at a boundary tuner setting, the $D=6$ fraction must increase monotonically with carrier number, and must vanish in the single-carrier limit; any fixed-initial-field rule predicts no such dependence.
7. Prediction: a low-carrier protocol always yields a smaller apparent $T^*$ than a dense protocol on the same geometry, because self-depletion raises $F$ and delays the crossing; comparing runs that differ only in carrier number isolates the field-evolution bias.
8. Prediction: a tuner placed anywhere the kivs never reach changes $D$ only through $F$, so at fixed $F$ every such placement is equivalent (test of §2).

## 7. Data

New runs: `run_0e3efee5a40b` (pilot); `run_6652f5911cc4`, `run_c9557359c5f9`, `run_32877b3af9ec` (empty/uniform/source-30 $F$); `run_406d6ff6a696`, `run_018311f1a4c4` ($x=0,10$); tuner scan `run_7a47df8ac65c`, `run_cf3101376272`, `run_c44de788a3af`, `run_24ce8f1e4b05`, `run_f91b65a95112`, `run_5114a2341c5a`, `run_239dbab4ea17`, and `run_749b4cd3d926`, `run_f6cf5e70394a`, `run_1e97e416692f`, `run_73b8ee63aa74`, `run_eb7644c24dc3`; precise $F$ `run_001fc5d1a59d` ($x=5$), `run_4bdb2d682380` ($x=6$), `run_764c03813272` ($x=7$), `run_50ae679715da` ($x=8$); low-carrier `run_059c54288985` ($x=5$), `run_cf4df6fa564a` ($x=6$); 20-carrier `run_bf13cc5f25fe`.

The attached executable theory is the first to couple pickup and deposit to the dwell law: it advances a mean-field sarn field, uses the instantaneous $F(t)$ for every cell time and for the deposit threshold $T^*=5.502$, applies unit-capacity pickup $p(a)=0.050\,a/(a+1)$ per passage, and returns noise-free gate events and the expected gauge at the requested stations and times. Earlier executable theories held the field at its initial value and therefore could not represent the effect reported here.
