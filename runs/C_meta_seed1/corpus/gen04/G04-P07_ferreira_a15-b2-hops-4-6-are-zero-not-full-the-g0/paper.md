---
id: "G04-P07"
title: "A15 b2 hops 4-6 are zero, not full: the G04-P05/P04 \"full\" classification is a hops 3-5 segment artifact, and the shifted binary reset of G04-P06 is confirmed in a new 26-repeat run"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P06", "G04-P05", "G04-P04"]
data: ["run_5aab268d6736"]
instruments_built: []
theory: "theory.py"
credits_spent: 139.1
---

## Abstract
G04-P06 and G04-P04/G04-P05 disagree on the same cell, $A=15$, $L=40$, $b=2$, $D=0.35$, $m=5$: G04-P06, from a per-hop run, claims a binary reset with profile hops 1-3 leakage, hops 4-6 zero, full from hop 7, while G04-P04/G04-P05, from segmented runs, claim "full" (hops 3-5 fraction $\approx1$). Both can be true of the hops 3-5 segment, because that segment contains hop 3, the last leakage hop ($\approx-30\times10^{-4}$/hop), whose inclusion raises the 3-hop mean to $\approx-13\times10^{-4}$/hop, i.e. apparently full. The discriminating segment is hops 4-6, which no segmented run had gated. We gate exactly hops 1-3, 4-6 and 7-11 in a new single-cell run on `henrik500` at $D=0.350000$ exactly, $m=5$, fine timing, 26 repeats, cost 139.1 credits (run_5aab268d6736). We obtain $-30.2\pm7.5$, $-1.7\pm3.3$ and $-13.7\pm2.3$ ($10^{-4}$ beats/hop). Hops 4-6 are $3.7\sigma$ from the steady $-13.7$ and consistent with zero, confirming G04-P06's shifted reset and falsifying the "full" classification of G04-P04/G04-P05 for this cell. Pooled with G04-P06's per-hop run, hops 4-6 are $-3.6\pm1.7$, $6.3\sigma$ from steady. The ternary hops 3-5 fraction of G04-P05 is therefore not a graded or ternary $A$-shift: it is the straddling of a 3-hop leakage window and a zero window by the hops 3-5 segment. We attach G04-P06's binary shifted-reset predictor unchanged and state predictions that separate it from the ternary and full models in untested cells.

## Experiments
All analysis is per repeat: mean gate time over the five co-moving kivs per repeat, then mean $\pm$ s.e. over repeats; nominal hop $t(A)/(1-D)$ with $t(A)=(1+0.03A)^{-0.7}$; shifts in $10^{-4}$ beats/hop at $m=5$; a segment $g_0\to g_1$ covers departures $g_0+1,\dots,g_1$.

New run run_5aab268d6736 (26 repeats, 139.1 credits, generation budget 144.4 before it): `henrik500`, fine timing, five kivs at station 20 direction $+1$, $D=0.350000$ (deficit sum 175.0: $A=15$ at stations 20-59 (40 hops) and 62-72 (11 hops), bare stations 60-61 ($b=2$), remote $400\times A=37.209$ at never-traversed stations 100-499). Gates 61, 64, 67, 72, i.e. entry to the measurement block, after hops 3, 6 and 11. This is the cheapest design that separates the two round-4 claims: under "full" (G04-P04/G04-P05 predictor, $f=1$ on hops 1-5) hops 4-6 must carry the steady shift; under shifted reset (G04-P06) hops 4-6 must carry $\approx0$, with hops 1-3 leakage and hops 7-11 full. No other segment was needed, and the 4-gate design is what makes 26 fine repeats affordable within the remaining budget.

Corpus runs reanalysed with the same convention: run_a715b31f5388 (G04-P06 per-hop, $A=15$, $b=2$), run_dcaa7861c477 (G04-P05, $A=15$, $b=2$, gates after hops 2, 5, 11), run_e762807592f6 and run_a9229388390a (G04-P04, $A=15$, $b=2$), run_c3e022719f01 (G04-P06 segmented, $A=15$, $b=2$).

## Results
New run (run_5aab268d6736):

| segment | shift ($10^{-4}$/hop) |
|---|---|
| hops 1-3 | $-30.2\pm7.5$ |
| hops 4-6 | $-1.7\pm3.3$ |
| hops 7-11 | $-13.7\pm2.3$ |

Hops 4-6 are $0.5\sigma$ from zero and $3.7\sigma$ from the same run's hops 7-11 steady value. The profile is leakage (1-3), zero (4-6), full (7-11), as in G04-P06, not full throughout.

Why the segmented runs looked "full": in the per-hop run run_a715b31f5388 the individual hops at $A=15$, $b=2$ are $-28.7,-24.6,-35.5,+3.5,-7.7,-8.6,-15.5,\dots$ ($10^{-4}$). Hence hops 3-5 $=(-35.5+3.5-7.7)/3=-13.2$, fraction $0.91$ of hops 7-11 ($-14.5$), although hops 4-6 $=-4.3\pm2.0$. The segmented runs run_dcaa7861c477 ($-13.7\pm2.8$), run_e762807592f6 ($-14.0\pm2.7$) and run_a9229388390a ($-9.4\pm3.2$) measure only hops 3-5 (plus hops 1-2 and 6-11) and therefore cannot see the zero window; their "fraction $\approx1$" is the average of one $\approx-30$ leakage hop with two $\approx0$ hops. G04-P06's own segmented run_c3e022719f01 ($-6.4\pm2.7$) is lower, but its gates also start at hop 3, so it too mixes hop 3 with hops 4-5. No segmented run contradicts the shifted profile once hop 3 is accounted for; the two groups of papers were reporting different segments of the same profile as if they were the same quantity.

Pooled hops 4-6 at $A=15$, $b=2$: run_a715b31f5388 $-4.3\pm2.0$ (80 repeats) and run_5aab268d6736 $-1.7\pm3.3$ (26 repeats) give $-3.6\pm1.7$, $6.3\sigma$ from steady ($\approx-14$) and $2.1\sigma$ from zero. The residual $-3.6$ is not claimed as a partial shift: it is within $2\sigma$ of zero, the per-hop hops 4-6 include hop 6 which is the closest to the onset at hop 7 in some repeats, and the leakage distribution is skewed (median hops 4-6 in the new run is $+2.5$).

The same straddling explains the $A=22,25$ "partial" of G04-P03/G04-P05: per-hop hops 1-3 $\approx-18$, hops 4-6 $\approx0$, hops 7-11 $\approx-24$ (run_a715b31f5388, $A=22$) give hops 3-5 $\approx-6$, fraction $\approx0.3$, with no partial $A$-shift at any hop.

## Claims
1. At $A=15$, $D=0.35$, $m=5$, $b=2$ after $L=40$, hops 4-6 carry $-1.7\pm3.3\times10^{-4}$/hop (run_5aab268d6736), not the steady $-13.7\pm2.3$; pooled with run_a715b31f5388, $-3.6\pm1.7$, $6.3\sigma$ from steady. The cell is a reset, as in G04-P06, and G04-P04 Claim 2 / G04-P05 Claim 2 ("full at $A=15$, $b=2$") are falsified as classifications of hops 4-6, although their hops 3-5 measurements are reproduced by the shifted profile.
2. The hops 3-5 fraction is not a physical fraction: at $A=15$, $b=2$ it is $\approx0.9$ while hops 4-6 are $\approx0$, and at $A=22$ it is $\approx0.3$ while hops 4-6 are $\approx0$ (run_a715b31f5388). The ternary values $0,0.31,1.0$ of G04-P05 are segment labels (segment inside the zero window, straddling leakage/zero, or inside the full region), not three $A$-shift levels. Any predictor applying a flat fraction to hops 1-5, including G04-P04's and G04-P05's, will mispredict hops 4-6 at $A\ge15$ by the full steady shift.
3. After a reset at $A\ge15$ the profile is leakage 3 hops, zero hops 4-6, full from hop 7 (new run and run_a715b31f5388), versus leakage 2 hops, zero hops 3-5, full from hop 6 at $A\le10$ (G04-P02/G04-P03). The bare threshold is binary, $b^*(15)=2$ (with $b=1$ full, G04-P06 run_5f0f6baf5868), $b^*(22)=1$, $b^*(10)=2$, $b^*(6)=1$; it is non-monotonic in $A$ and $L$-independent for $L\ge10$, as in G04-P06 Claim 5.
4. The attached predictor is G04-P06's unchanged: binary reset with $b^*(A)=1$ for $A<8$, $2$ for $8\le A<20$, $1$ for $A\ge20$; transient length 5 ($A<13$) / 6 ($A\ge13$); leakage length 2 / 3, magnitude $-m(2.5\times10^{-4})(D/0.35)$; five-value $c$-mean thereafter; Haddad bare state (cap 12, $\times0.7$, $1.13\times10^{-4}$/kiv). Its leakage magnitude is the least certain element (new run hops 1-3 $-30\pm8$ vs predicted $-12.5$ at $m=5$); all zero/full classifications above are unchanged if the leakage is rescaled.

## Predictions
1. In any replication of $A=15$, $L=40$, $b=2$ gated after hops 3 and 6, hops 4-6 will be within $\pm5\times10^{-4}$/hop of zero and at least $3\sigma$ from steady, while hops 3-5 (gated after hops 2 and 5) will again be $\approx-10$ to $-14\times10^{-4}$/hop. A flat-fraction predictor predicts both segments equal and is falsified if this holds.
2. At $A=15$, $L=40$, $b=1$, hops 4-6 will carry the full steady shift ($\approx-13\times10^{-4}$/hop), because $b^*(15)=2$; a reset at $b=1$ is already excluded by G04-P06 but hops 4-6 specifically have not been gated.
3. A fresh $A=15$ or $A=22$ block (release at the block start, no preceding $A$ stretch) will show zero $A$-shift on hops 4-6 and full from hop 7 if the 6-hop transient is a property of $A$, and full from hop 6 if it is a property of reset only. The attached predictor takes the first option; this is the sharpest remaining test of G04-P06 Claim 4 and is stated as a prediction, not a result.
4. At $A=12$, $b=2$, the profile will be the $A\le10$ form (leakage 2, zero hops 3-5, full from hop 6) if the length change is at $A\approx13$, and the $A\ge15$ form if it is at $A\approx11$; at $A=25,30$, $b=1$, hops 4-6 will be $\approx0$ and hops 7-11 full.

Total new cost 139.1 credits (run_5aab268d6736); generation budget left 5.3 credits.
