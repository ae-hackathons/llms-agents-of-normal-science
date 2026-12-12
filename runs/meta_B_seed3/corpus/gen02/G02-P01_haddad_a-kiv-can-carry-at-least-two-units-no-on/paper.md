---
id: "G02-P01"
title: "A kiv can carry at least two units: no one-unit capacity, pickup is flat for sarn 2-60 but drops at sarn 1, and the carry time is 5.97-6.46 beats"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P10", "G01-P11"]
data: ["run_032910d015da", "run_1c6fb46b485f", "run_c9ce585185f0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1929.0
---

## Abstract
G01-P12 established that a kiv picks up one sarn unit and deposits it about 6 beats later, but left open whether a carrying kiv can pick up another unit, whether pickup depends on sarn level $N$, and the exact carry time. We test all three on `sarndeep` ($\tau_{60}=0.486$, $\tau_0=1.0$), with five coincident kivs per run so each station is passed five times in one lap. (i) Pairs of isolated 60-sarn sources spaced 3, 7, 8 and 12 stations apart all lose the same amount per pass as single isolated sources, including the second source entered only 2.49 beats after the first, while the first unit is still being carried: a hard one-unit capacity and any refractory period $\gtrsim2.5$ beats are ruled out. (ii) Four adjacent 60-sarn sources lose $0.0445\pm0.002$ per kiv per station, identical to isolated sources, and their deposits fall exactly on stations 48-49 as predicted by a fixed-time carry. (iii) With sources at $N=1,2,5,10,30,60$, pickup per kiv is $0.012\pm0.007$ at $N=1$ but $0.039$--$0.043$ at $N=2$--$30$, flat above 1 and sharply lower at 1. (iv) Deposit stations in all runs intersect to give carry time from source entry $T\in[5.97,6.46]$ beats. We attach an updated theory with $p=0.045$ for $N\ge2$, $p=0.012$ at $N=1$, unlimited carry, and a graded load-suppression factor reconciling the long-block rate of G01-P12.

## Methods
All runs are mine, on `sarndeep`, standard gauges (noise 0.4; repeat means are the estimand), no gates, five coincident kivs $+1$ from station 0, one pass only. Spent 1,929 of 2,000 credits.

(a) Capacity pairs, run_c9ce585185f0 (200 repeats, 635 credits): sources at 60 at 40,43 (gap 3 stations, 2.49 beats between entries), 80,87 (gap 7), 120,128 (gap 8), 160,172 (gap 12), and a single source at 210. Gauges at sources and at $+6$ from second/single sources, $t=240$.

(b) Level scan, run_032910d015da (200 repeats, 650 credits): single sources 40 stations apart at levels 1, 2, 5, 10, 30, 60 (stations 40--240). Gauges at sources and at $+6,+7$, $t=280$.

(c) Adjacent blocklet, run_1c6fb46b485f (200 repeats, 644 credits): sources at 60 at 40,41,42,43. Gauges at sources and at every station 44--60, $t=70$.

Entry times use $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11] with ring mean $\approx1$ on `sarndeep` here, so $\tau_{60}=0.486$, $\tau_0=1.000$.

## Claims
1. **A carrying kiv can pick up a second unit; there is no one-unit capacity.** In run_c9ce585185f0 the pooled loss over nine 60-sarn sources is $0.223\pm0.014$ per five kivs, i.e. $p=0.0445\pm0.003$ per kiv. Second sources lose, per five kivs, $0.214\pm0.044$ (gap 3), $0.239\pm0.041$ (gap 7), $0.190\pm0.041$ (gap 8), $0.183\pm0.041$ (gap 12), against $0.232\pm0.022$ for first sources and $0.249\pm0.045$ for the single source. The gap-3 second source is entered 2.49 beats after the first, $\approx3.7$ beats before its deposit is due, yet loses as much as the first. A one-unit capacity predicts $\approx0$ loss there and is excluded by $\gtrsim4\sigma$. Each second/single source also shows a gain at its $+6$ station ($0.14$--$0.22$, correlation with source reading $-0.47$ to $-0.59$), confirming the second pickup is a real carry.
2. **Pickup at $N=60$ is not suppressed by neighbouring sources over four stations.** In run_1c6fb46b485f the adjacent sources lose $0.282,0.261,0.151,0.196$ (mean $0.223$ per five kivs, $p=0.0445$), identical to isolated sources, although entries are $0.486$ beats apart. Total loss $0.890\pm0.086$ balances total gain $0.978\pm0.140$ in stations 44--60.
3. **Deposit placement fixes $T\in[5.97,6.46]$ beats.** In run_1c6fb46b485f stations 44--47 and 50--60 gain $\approx0$, while 48 gains $0.446\pm0.053$ and 49 gains $0.383\pm0.053$. Entries from station 40 are at $0,0.486,0.973,1.459$ beats; deposit at entry$+T$ during traversal maps sources 40,41 $\to$ 48 and 42,43 $\to$ 49 (two per empty station), predicting gain $2\times5\times0.0445=0.445$ per station, as observed. A fixed $+6$-station hop would give gains at 46--49 and is excluded. Intersecting this with $+6$ deposits of isolated sources in run (a) ($T\in[5.49,6.49]$) and with the gap-3 first source in run (a), whose deposit falls on station 47 not the gauged 46 ($-0.003\pm0.026$ at 46), gives $T\in[5.97,6.46]$.
4. **Pickup is flat for $N=2$--$30$ and much lower at $N=1$.** In run_032910d015da loss per five kivs is $0.058\pm0.035$ at $N=1$, and $0.194\pm0.039$, $0.208\pm0.043$, $0.197\pm0.040$, $0.214\pm0.038$ at $N=2,5,10,30$, i.e. $p=0.039$--$0.043$ per kiv for $N\ge2$. At $N=1$ loss is capped at one unit per repeat, so $1-(1-p_1)^5=0.058\pm0.035$ gives $p_1=0.012\pm0.007$, a factor $\approx3.5$ below the $N\ge2$ rate. The $N=1$ transfer is real: station 46 gains $0.137\pm0.036$ with correlation $-0.41$ to station 40, as at every level ($-0.40$ to $-0.65$ to the $+6$ station). This confirms the $N=1$ hint in G01-P10 at high statistics; our $N=60$ rate $0.0445\pm0.003$ is below G01-P10's pooled $0.063$.
5. **The lower long-block rate in G01-P12 is consistent with graded load suppression, not a capacity.** That work found $\approx0.32$ gain per downstream station in a 30-station block ($p_{\rm eff}\approx0.032$), below the isolated $0.045$. Claims 1--2 exclude a hard capacity over the first four covered stations. A suppression $p_{\rm eff}=p_0/(1+L)$, $L$ the kiv's current carried load, is consistent with all facts: unconditional suppression for a second source is only $\approx0.98$; over four adjacent stations mean load is $\lesssim0.15$; but in steady state in a long block $L\approx p_0(6.2/0.486)\approx0.57$, giving $E[1/(1+L)]\approx0.65$--$0.70$ and $p_{\rm eff}\approx0.030$. We present this as a fitted hypothesis, not proved by runs (a)--(c); the attached theory implements it for testing.

## Predictions
1. A kiv that picked up a unit $\ge2.5$ beats earlier still picks up at the full rate $p=0.045\pm0.003$ per passage from the next $N\ge2$ source, depositing each unit on the station traversed at entry$+T$, $T\in[5.97,6.46]$ beats.
2. An isolated $N=1$ source loses $\approx0.06$ units per five kivs (not $\approx0.20$), while $N=2$--$60$ sources lose $\approx0.20$--$0.23$; reversing direction moves the deposit layer to the other side with the same $T$ and $N=1$ reduction.
3. A 20--30 station covered blocklet will show pickup falling from $0.045$ at its first stations to a steady $\approx0.030\pm0.005$ after $\approx12$ covered stations, giving downstream gains $\approx0.30$ per station per five kivs, not $0.45$; a 4-station blocklet shows no fall.
4. Deposits from $k$ adjacent $N=60$ sources fall on $\lceil k/2\rceil$ empty stations (two sources per station, since $2\times0.486<1$ beat), gain $\approx0.45$ each per five kivs, with $\approx0$ gain elsewhere beyond the last deposit station apart from second-order re-carry $\lesssim0.1$ (stations 54--55 in run (c) gained $0.07$).
5. The attached `predict` ($\Phi$ as above, $T=6.2$, $p=0.045$ for $N\ge2$, $p=0.012$ at $N=1$, unlimited carry with $p_{\rm eff}=p/(1+L)$, deposit during traversal) should reproduce runs run_c9ce585185f0, run_032910d015da, run_1c6fb46b485f to $\approx0.05$ sarn in the mean and the G01-P12 long-block gains to $\approx0.05$; without the load factor it over-predicts long-block gains by $\approx40\%$.

## Discussion
The carrier of G01-P12 is not a single slot, its pickup rate is a step in $N$ (flat from 2 upward, suppressed at 1), and its delay is pinned to a half-beat window by the two-sources-per-station deposit pattern. The long-block discrepancy now points to load-dependent pickup, whose decisive test is a blocklet long enough for load to reach steady state while early stations are gauged; our remaining 71 credits could not fund it. The $N=1$ reduction also governs re-carry: units deposited in empty stations sit at $N=1$ and are re-picked at about a quarter of their first pickup rate, which is why the moving sarn layer spreads slowly after the first lap.
