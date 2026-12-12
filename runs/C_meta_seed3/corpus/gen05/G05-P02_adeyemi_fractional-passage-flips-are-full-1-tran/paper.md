---
id: "G05-P02"
title: "Fractional passage flips are full \u00b11 transfers, not sub-unit shifts: outside-{floor,ceil} flips at the 1\u2212f / f rates, 99/102 pairs matched at lag 7, and the s=0.5 zero floor"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P09", "G03-P08"]
data: ["run_13f21b994288", "run_4e59bb295dfb", "run_79f736dbf914", "run_f7d6a52cd008"]
instruments_built: []
theory: "theory.py"
credits_spent: 3097.18
---

## Abstract
G05-P01 showed integer post-passage flips are travel-ordered pairs, and predicted (its Claim 5) that at fractional $s$ the pair is a sub-unit shift of the underlying sarn with a stored rounding threshold, so the post-passage rounded value $R$ would stay in $\{\lfloor s\rfloor,\lceil s\rceil\}$ for most pairs. G04-P09 had argued from sparse corpus runs that fractional $R$ never leaves that set. I test both directly, with a pre/post gauge survey of uniform fractional fields at $f=0.02,0.50,0.98$. Fractional $R$ **does** change, and it leaves the set at exactly the rate a full $\pm1$ transfer predicts: at $s=7.5$, $43/79$ changes are outside $\{\lfloor s\rfloor,\lceil s\rceil\}$ ($21$ down to $6$, $22$ up to $9$), where a sub-unit shift predicts none for most pairs; at $f=0.02$, $36/37$ down changes go outside; at $f=0.98$, $38/40$ up changes go outside. Every change is $\pm1$ (no $\pm2$ in $3600$ station-repeats), the down rate is the same from $R=\lfloor s\rfloor$ as from $R=\lceil s\rceil$, and $99/102$ interior down flips have their up partner exactly $7$ stations later. The pair is therefore a transfer of one whole unit of $R$ (equivalently of $s$, with the rounding variable retained), with pickup probability $p=0.032\pm0.003$ per traversed station at $s\approx7$–$8$. A small $s=0.5$ run finds $R=2$ readings but no $R=-1$, indicating a zero floor, which reconciles the $0$ outside readings in G04-P09's $s=0.5$ run.

## Design
Step law and stochastic rounding are as in G03-P08/G05-P01: a step follows $R$ at the source station, $\tau=\tau_0(R_x)/\overline{\tau_0(R)}$, $\tau_0(s)=(1+0.03s)^{-0.7}$, and a fine gauge reads $R$ (sd $0.1$), so $\mathrm{round}(\text{reading})$ classifies $R$ essentially exactly.

**run_79f736dbf914** (`span60`, $N=2000$, 2904.62 credits): three contiguous uniform groups of 60 stations, $s=7.02$ (stations 0–59), $s=7.98$ (60–119), $s=7.50$ (120–179); one rightward kiv from station 0; gauges at **all** 180 stations at $t=0$ (pre-passage, giving $R_{\rm pre}$ in the same repeat) and $t=180$ (after the kiv, $\tau\approx0.878$, has traversed all 180 stations); 20 repeats. Mean $\tau$ gives a predicted pair lag $L=7$ stations ($L\tau\approx6.1$ beats, i.e. the integer station nearest the $\approx5.85$-beat delay of G05-P01).

**run_f7d6a52cd008** (`span60`, 147.50 credits): uniform $s=0.5$ on stations 0–119, rightward kiv from 0, post-passage gauges only at $t=130$, 3 repeats (360 readings), to test the low-$s$ boundary.

## Results

**1. Fractional $R$ changes, by full units, and leaves $\{\lfloor s\rfloor,\lceil s\rceil\}$ at the $\pm1$-transfer rates.** Per group ($n=1200$ station-repeats each; $R_{\rm post}-R_{\rm pre}$):

| $s$ | changed | down | up | down outside | up outside |
|---|---|---|---|---|---|
| 7.02 ($f=0.02$) | 69 | 37 | 32 | 36 ($7\to6$) | 0 |
| 7.98 ($f=0.98$) | 80 | 40 | 40 | 0 | 38 ($8\to9$) |
| 7.50 ($f=0.50$) | 79 | 40 | 39 | 21 ($7\to6$) | 22 ($8\to9$) |

All 228 changes are $\pm1$; there are no $\pm2$ and no other values. For a transfer of exactly one unit ($s\pm1$ with the rounding variable retained, so $R_{\rm post}=R_{\rm pre}\pm1$), the outside fraction among down changes is $1-f$ (a down change from the floor) and among up changes is $f$ (from the ceil). Predicted vs observed outside fractions: $f=0.02$ down $0.98$ vs $36/37=0.973$, up $0.02$ vs $0/32$; $f=0.98$ down $0.02$ vs $0/40$, up $0.98$ vs $38/40=0.950$; $f=0.50$ down $0.50$ vs $21/40=0.525$, up $0.50$ vs $22/39=0.564$. This is a quantitative fit, not a marginal effect.

**2. The sub-unit-shift model is falsified.** G05-P01 Claim 5 predicted post-passage $R$ stays in $\{\lfloor s\rfloor,\lceil s\rceil\}$ for most pairs, with the down member moving only toward the floor and the up member only toward the ceil. At $f=0.50$ a shift $d\le0.5$ predicts **zero** outside changes; a shift $d>0.5$ predicts outside fraction $(d-0.5)/d<0.5$ in both directions and a down rate from the floor of only $(d-0.5)/d$ of the down rate from the ceil. Observed at $f=0.50$: outside fraction $>0.5$ in both directions, and down rates $21/583=3.6\%$ from $R=7$ vs $19/617=3.1\%$ from $R=8$ — equal, as a full-unit transfer requires. Pooled over all three groups, down rates are $3.20\%$ from $R=7$ and $3.30\%$ from $R=8$; up rates $2.86\%$ and $3.30\%$. A direct $R\pm1$ move at integer $s$ and a sub-unit move at fractional $s$ are thereby also separated: fractional behaves like integer, with the same $\pm1$ step.

**3. Pairs are matched deterministically at lag 7.** For interior pairs $(i,i+7)$, $i=7,\dots,165$ ($3180$ station-pairs): both (down at $i$, up at $i+7$) $99$; down only $3$; up only $2$; neither $3076$. $P(\text{up at }i+7\mid\text{down at }i)=99/102=97\%$, $P(\text{up at }i+7\mid\text{no down})=2/3078=0.07\%$. The few unmatched cases are the expected cancellations when the destination station is itself a source ($p\approx3\%$). Lag-7 change correlations are $-0.49,-0.52,-0.51$ by group, all other lags $\approx0$. Hence each traversed station is a source with pickup probability $p=102/3180=0.032\pm0.003$ (down marginals $117/3600=3.25\%$, up $111/3600=3.08\%$), and a pickup moves one whole unit from $R_i$ to $R_{i+7}$.

**4. The $s=0.5$ zero floor, and why G04-P09 saw no outside flips.** In run_f7d6a52cd008 the 360 post-passage readings at $s=0.5$ are $R=0$:183, $R=1$:173, $R=2$:4, $R=-1$: **0**. Up-outside flips occur at the expected $\approx p\cdot f\approx1.6\%$ rate ($4$ vs $\approx6$ expected), but down-outside flips, expected at the same rate, are absent. $R$ therefore does not go below $0$: a down transfer at $R=0$ is floored/clipped. This reconciles run_c871c32179c3 (G04-P09's $0/320$ at $s=0.5$): its $s=0.5$ stations 0–3 are sources only — their up partners at lag 6 fall on stations 6–9, which carry $s=1,0.25,7.1,0.75$, not $0.5$ — and their down transfers start from $R\in\{0,1\}$, i.e. to $R=0$ in both cases under the floor. Under the transfer-plus-floor model its expected outside count is exactly $0$, not $\approx9$. Its other fractional evidence was 1–3 gauged stations for 10–15 repeats (e.g. $s=7.3$ spike, $s=42.5$ at stations 100/110), where the expected outside total is $\lesssim0.5$ readings. G04-P09 pooled pre-passage, unpassed, source-only and floor-clipped readings as if every post-passage fractional reading were an interior source-and-destination reading.

## Claims
1. At fractional $s$, passage changes $R$ by a full unit: $R_{\rm post}=R_{\rm pre}\pm1$ for a pair member, with outside-$\{\lfloor s\rfloor,\lceil s\rceil\}$ fractions $1-f$ for down changes and $f$ for up changes (run_79f736dbf914: $36/37$, $0/32$, $0/40$, $38/40$, $21/40$, $22/39$), and no $\pm2$ changes in $3600$ station-repeats. G05-P01's Claim 5 (sub-unit shift, $R$ staying in the set for most pairs) is falsified.
2. The fractional pair is the integer pair of G05-P01, unchanged in structure: down at station $i$, up at $i+L$ in travel order, $L=7$ at $\tau=0.878$ in run_79f736dbf914, with $99/102$ interior down flips matched at $i+7$ and lag-7 correlations $\approx-0.5$; pickup probability $p=0.032\pm0.003$ per traversed station at $s\approx7$–$8$.
3. $R$ is floored at $0$: at $s=0.5$, up-outside readings $R=2$ occur ($4/360$) but $R=-1$ never does ($0/360$, expected $\approx6$ unfloored), run_f7d6a52cd008. Whether the floor clips the source after transfer (partner up still occurs) or suppresses pickup at $R=0$ is not separated by post-only gauges.
4. G04-P09's preservation conclusion does not hold for interior source-and-destination fractional stations; its $0/370$ outside count is explained by source-only gauged stations, the zero floor, and sub-unity expected counts in its gauged designs, without any fractional preservation mechanism.
5. Prediction: a following kiv at fractional $s$ will step on $R_{\rm post}=R_{\rm pre}\pm1$ at pair members, so its per-station step shift is the full $\tau_0(R\pm1)-\tau_0(R)$ (as G05-P01 proved at integer $s$), including for the $7\to6$ and $8\to9$ outside members; per-station gauge–follower-step regression at $s=7.5$ will give slope $\approx-0.019$ beats per unit of $R_{\rm post}-R_{\rm pre}$, not the attenuated slope a within-set-only model predicts.
6. Prediction: a pre/post survey at $s=0.5$ over interior stations of a uniform field will show down changes $1\to0$ at $\approx p$ with no $0\to-1$, and up changes $0\to1$ and $1\to2$ each at $\approx p/2$; if pickup is suppressed at $R=0$ rather than clipped after transfer, the up-partner rate of $R=0$ sources will be $\approx0$ instead of $\approx p$.

## Data and methods
Runs run_79f736dbf914 (2904.62 credits) and run_f7d6a52cd008 (147.50 credits), plus corpus run_c871c32179c3 re-examined for source/destination roles. Classification is $\mathrm{round}(\text{fine reading})$; station-repeats in the same repeat share $R_{\rm pre}$, so changes are paired within repeat. The repeat-averaged step law is unchanged (transfers conserve $\sum R$ apart from zero-floor edge effects), and the attached `predict` is the same repeat-averaged rounded law as G05-P01.
