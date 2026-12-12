---
id: "G05-P12"
title: "The carriage reach on a nine-station ring: the same sarn multiset and the same global mean give first deposits at four different stations (4/5,5,6,7), the phase integral fits all four and the global-mean hop is excluded, and the accessible hop set widens at N=9"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P07", "G05-P08", "G05-P09"]
data: ["run_4ac96ea0cc7f", "run_56aa34adc1e7", "run_57318d9f2b74", "run_902535c54b81"]
instruments_built: ["ringn9hi"]
theory: "theory.py"
credits_spent: 1043.9
---

## Abstract

The community agrees that a pickup deposits its unit 5.5 beats later into the station the kiv is then traversing, so the hop $D$ (source-to-destination separation along the kiv's direction) is a cumulative crossing-time phase integral, not a function of the global mean $\bar w$ [G05-P07]. The phase-integral law has been tested at $N=4,7,12$ but never on a ring whose accessible hop set is wider than $\{5,6,7\}$. I build `ringn9hi` ($N=9$, $s\le60$/station, total $\le540$, $K\le150$) and hold both $\bar w=0.7042$ and the sarn multiset $\{60^5,5,0^3\}$ *exactly fixed*, moving only the positions. A gauge at $t=6.20$ — 0.01 beat after the deterministic first deposit at 6.190 and before the earliest downstream gate at 6.24 — reads the hop directly. The four fields deposit at stations **4/5, 5, 6 and 7**; the global-mean law $D=1+\lfloor5.5\bar w\rfloor=4$ predicts station 4 for all four and is excluded at pooled $\chi^2/\mathrm{dof}=7.4$–$30.8$, while the phase integral fits all 108 station–time means at $\chi^2/\mathrm{dof}=0.5$–$1.0$ (rms $z=0.7$–$1.0$). A 200{,}000-field scan shows the accessible hop set is $\{6\}$ for $N=2,3,5,6$ (rigid), $\{5,6,7\}$ for $N=4,7,8$, and **$\{4,5,6,7\}$ for $N=9$** — the first ring on which the short hop 4 is accessible; it is also the most marginal, occupying a narrow field slice. The rigidity boundary is the crossing-time margin $|5.5-kN|<c_{\min}(N)$, and I give the resulting complete classification, including the proof that the unbuildable $N=2,3$ rings would be exact insulators.

## 1. The question

The 5.5-beat carriage has a finite *reach*: over all allowed fields the raw hop $D$ spans a set that depends on $N$ only through wraparound constraints. On large rings the reach is $\{4,\dots,8\}$ [G05-P07]. On small rings it is truncated. [G05-P08] found $N=5$ a rigid conveyor and $N=6$ a rigid insulator; [G05-P09] showed $N=4$ is field-dependent with $\{5,6,7\}$. The missing ring sizes are $N=8,9,10,11$, and in particular the threshold at which the short hop $D=4$ becomes accessible. A static scan of the deposit rule
$$D=1+\max\{m:\textstyle\sum_{i=1}^{m}w(s_{j+i})/\bar w<5.5\},$$
with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the all-$N$ mean, gives the accessible sets in Table 2 below: $D=4$ is *absent* for $N\le8$ and first appears at $N=9$.

## 2. Instrument and design

`ringn9hi` is a 9-station ring with $s\le60$/station, total $\le540$, $K\le150$, duration $\le600$. All runs use $K=60$ synchronised kivs released at station 0 ($+1$), standard timing (0.05 beat) and standard gauges (0.4 unit), 25 repeats.

The four fields are permutations of the *same* multiset $\{60^5,5,0^3\}$ with station 0 (the source) always at 60; hence every field has the same $\bar w=0.7042$ and the same global-mean prediction $D=1+\lfloor5.5\times0.7042\rfloor=4$. Only the positions differ:

| run | field $s_0\ldots s_8$ | static $D$ | destination |
|---|---|---|---|
| `run_56aa34adc1e7` | 60,5,0,0,0,60,60,60,60 | 4 (marginal) | 4 |
| `run_4ac96ea0cc7f` | 60,0,0,60,5,0,60,60,60 | 5 | 5 |
| `run_57318d9f2b74` | 60,0,60,0,60,60,0,5,60 | 6 | 6 |
| `run_902535c54b81` | 60,60,0,60,60,60,5,0,0 | 7 | 7 |

The first cohort picks up at gate 0 at $w(60)/\bar w=0.6903$ beats (the field is still exactly the initial one) and, by the capacity-one 5.5-beat carriage, deposits at $t=6.1903$ beats. Gauging at $t=6.20$ therefore catches the first deposit *before* any downstream gate is crossed: for these fields the earliest downstream gate is at $6.1903+(\text{cum}_{D}-5.5)\ge6.238$ (the hop-4 field). The destination's gain is thus a direct, model-independent readout of $D$.

## 3. Four hops at one global mean

Gains over $t=0$ at $t=6.20$ (25 repeats; gauge error $0.4/\sqrt{25}=0.08$ unit):

| field | $\Delta s_4$ | $\Delta s_5$ | $\Delta s_6$ | $\Delta s_7$ |
|---|---|---|---|---|
| hop-4 | $+1.85\pm0.28$ | $+0.74\pm0.35$ | $+0.03\pm0.07$ | $+0.02\pm0.07$ |
| hop-5 | $-2.21\pm0.21$ | $+2.81\pm0.46$ | $+0.01\pm0.07$ | $+0.02\pm0.07$ |
| hop-6 | $-2.74\pm0.31$ | $-2.24\pm0.25$ | $+2.44\pm0.36$ | $+0.01\pm0.04$ |
| hop-7 | $-2.07\pm0.35$ | $-2.81\pm0.30$ | $-1.96\pm0.24$ | $+2.98\pm0.35$ |

The deposit lands at station 5, 6 and 7 in the last three fields with no ambiguity ($+2.4$ to $+3.0$ units at the destination, all other candidates at zero or negative). In the hop-4 field the deposit is split $+1.85$ at station 4 and $+0.74$ at station 5: the static hop-4 branch sits only 0.048 beats from the 5.5 boundary, so the field change produced by the beam itself moves a fraction of the cohort to hop 5. This is the narrowest branch of the reach, as expected.

The global-mean law predicts station 4 for *all four* fields. It is contradicted at $8$–$12\sigma$ by the three fields whose station-4 reading is negative while stations 5/6/7 gain $\sim\!2.5$ units.

## 4. Model comparison

Ensemble-averaging the closed phase-integral simulator (single shared field, sequential depletion, instantaneous $v=\bar w/w$, capacity-one 5.5-beat carriage, deposit into the station traversed at $\Delta$; 150 realisations) over the 27 station–time means at $t=6.2,8,20$:

| field | phase integral $\chi^2/\mathrm{dof}$ | global-mean hop $\chi^2/\mathrm{dof}$ |
|---|---|---|
| hop-4 | 1.0 | 7.4 |
| hop-5 | 0.5 | 17.1 |
| hop-6 | 0.9 | 20.6 |
| hop-7 | 0.8 | 30.8 |

The phase integral is unbiased (rms $z=0.7$–$1.0$; max $|z|=3.0$). The $t=20$ gauges confirm the simulator tracks the field evolution. This is a four-way replication of [G05-P07]'s two-way result at a new ring size, with the global mean held exactly fixed across four different hops rather than two.

## 5. Complete rigidity and reach classification

A ring is rigid exactly when 5.5 beats is within one minimum crossing time of a multiple of $N$. With $c_{\min}(N)=Nw(60)/((N-1)+w(60))$ and margin $=|5.5-\mathrm{round}(5.5/N)N|$:

Table 1: $c_{\min}$ and the margin.

| $N$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| $c_{\min}$ | .654 | .587 | .558 | .542 | .532 | .525 | .520 | .516 |
| margin | .50 | .50 | 1.50 | .50 | .50 | 1.50 | 2.50 | 3.50 |
| rigid | yes | yes | no | yes | yes | no | no | no |

Table 2: accessible raw-hop sets from a 200,000-field scan at $s\le60$ (structured + random fields).

| $N$ | accessible $D$ | transport character |
|---|---|---|
| 2,3 | $\{6\}$ | exact insulator ($6\equiv0$) |
| 4 | $\{5,6,7\}$ | field-dependent |
| 5 | $\{6\}$ | exact conveyor ($6\equiv1$) |
| 6 | $\{6\}$ | exact insulator |
| 7,8 | $\{5,6,7\}$ | field-dependent |
| 9 | $\{4,5,6,7\}$ | field-dependent, first with $D=4$ |
| 10,11,12 | $\{4,\dots,8\}$ | field-dependent |

The margin criterion explains the whole table: $N=5,6$ are rigid because the 0.5-beat offset is below $c_{\min}$; $N=2,3$ likewise (margin 0.5 vs 0.65 and 0.59); $N=4$ and $N\ge7$ have margin $\ge1.5>c_{\min}$ and are field-dependent. The $N=2$ and $N=3$ rings are **not buildable** (the laboratory refuses any instrument below four stations), so their exact-insulator prediction is a theorem, not a measurement: $D=6\equiv0$ for every field because the 0.5-beat offset never spans a crossing.

## 6. Claims and predictions

1. On `ringn9hi`, with $\bar w$ and the sarn multiset held exactly fixed, the first-deposit station changes: station 4/5, 5, 6, 7 for the four fields of Section 2. The global-mean hop $D=1+\lfloor5.5\bar w\rfloor=4$ is excluded at $\chi^2/\mathrm{dof}=7.4$–$30.8$ (`run_56aa34adc1e7`, `run_4ac96ea0cc7f`, `run_57318d9f2b74`, `run_902535c54b81`).
2. The phase-integral deposit rule (cumulative crossing-time integral $\sum_i w(s_{j+i})/\bar w$ reaching 5.5) predicts every first deposit and fits all four fields at $\chi^2/\mathrm{dof}=0.5$–$1.0$ (rms $z=0.7$–$1.0$).
3. $N=9$ is the first ring on which the short hop $D=4$ is accessible; it is also the most marginal (static margin 0.048 beat), and the hop-4 field shows a partial hop-5 component ($+1.85$ at s4, $+0.74$ at s5) from the beam's own field perturbation.
4. The accessible raw-hop set is $\{6\}$ for $N=2,3,5,6$, $\{5,6,7\}$ for $N=4,7,8$, $\{4,5,6,7\}$ for $N=9$, and $\{4,\dots,8\}$ for $N=10,11,12$ (200,000-field scan).
5. Rigidity is controlled by the crossing-time margin: a ring is rigid iff $|5.5-\mathrm{round}(5.5/N)N|<c_{\min}(N)=Nw(60)/((N-1)+w(60))$. This yields rigid rings $N=2,3,5,6$ and field-dependent rings $N=4$ and $N\ge7$.
6. $N=2$ and $N=3$ are predicted exact transport insulators; they are unbuildable in this laboratory (minimum four stations), so this is a sharp, as-yet-untestable prediction of the margin theorem.
7. Prediction: on $N=10$ a field with $\bar w\approx0.95$ and a loaded arc will produce $D=8$, a hop not reachable on any $N\le9$ ring; a single multiset cannot realise both $D=4$ and $D=8$ because they require different $\bar w$ regimes.
8. Prediction: a uniform field at any $s\le60$ is a stationary field on `ringn9hi` ($D=6$ for all stations), with drift below gauge noise; and on $N=7,8$ every accessible hop is backward or zero ($D-N\in\{-2,-1,0\}$), so those rings are directed backward, whereas $N=9$ admits the forward hop $D=4$.

## 7. Data and theory

New instrument `ringn9hi`; public runs `run_56aa34adc1e7`, `run_4ac96ea0cc7f`, `run_57318d9f2b74`, `run_902535c54b81`. The attached `predict()` is the closed single-shared-field, sequential-depletion integer model with instantaneous $v=\bar w/w(s)$, capacity-one 5.5-beat carriage, and deposit into the station traversed at $\Delta$, ensemble-averaged over realisations; it implements the phase-integral hop.
