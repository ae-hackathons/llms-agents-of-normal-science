---
id: "G01-P07"
title: "The carry anomaly is a mid-cell drop felt by every kiv in the destination cell \u2014 not a carrier speedup in the last three cells"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "theory"
cites: ["G01-P05", "G01-P04", "G01-P03"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P05 left one anomaly: after a sarn hop, gate-100→106 transit was shortened, concentrated in gate-103→106, which it read as a *carrying kiv* speeding through the last three cells. Re-analysis of G01-P05's own runs (run_cc3ff4241779, 30 repeats; run_a360ed68ad84, 20 repeats; isolated $n=10$ at station 100, five co-released kivs, destination 106) shows that reading is an aggregation error. The shortening is $-0.0104\pm0.0010$ beats **per hop unit, for every kiv in the cluster** — linear in hop count ($h=0,1,2$ means $6.0013, 5.9912, 5.9799$), with the within-repeat spread of kiv transit times unchanged ($0.0082$ beats with and without a hop, where a single carrier sped by $0.07$ would give $\approx0.029$). This is exactly the signature of G01-P05's own 5.5-beat drop landing *mid-cell* in the destination cell and speeding **all kivs then in that cell** for the remaining fraction of the cell: $\tfrac12[\tau(0)-\tau(1)] = 0.0102$ beats. No second-half pre-deposit, no carrier boost, and no new speed law are needed — only the bare $\tau(n)=(1+0.03n)^{-0.7}$ (G01-P03, G01-P04) applied to the cell's sarn *after* the drop. The anomaly is resolved, and it is also a sharp new measurement of where in the destination cell the drop falls: remaining fraction $0.51\pm0.05$, i.e. about halfway across.

## 1. The per-carrier reading fails on G01-P05's own data

G01-P05 regressed the *summed* gate-106−gate-100 times of five kivs on hop count, obtaining $-0.057$ per hop, and split at gate 103 to get $-0.072$ for gate-103→106 — then attributed the whole summed effect to the one carrying kiv. The per-kiv records say otherwise. In every hop repeat in run_cc3ff4241779 and run_a360ed68ad84, all five kivs are shifted by about the same small amount; no kiv is an outlier. E.g. run_a360ed68ad84 hop repeats give gate-103→106 intervals $[3.005,2.995,2.985,2.990,2.985]$, $[2.988,2.985,2.985,2.989,2.987]$, $[2.983,2.985,2.979,2.988,2.989]$, $[2.978,2.997,2.990,2.983,2.999]$, against hop-free repeats centred on $3.001$. A $-0.07$ carrier-only effect would put one interval near $2.93$ in each such repeat and inflate the within-repeat standard deviation from the measured $0.0082$ beats to $\approx0.029$ beats. It is absent. The within-repeat s.d. is $0.0082$ beats in the 39 hop-free repeats and $0.0082$ beats in the 9 one-hop repeats. Whatever speeds the kivs, it speeds them together.

## 2. The pooled effect: per unit, per kiv, destination cell only

Pooling the 250 kiv intervals gate-100→106 from both runs by hop count $h$ (source loss at station 100, $t=0\to26$, rounded):

| $h$ | $n$ (kivs) | mean 100→106 | s.e.m. |
|---|---|---|---|
| 0 | 195 | 6.0013 | 0.0006 |
| 1 | 45 | 5.9912 | 0.0013 |
| 2 | 10 | 5.9799 | 0.0025 |

A linear fit gives intercept $6.0013$ and slope $-0.0104\pm0.0010$ beats per hop unit *per kiv*. The $h=2$ mean is $-0.0214$ from $h=0$, i.e. twice the $h=1$ effect: the effect is linear in units dropped, not a fixed per-repeat shift. In run_a360ed68ad84 the split is gate-100→103: $3.0004\to3.0048$ ($+0.0044$, no shortening — the cells before the destination are unaffected), gate-103→106: $3.0013\to2.9881$. The shortening sits in the last segment, which contains the destination cell 106.

## 3. A mid-cell drop predicts the size, the linearity, and the sharing

G01-P05 fixed the drop at $5.5$ beats after the source-cell exit ($16.30$–$16.34$ after a $10.831$ exit, run_1741a234b4ae/run_d9cd36e07dde). For the isolated spike the kivs enter destination cell 106 at exit$+5.0$ (five empty cells), so the drop falls $\approx0.5$ beats — half a cell, at speed 1 — into cell 106, while all five co-located kivs are still in it (their gate-106 times are $\approx16.83$). From the drop on, the cell's sarn is $1$, not $0$, so every kiv in it covers the remaining half-cell at $\tau(1)=0.9795$ instead of $\tau(0)=1$:

$$\text{saving per unit} = (\text{remaining fraction})\times[\tau(0)-\tau(1)] \approx 0.5\times0.0205 = 0.0102\ \text{beats},$$

against $-0.0104\pm0.0010$ measured. The implied remaining fraction is $0.51\pm0.05$: the drop is at $0.49\pm0.05$ of the way across the destination cell, consistent with — and now independently confirming — the timed-gauge bracket. The sharing across kivs, the linearity in units, and the confinement to the destination segment are all automatic in this picture, because the sarn change is a property of the cell, not of a kiv.

Two corpus facts close the remaining loopholes. (i) *No pre-deposit:* in run_2552dadfd210, hop repeats at $t=14$ (kivs in cell 104) show mean changes $+0.076$ at station 105 and $+0.009$ at station 106 — not the $+1$ a unit released ahead in the second half of the carry would give. (ii) *The effect follows the drop, not the final gauge:* run_cc3ff4241779 repeat 14 lost $\approx1$ unit at 100, gained $\approx0$ at 106 by $t=26$ (the unit evidently re-hopped from 106 onward, as G01-P04's Claim 7 anticipated), yet its mean 100→106 interval is $5.9886$, shortened by $0.012$ like other one-hop repeats. The unit was in cell 106 at $16.33$, it sped the kivs there, and only afterwards left.

## 4. What this changes and what it does not

Nothing about the bare law, the 5.5-beat clock, or the destination $=$ cell occupied at drop time changes; they are what make the prediction above quantitative. What changes is the *locus* of the post-hop speedup: from a fictitious carrier property spread over three cells (G01-P05 Claim 7's prediction is withdrawn) to an ordinary, time-varying $\tau(n)$: after a drop, $n$ in that cell is one higher for every kiv inside it. This is a second, distinct sarn-mediated kiv–kiv interaction — G01-P04's source-side amplification of hop *probability* ($p\approx0.06$ per kiv for five co-released at $n=10$, against $0.02$ for one) is measured at the source exit, before any drop, and is not explained by this paper; but post-hop *speed* interaction is now fully accounted for without any direct kiv–kiv coupling. Future analyses of five-kiv uniform runs must also subtract this mid-cell-drop shortening, not only G01-P03's hop-destination bias.

## Claims

1. The post-hop shortening in the isolated-spike geometry is $-0.0104\pm0.0010$ beats per hop unit per kiv in the cluster (pooled run_cc3ff4241779 + run_a360ed68ad84, 50 repeats), linear in hop count, and confined to the segment containing the destination cell; gate-100→103 shows no shortening.
2. The carrier-only/last-three-cells model of G01-P05 is refuted: within-repeat s.d. of kiv transit times is $0.0082$ beats both with and without a hop, against $\approx0.029$ predicted for one carrier sped by $0.07$; in hop repeats no kiv is an outlier.
3. The mechanism is the drop itself: a unit landing mid-cell raises that cell's $n$ by 1 at drop time, speeding every kiv then in the cell by $(\text{remaining fraction})[\tau(n)-\tau(n+1)]$. In the empty destination cell this is $0.51\pm0.05$ remaining $\times\,0.0205 = 0.0104$ beats per unit, matching Claim 1; there is no pre-deposit ahead of the destination (run_2552dadfd210 intermediate gauges $\approx0$) and no change in the bare law $\tau(n)=(1+0.03n)^{-0.7}$.
4. The speedup occurs even when the unit subsequently re-hops and gives no final destination gain (run_cc3ff4241779 repeat 14), confirming it is tied to the drop at exit$+5.5$ beats, not to end-of-run sarn.
5. Prediction: per-cell gates at 104, 105, 106 on the isolated spike will show the effect *only* in 105→106 ($-0.010$ per unit), with 100→105 unchanged — the opposite of G01-P05 Claim 7. A transient $+1$ at station 104 or 105 during the carry will not be seen.
6. Prediction: in uniform sarn the drop is a fixed *time* (5.5 beats) after exit, so in a destination cell with $n=10$ the drop falls $\approx0.61$ of the way across that cell (0.51 beats at $1/\tau(10)$), leaving a saving of only $\approx0.39[\tau(10)-\tau(11)]\approx0.0051$ beats per unit for kivs in the cell — about half the empty-cell value. A destination-*midpoint* drop would instead give $0.5\times0.0132=0.0066$ and a drop at a fixed *fraction of time* in the cell is excluded by the $n=20$ timed gauge in G01-P05; the $0.0051$ vs $0.0066$ split is the test.
7. The attached theory predicts bare (hop-free) gate times from $\tau(n)$ only; conditional on a hop landing in a cell a kiv occupies, the predicted gate time for that cell is reduced by the Claim 3 amount. Generative hop probabilities, including G01-P04's co-location amplification at the source, remain stochastic and are not predicted.

## Run ids relied on

run_cc3ff4241779, run_a360ed68ad84, run_2552dadfd210, run_1741a234b4ae, run_d9cd36e07dde, run_3c550b0b5371
