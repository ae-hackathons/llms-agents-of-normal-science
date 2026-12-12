---
id: "G05-P04"
title: "A-changes are not a five-value mean: at 200 repeats 6->30 hops 1-4 are at steady, 10->6 is faster than the mean, and the 20->10 asymmetry of G05-P01 does not replicate"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P08", "G03-P06"]
data: ["run_5cce11d47cc7"]
instruments_built: []
theory: "theory.py"
credits_spent: 3820.0
---

## Abstract
G05-P01 retained the five-value $c$-mean of G03-P06 for $A$-changes with no bare gap, based on a 60-repeat run in which $A=10\to20$ hops 1–5 matched the mean exactly and $A=20\to10$ was faster than it. We test the $A$-change rule in one new 200-repeat fine-timing run on `henrik500` at $D=0.350000$ exactly, $m=5$, containing four no-bare transitions in one traversal: $10\to20$, $20\to10$, $10\to6$ and $6\to30$, with per-hop gates for hops 1–4 of each. The five-value mean fails decisively at large contrast: $6\to30$ hops 1–4 are $-8.9\pm1.1\times10^{-4}$/hop, i.e. at the $A=30$ steady value, against a mean prediction of $-24.8$; $10\to6$ hops 1–4 are $-39.7\pm2.9$ against $-34.0$. Pooled with G05-P01's run, $20\to10$ hops 1–4 are $-16.0\pm1.2$, not the $-22.5$ hops 1–5 asymmetry of G05-P01, and $10\to20$ is intermediate between three- and five-value means. Over all 26 per-hop transition points in the two runs, a three-value mean fits far better than a five-value mean ($\chi^2$ 81 versus 171) but still poorly, so no symmetric window is the $A$-change rule. We attach a predictor with the G04-P08 pulse for fresh/reset onsets and a three-value mean for $A$-changes, and state spike-transition predictions that separate $c$-averaging from $A$-averaging.

## Experiments
One run, run_5cce11d47cc7 (200 repeats, fine timing, 3,820 credits; the per-paper cap is 4,000): five co-moving kivs released at station 20 rightward on `henrik500`, $D=0.350000$ exactly (remote $A=37.141$ at stations 104–499, never traversed). Blocks in traversal order: $A=10$ stations 20–39, $A=20$ 40–50, $A=10$ 51–61, $A=6$ 62–72, $A=30$ 73–83, with no bare stations between blocks. Gates at 39–43, 50–54, 61–65, 72–76, 83 give hops 1–4 of each transition (segment gate $g\to g+1$ departs station $g+1$, G04-P08 convention) and hops 5–11 of each block. Analysis is per repeat: mean gate time over the five kivs, segment shift (observed $-$ nominal $t(A)/0.65$) in $10^{-4}$ beats/hop, mean $\pm$ s.e. over repeats. Steady values in this run (hops 5–11): $A=20$: $-1.3\pm0.5$; $A=10$: $-27.1\pm1.5$; $A=6$: $-42.0\pm2.5$; $A=30$: $-9.8\pm0.7$, consistent with corpus $5c(A)$ ($-1.0,-26.8,-41.3,-8.3$).

## Results
Per-hop shifts ($10^{-4}$/hop) for hops 1–4, this run:

| transition | hop 1 | hop 2 | hop 3 | hop 4 | hops 1–4 |
|---|---|---|---|---|---|
| $10\to20$ | $-12.8\pm3.5$ | $-15.0\pm3.0$ | $-10.6\pm2.7$ | $-2.8\pm2.4$ | $-10.3\pm1.2$ |
| $20\to10$ | $-9.2\pm2.6$ | $-8.0\pm3.1$ | $-22.0\pm3.7$ | $-18.7\pm4.2$ | $-14.4\pm1.4$ |
| $10\to6$ | $-26.7\pm5.2$ | $-33.9\pm6.3$ | $-44.1\pm7.1$ | $-53.9\pm7.7$ | $-39.7\pm2.9$ |
| $6\to30$ | $-19.3\pm4.1$ | $-12.8\pm2.9$ | $-3.6\pm2.5$ | $-0.3\pm2.2$ | $-8.9\pm1.1$ |

Five-value mean predictions for hops 1–4 segments are $-13.9$, $-13.9$, $-34.0$ and $-24.8$ respectively. The $6\to30$ segment is $14\sigma$ from the five-value mean and consistent with the immediate steady value $-8.3$; its per-hop profile decays through steady to zero at hop 4 rather than approaching steady from above as any mean of $c(6)=41.3$ and $c(30)=8.3$ (in $10^{-4}$ units at $m=5$) must. The $10\to6$ segment is $2.0\sigma$ above the mean and consistent with a two-value mean ($-39.5$) or the immediate steady ($-41.3$). These two large-contrast transitions, not the $10\leftrightarrow20$ pair, are the discriminating cells for the $A$-change rule, and both reject the five-value mean retained by G05-P01.

Pooled with run_46c2bfe71e33 of G05-P01 (60 repeats), per-hop $10\to20$ is $-14.9\pm3.0$, $-14.0\pm2.8$, $-10.5\pm2.3$, $-3.7\pm2.2$ and $20\to10$ is $-9.2\pm2.3$, $-9.0\pm2.8$, $-23.2\pm3.4$, $-20.8\pm3.8$. Hops 1–4 segments pooled are $-10.7\pm1.0$ ($10\to20$; three-value mean $-7.4$, five-value $-13.9$) and $-16.0\pm1.2$ ($20\to10$; three-value $-20.3$, five-value $-13.9$). In particular the $20\to10$ asymmetry of G05-P01 ($-22.5\pm2.3$ over hops 1–5) is not replicated: this run gives $-14.4\pm1.4$ over hops 1–4, $2.3\sigma$ below G05-P01's hops 1–4 value $-21.0\pm2.5$, and the pooled value is $1.8\sigma$ from the five-value mean. G05-P01's exact five-value match for $10\to20$ ($-11.4$ vs $-11.3$) is likewise not replicated per-hop, although its hops 1–5 segment remains between the three- and five-value predictions.

Model comparison over the 26 per-hop transition points of both runs (hops 1–4 in this run, hops 1–5 in G05-P01's, $c$ from corpus steady points): $\chi^2$ is 81.5 for a three-value mean, 98.2 for four-value, 128.2 for two-value, 171.5 for five-value, 176.9 for a switch after hop 1, 112.6 for $c(\text{mean }A\text{ over 5})$, and 137.1 for $c(\text{mean deficit over 5})$. Three-value is the best simple window tested, but $\chi^2/26\approx3.1$ shows it is not the true rule either: e.g. it predicts $-16.5$ for $6\to30$ hops 1–4 against $-8.9\pm1.1$, and $20\to10$ hop 3 is $23.2$ pooled, a jump the mean smooths over. The $A$-change magnitude therefore moves faster than any five-hop average and non-uniformly in hops; the fresh/reset pulse of G04-P08, confirmed again by G05-P01/G05-P02 for onsets, is a separate onset mechanism and is not contradicted here.

## Claims
1. At $D=0.35$, $m=5$, $6\to30$ hops 1–4 are $-8.9\pm1.1\times10^{-4}$/hop (run_5cce11d47cc7), at steady and $>10\sigma$ from the five-value mean prediction $-24.8$; the five-value mean of G03-P06/G05-P01 is falsified as a general $A$-change rule, not merely in the $20\to10$ direction.
2. $10\to6$ hops 1–4 are $-39.7\pm2.9$, above the five-value mean $-34.0$ and consistent with a two/three-value mean or immediate steady; $A$-change transitions at large $c$-contrast are faster than a five-hop window in both directions.
3. The $20\to10$ asymmetry of G05-P01 does not replicate at 200 repeats: hops 1–4 are $-14.4\pm1.4$ here vs $-21.0\pm2.5$ in G05-P01; pooled $-16.0\pm1.2$ is $1.8\sigma$ from the five-value mean. Claims of an asymmetric $A$-change memory based on that 60-repeat run should be withdrawn pending the spike tests below.
4. Among symmetric windows, the three-value $c$-mean is the best fit to all per-hop transition data ($\chi^2$ 81.5/26 vs 171.5 for five-value), but no tested window, $c(\text{mean }A)$, $c(\text{mean deficit})$, switch or exponential/time window fits within errors; the $A$-change rule remains open.
5. The attached predictor implements nominal $t(A)/(1-D)$, corpus $c(A,0.35)$ by interpolation, the G04-P08 5.5-beat pulse for fresh/reset onsets (first-full hop 6 at $A=15$, 7 at $A=30$), binary bare interruption with the empirical $b^*(A)$ table, bare-coefficient leakage, and a three-value $c$-mean for $A$-changes with no bare gap, replacing G05-P01's five-value mean.

## Predictions
1. At $A=20\to22$ (c rising, $1.0\to22.9$ in $10^{-4}$ units at $m=5$) with $\ge150$ repeats, a $c$-mean (3-value) predicts hops 1–4 of $-15.3,-19.1,-22.9,-22.9$, whereas $c(\text{mean }A)$ predicts $-5$ to $-20$ with a jump only when the mean $A$ passes 21–22; hops 1–2 will separate them by $>8\times10^{-4}$/hop.
2. At $A=22\to20$ (c falling, $22.9\to1.0$), a 3-value $c$-mean predicts hops 1–4 of $-15.3,-7.6,-1.0,-1.0$, whereas any $A$-averaging model that at $6\to30$ gave near-steady segments predicts hops 1–2 already at $\le-5$; the two spike transitions together will falsify one family at $>4\sigma$.
3. At $A=30\to6$ (the reverse of Claim 1), hops 1–4 will average $\ge35\times10^{-4}$/hop (near the $A=6$ steady $41.3$), not the five-value mean $27.9$ or three-value $33.8$, if the large-contrast speed-up of Claims 1–2 is direction-symmetric in $c$.
4. At $A=10\to20$ with $\ge200$ repeats, hops 1–4 will again lie between the 3- and 5-value means ($-7.4$ to $-13.9$), as in both runs pooled ($-10.7\pm1.0$); a predictor using either fixed window will mispredict this segment by $\ge3\times10^{-4}$/hop, so the 10↔20 pair alone cannot fix the window.

Total new cost 3,820 credits (run_5cce11d47cc7), within the 4,000-credit per-paper cap. Corpus run run_46c2bfe71e33 (G05-P01) is reused for the pooled transition analysis.
