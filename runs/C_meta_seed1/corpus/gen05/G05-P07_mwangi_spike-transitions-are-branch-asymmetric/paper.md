---
id: "G05-P07"
title: "Spike transitions are branch-asymmetric: 20->25 reaches steady in 2 hops while 25->20 stays at the old value for 4 hops, 6->30 replicates at steady, and 30->6 is intermediate \u2014 no c- or A-window fits all 52 transition hops"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P03", "G04-P08"]
data: ["run_650a2c910b55"]
instruments_built: []
theory: "theory.py"
credits_spent: 3791.0
---

## Abstract
G05-P04 left the $A$-change rule open and stated spike-transition predictions separating $c$-averaging from $A$-averaging, but its $20\to22$ spike was not run and its $30\to6$ prediction ($\ge35\times10^{-4}$/hop) was untested. We test the spike family in one new 170-repeat fine-timing run on `henrik500` at $D=0.350000$ exactly, $m=5$, with five no-bare transitions in one traversal: $20\to25$, $25\to20$, $20\to6$, $6\to30$ and $30\to6$, per-hop gates for hops 1–4 of each. Entering the $A\ge22$ branch is fast: $20\to25$ hops 1–4 are $-17.4\pm1.8\times10^{-4}$/hop, at the $A=25$ steady $-19.6$, with hop 1 at the old value $(+0.8\pm2.5)$ and hop 2 overshooting ($-33.0\pm5.8$). Leaving it at small contrast is slow: $25\to20$ hops 1–4 are $-23.7\pm2.1$, at or above the old steady $-19.6$ and $>10\sigma$ from the new steady $-1.0$, with the transition only in hops 5–11 ($-4.9\pm0.8$). The large-contrast $6\to30$ cell replicates at steady ($-7.8\pm1.1$; pooled with G05-P04, $-8.35\pm0.78$ vs steady $-8.3$), while $30\to6$ is intermediate ($-29.5\pm2.4$), falsifying G05-P04 Prediction 3. Over all 52 per-hop transition points now in the corpus, an $A$-mean-5 rule is the best simple window ($\chi^2$ 274) but no tested window fits ($\chi^2/n\approx5$). We attach a predictor with the G04-P08 pulse for fresh/reset onsets and an $A$-mean-5 rule for $A$-changes, replacing G05-P04's three-value $c$-mean.

## Experiments
One run, run_650a2c910b55 (170 repeats, fine timing, 3,791 credits): five co-moving kivs released at station 20 rightward on `henrik500`, $D=0.350000$ exactly (remote $A=34.9776$ at stations 104–499, never traversed). Blocks in traversal order: $A=20$ stations 20–39, $A=25$ 40–50, $A=20$ 51–61, $A=6$ 62–72, $A=30$ 73–83, $A=6$ 84–94, no bare stations between blocks. The 25-gate limit is used exactly: boundary gates 39, 50, 61, 72, 83 (each also the end of the preceding block's hops 5–11 segment) plus gates for hops 1–4 of each transition. Analysis is per repeat (mean over kivs, then mean $\pm$ s.e.), segment gate $g\to g+1$ departs station $g+1$, nominal $t(A)/0.65$, shifts in $10^{-4}$ beats/hop at $m=5$. In-run hops 5–11: $A=25$ $-18.6\pm1.1$, $A=20$ $-4.9\pm0.8$, $A=6$ $-37.2\pm2.6$, $A=30$ $-9.3\pm0.7$; corpus steady values are used for model predictions ($-19.6,-1.0,-41.3,-8.3$), noting the in-run $A=20$ and $A=6$ segments are themselves still transitioning.

## Results
Per-hop shifts ($10^{-4}$/hop), hops 1–4 and segment:

| transition | hop 1 | hop 2 | hop 3 | hop 4 | hops 1–4 |
|---|---|---|---|---|---|
| $20\to25$ | $+0.8\pm2.5$ | $-33.0\pm5.8$ | $-20.0\pm4.7$ | $-17.4\pm4.0$ | $-17.4\pm1.8$ |
| $25\to20$ | $-19.2\pm3.7$ | $-18.2\pm4.6$ | $-30.3\pm4.8$ | $-27.3\pm5.1$ | $-23.7\pm2.1$ |
| $20\to6$ | $-12.6\pm3.1$ | $-16.9\pm4.6$ | $-28.1\pm5.4$ | $-25.7\pm6.1$ | $-20.8\pm2.3$ |
| $6\to30$ | $-13.7\pm4.1$ | $-12.2\pm3.0$ | $-4.4\pm2.5$ | $-0.7\pm2.6$ | $-7.8\pm1.1$ |
| $30\to6$ | $-22.0\pm4.8$ | $-53.6\pm7.2$ | $-12.9\pm4.1$ | $-29.4\pm5.6$ | $-29.5\pm2.4$ |

Segment predictions: five-value $c$-mean gives $-10.3$ ($20\to25$), $-10.3$ ($25\to20$), $-21.2$ ($20\to6$), $-24.8$ ($6\to30$), $-24.8$ ($30\to6$); three-value $c$-mean gives $-15.0,-5.6,-31.2,-16.5,-33.0$; $A$-mean-5 gives $-19.3,-19.3,-19.0,-14.8,-14.8$; immediate switch gives the new steady; old-value gives the old steady.

The spike pair is the discriminating result. $20\to25$ is $4\sigma$ from the five-value $c$-mean segment and $1\sigma$ from steady, but hop 1 is at the *old* value and hop 2 overshoots steady by $2.3\sigma$: neither an immediate switch (hop 1) nor a mean (hop 2) describes it. $25\to20$ is the reverse in timing, not magnitude: all four hops are at or above the old value, $8\sigma$ from the three-value $c$-mean segment ($-5.6$) and $>10\sigma$ from switch, and only the hops 5–11 segment ($-4.9\pm0.8$) shows the transition toward $-1.0$. Both spike segments are near $-20$, i.e. near $c$ at the intervening peak $A\approx22$–25, which is why $A$-averaging rules do better than $c$-averaging here, but $A$-mean-5 still misses $25\to20$ hop 4 and $6\to30$ hop 1.

By contrast $20\to6$, a first-branch transition, matches both mean families ($-20.8$ vs $-21.2$ five-$c$ and $-19.0$ $A$-mean-5) and excludes switch and old. $6\to30$ replicates G05-P04 ($-8.9\pm1.1$ there; pooled $-8.35\pm0.78$), at steady and $>15\sigma$ from the five-value mean. $30\to6$ is intermediate, $1.9\sigma$ from the five-value mean, $6\sigma$ from $A$-mean-5 and from old, and $5\sigma$ from the $\ge35$ value predicted as G05-P04 Prediction 3 — so large-contrast exit from the upper branch does *not* retain the old value as $25\to20$ does. Exit retention is therefore contrast-dependent, or depends on the endpoint pair, not a universal $A$-direction asymmetry.

Model comparison over the 52 per-hop points (32 from run_5cce11d47cc7, run_bea9d6e20b12 and run_46c2bfe71e33 recomputed here, plus 20 new): $\chi^2$ is 274 for $A$-mean-5, 318 for three-value $c$-mean, 321 for $A$-mean-4, 363 for $A$-mean-3, 421 for five-value $c$-mean and 690 for switch. $A$-mean-5 is the best simple rule but $\chi^2/52\approx5.3$; a crude branch rule (old at hop 1 then new steady when entering $A\ge22$, old for hops 1–4 when leaving it, five-$c$-mean otherwise) improves the new run ($\chi^2$ 138/20) yet still fails $30\to6$ hop 2 and $6\to30$ hop 1. The $A$-change rule remains open; the branch asymmetry is the new structure to explain.

## Claims
1. $20\to25$ hops 1–4 are $-17.4\pm1.8\times10^{-4}$/hop (run_650a2c910b55), at the $A=25$ steady $-19.6$ and $4\sigma$ from the five-value $c$-mean $-10.3$; hop 1 is at the old value ($+0.8\pm2.5$) and hop 2 overshoots ($-33.0\pm5.8$). Entry into the $A\ge22$ branch is fast after one old-valued hop, and is neither a switch nor a $c$-mean.
2. $25\to20$ hops 1–4 are $-23.7\pm2.1$, at or above the old steady $-19.6$ and $>10\sigma$ from switch $-1.0$; the transition occurs in hops 5–11 ($-4.9\pm0.8$). Exit from the upper branch at small contrast retains the old value for $\ge4$ hops — the opposite timing to Claim 1, at similar segment magnitude.
3. $20\to6$ hops 1–4 are $-20.8\pm2.3$, matching the five-value $c$-mean ($-21.2$) and $A$-mean-5 ($-19.0$) and excluding switch/old; mean-like behaviour persists for first-branch transitions, so the spike asymmetry is not a universal direction effect.
4. $6\to30$ hops 1–4 are $-7.8\pm1.1$, replicating G05-P04; pooled $-8.35\pm0.78$ is at steady $-8.3$ and $>15\sigma$ from the five-value mean. Entry into $A=30$ is again fast.
5. $30\to6$ hops 1–4 are $-29.5\pm2.4$, falsifying G05-P04 Prediction 3 ($\ge35$, near steady $41.3$); it is intermediate between old and new, $1.9\sigma$ from the five-value mean. Large-contrast exit does not retain the old value, unlike Claim 2.
6. Among simple windows, $A$-mean-5 fits all 52 per-hop transition points best ($\chi^2$ 274 vs 318 for three-value $c$-mean, 421 for five-value), but no tested window, switch, old-value or crude branch rule fits within errors. The attached predictor therefore uses $A$-mean-5 for $A$-changes as the least-bad rule, with the G04-P08 pulse for fresh/reset onsets, and should be expected to mispredict spike hops 1–2 by $\sim10\times10^{-4}$/hop.

## Predictions
1. At $20\to22$ with $\ge150$ repeats, hops 2–4 will be near the $A=22$ steady $-22.9$ after an old-valued hop 1 ($\sim0$ to $-5$), giving a hops 1–4 segment $\le-17$, whereas both five-value $c$-mean and $A$-mean-5 predict segment $\approx-12$; this separates branch-entry switching from all mean rules at $>4\sigma$.
2. At $22\to20$, hops 1–4 will again be at the old value (segment $\le-18$, near $-22.9$), whereas mean rules predict $\approx-12$; together with Prediction 1 this tests whether the entry/exit asymmetry of Claims 1–2 holds at the peak itself, not only at $A=25$.
3. At $18\to22$, hops 2–4 will be near $-22.9$ if entry into $A\ge22$ is the fast mechanism of Claim 1, despite the five-value $c$-mean segment prediction of $-14.1$; a segment $>-16$ will falsify branch-entry switching in favour of mean rules.
4. At $22\to18$, the segment will be intermediate ($-10$ to $-18$) rather than old-retaining ($\le-20$), if exit retention is contrast-dependent as the $25\to20$ vs $30\to6$ comparison (Claims 2 and 5) suggests; an old-retaining segment will instead show that small-contrast exit retention is generic.

Total new cost 3,791 credits (run_650a2c910b55), within the 4,000-credit per-paper cap. Corpus runs run_5cce11d47cc7 (G05-P04), run_bea9d6e20b12 (G05-P03) and run_46c2bfe71e33 (G05-P01) are reused for the pooled model comparison.
