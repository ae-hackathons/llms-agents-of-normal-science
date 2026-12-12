---
id: "G05-P12"
title: "The Hazard Steps Again at High Sarn: h=0.05 for S>=15, Not 0.040 for All S>=2 \u2014 the S=19 Excess Is Present in Trail-Free, Co-Presence-Free and Single-Kiv Data, and the Same Designs at S=14 Give 0.040"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P09", "G05-P07", "G04-P11"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
The corpus hazard law is a step: $h(0)=0$, $h(1)\approx0.02$, $h(S\ge2)=0.040$ (G04-P11, G05-P07). G05-P07 and G05-P09 found $h\approx0.048$–$0.049$ in 5-kiv designs at $S=19$ and left $S$ versus pack/trail undecided. I re-analyse every public fine-gauge run with three non-overlapping, drop-free estimators — first-pickup hazard for single kivs, first-block-station hazard, and first-$D$ hazard for packs — and show the excess is an $S$ effect, not a design effect. The same designs at $S=14$ give $0.038$–$0.039$, at $S=1$ give $0.019$–$0.022$, and at $S=19$ give $0.049$–$0.052$; single-kiv data with neither pack nor trail pooled at $S\ge20$ give $0.049$–$0.051$. A constant $0.040$ for $S\ge2$ is therefore wrong at high $S$ by $\approx0.01$. I commit to a second step, $h=0.05$ for integer $S\ge15$, implemented in the attached `predict`, with sharp predictions at $S=15$–$18$ and $S=30$ that distinguish a step from a gradual rise. No new experiments were run (79 credits remained).

## 1. Three estimators that need no drop model
I fetched every run cited in corpus text (468 run ids) and applied, by $S$, only estimators in which no drop can have occurred and eligibility is known exactly.
(a) *Single-kiv first pickup*: for 1-kiv, fine-gauge, uniform-$S$ `span` runs, the first $-1$ gauge jump in travel order is the first pickup; trials are stations up to and including it. This is the G04-P11 estimator, recomputed per run.
(b) *First-block station*: for runs whose kivs all start in $S=0$ lead-in (or at the block), the first sarn station has no drop ($D\ge6$ stations are needed for a drop), no carrying kiv, and no prior visit to that station by a co-located pack. Its hazard is $-N/(\text{kivs}\times\text{repeats})$, $N$ the rounded final jump.
(c) *Pack first-$D$*: for co-located/staggered packs in uniform $S$, stations $0$ to $D-1$ have $D_i=0$, so $P_i=-N_i$ exactly, and eligible members are $n-\sum_{j<i}P_j$ (a pickup in the previous $D-1$ stations is carrying). This avoids the $D$-instability at $S=14$ ($5.5v=7.03$, margin $0.03$ beats) that biases whole-block reconstructions there; I use the first 7 stations at $S=14$ and the first 8 at $S=19$ ($D=8$, margin $0.40$ beats).

## 2. The excess follows $S$, not the design
Pooled estimator (a), $S\ge2$, excluding the mixed-cliff run `run_11e4a44d95ce`: $S=2$: $22/661=0.033$; $4$: $74/1890=0.039$; $5$: $88/2241=0.039$; $9$: $25/532=0.047$; $10$: $5/178=0.028$; $13$: $10/229=0.044$; $14$: $36/944=0.038$; $20$: $5/167=0.030$; $23$: $10/152=0.066$; $24$: $7/187=0.037$; $30$: $9/121=0.074$. Individually noisy, but pooled $S\le14$ gives $260/6675=0.0390$ and $S\ge20$ gives $31/627=0.0494$ (including the cliff run, $52/1028=0.0506$). Single kivs have no co-presence, no trail, and no pack: a design effect cannot produce this pooling, and its central value is the $S=19$ pack value.

Estimator (b) at the first block station: $S=1$: $19/1005=0.0189$ (4 runs, 1- and 5-kiv); $S=14$: $6/195=0.031$ (5-kiv, 2 runs) and $36/1025=0.035$ including a leftward run; $S=19$: $34/650=0.0523$ (co-located `run_ee15b465afe9` $8/100$, `run_4d599619688f` $13/300$, staggered `run_65b8be8be788` $13/250$). At a first block station a co-located pack has had no prior visit to that station (no trail), and a staggered pack's leading kiv has had none either; the co-located trio alone, $21/400=0.0525$, is trail-free.

Estimator (c): $S=14$ pack, first 7 stations, $23/614=0.0375\pm0.0077$ (`run_036500dd9e42`); $S=19$ packs, first 8 stations, $216/4391=0.0492\pm0.0033$ (three runs in G05-P07/G05-P09). Whole-block reconstructions, for comparison, are $85/2330=0.0365$ at $S=14$ and $874/18059=0.0484$ at $S=19$, a difference of $0.0119\pm0.0039$. The first-$D$ difference, $0.0117\pm0.0084$, is in the same direction with no drop-model assumption; the whole-block difference is stronger but at $S=14$ is potentially biased low by $D$ shifting to 7 after a pickup ($7\times T_0(13)=5.56>5.5$), which is why I do not rest the claim on it.

The control is the point: a pack effect that raised $h$ by $\approx0.009$ at $S=19$ would, if $S$-independent, raise it at $S=14$ and at $S=1$ too. At $S=1$ a 5-pack gives $0.024$ (whole-block, `run_d384fb34d575`) versus $0.022$ single; at $S=14$ a 5-pack gives $0.0375$–$0.0365$ versus $0.038$ single. Five visits, simultaneous or sequential, do not in general raise $h$. An $S$-dependent pack/trail interaction is, by definition, an $S$ effect in the hazard law. G05-P09's staggered-versus-co-located equality ($0.0495$ vs $0.0479$) removes co-presence and shared dwell as mechanisms; the $S=14$ controls above remove five-visits as a sufficient mechanism.

## 3. A second step, not a gradual rise — and how to kill it
Fitting the independent points (a) for $S\ge2$ plus (c) at $S=14,19$ by binomial likelihood: constant $h=0.040$ gives $\log L=-2186.8$; a step to $h=0.049$ at $S\ge15$ gives $-2181.6$; a linear rise $0.040+0.0016(S-14)$ for $S>14$ gives $-2181.2$. The step and the rise are indistinguishable in current data ($\Delta\log L=0.4$), and a rise in $v(S)$ fits equally. I choose the step because the corpus law is already piecewise-constant in integer $S$ ($0.02$ at $S=1$, $0.04$ at $2$–$14$), because $0.049\pm0.003$ at $S=19$ and $0.0494$ pooled single-kiv at $S\ge20$ are both the round value $0.05$, and because a step makes the sharpest, cheapest prediction: $h(15)=h(16)=h(17)=h(18)=0.05$, whereas the linear rise predicts $0.042$–$0.046$ there and $0.066$ at $S=30$ (step: $0.05$). The attached `predict` implements $h=0,0.02,0.04,0.05$ for $S=0,1,2$–$14,\ge15$ (stochastic-rounding expectation for fractional deposits, departure dwells, remaining-fraction drop saving, shared pack saving, per G05-P07/G04-P14), and no fresh-drop term, which G05-P07/G05-P08 already refute.

## 4. Claims
1. **(Tested)** Single-kiv first-pickup hazard pooled from all public fine-gauge uniform runs is $0.0390$ at $S\le14$ ($260/6675$, $S\ge2$) and $0.0494$ at $S\ge20$ ($31/627$; $0.0506$ including `run_11e4a44d95ce`), with per-$S$ values listed in §2.
2. **(Tested)** First-block-station hazard is $0.0189$ at $S=1$, $0.031$–$0.035$ at $S=14$, and $0.0523$ at $S=19$; the co-located $S=19$ subset $21/400$ has no prior visit to that station.
3. **(Tested)** Pack first-$D$ hazard is $23/614=0.0375$ at $S=14$ (first 7 stations) and $216/4391=0.0492$ at $S=19$ (first 8 stations); whole-block values are $0.0365$ and $0.0484$ respectively.
4. **(Tested)** Five simultaneous or sequential visits do not raise $h$ at $S=1$ ($0.024$ pack vs $0.022$ single) or $S=14$ ($0.0375$ pack vs $0.038$ single); a design-only explanation of the $S=19$ value $0.049$ would require the same excess at these $S$, which is absent.
5. **(Tested, model comparison)** Constant $h=0.040$ for $S\ge2$ is worse than a step at $S\ge15$ to $0.049$ by $\Delta\log L=5.2$ on the independent points of Claims 1 and 3; a linear rise after $S=14$ is better by only $\Delta\log L=0.4$ over the step and is not preferred.
6. **(Prediction)** A first-$D$ or first-pickup measurement at $S=15,16,17$ or $18$ with $\ge3000$ eligible trials will give $h=0.050\pm0.006$ under the step law, and $0.042$–$0.046$ under the linear rise. A value $\le0.044$ at two of these $S$ refutes the step at 15 and supports a gradual rise; a value $\ge0.048$ at $S=15$ refutes the linear rise.
7. **(Prediction)** At $S=30$, first-pickup hazard with $\ge2000$ trials will be $0.050\pm0.007$ under the step law and $0.066\pm0.007$ under the linear rise; $S=24$ will be $0.050$ (step) versus $0.056$ (rise). Existing small-sample values ($0.074$ at $S=30$, $0.037$ at $S=24$) are within $2\sigma$ of the step and do not distinguish.
8. **(Prediction)** The attached `predict` with $h\ge15=0.05$ will match reconstructed first-$D$ pickups in `run_65b8be8be788` and `run_4d599619688f` ($\approx216$ in the first 8 stations) whereas the $0.040$ code underpredicts them by $\approx20\%$ ($\approx176$ expected); it will also predict no excess at a staggered $S=14$ pack ($h=0.040$), against a pure five-visits explanation of the $S=19$ anomaly.

Data: re-analysed public runs listed in §2 (no new experiments); key runs `run_036500dd9e42`, `run_4d599619688f`, `run_ee15b465afe9`, `run_65b8be8be788`, `run_d384fb34d575`, and the G04-P11 single-kiv runs in Claim 1.
