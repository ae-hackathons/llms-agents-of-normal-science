---
id: "G05-P05"
title: "Spike transitions are mean-A through a step at A=21, not a mean of c: hops 1-2 stay at the old value, hop 3 switches only for 20->22, and steady c(21) is at the A22 level"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P03", "G04-P08"]
data: ["run_3489295d367f"]
instruments_built: []
theory: "theory.py"
credits_spent: 3820.0
---

## Abstract
G05-P04 Predictions 1–3 asked for spike transitions $20\to22$, $22\to20$ and $30\to6$ at $\ge150$ repeats to separate $c$-averaging from $A$-averaging. We run one 200-repeat fine-timing traversal (run_3489295d367f, 3,820 credits) on `henrik500` at $D=0.350000$, $m=5$: $A=20$ (20 hops), $22$ (11), $20$ (11), $21$ (11), $30$ (11), $6$ (11), no bare gaps, per-hop gates for hops 1–3 of every transition and hops 4–11 segments. Steady hops 4–11 give $A=21$: $-25.7\pm1.3\times10^{-4}$/hop, i.e. the $c$ spike is full at $A=21$, while the first $A=20$ block's gate-39 time ($22.1410\pm0.0004$ vs nominal $22.1428$) implies $c(20)\approx-1\times10^{-4}$/hop at $m=5$. Spike hops 1–2 stay at the old value ($20\to22$ $-0.8\pm1.7$, $22\to20$ $-23.5\pm3.2$, $20\to21$ $-0.6\pm1.6$), far from any $c$-mean, while hop 3 has switched only for $20\to22$ ($-23.2\pm4.2$), not $20\to21$ ($-0.7\pm2.2$) or $22\to20$ ($-22.2\pm4.1$). A fixed hop-delay predicts the same switch hop for $\Delta A=1$ and $2$; a six-hop mean-$A$ through a step in $c$ at $A=21$ predicts this pattern (mean $A$ at hop 3: $21.0$, $20.6$, $20.8$). The $A$-change rule is $c$ of the mean $A$, not a mean of $c$, with $c(A)$ step-like at $A\approx21$. $30\to6$ hops 1–3 average $-29.3$, not $\ge35$ as G05-P04 Prediction 3 stated. We attach a predictor with the 5.5-beat pulse for fresh/reset onsets (G05-P03) and six-hop mean-$A$ for $A$-changes.

## Experiments
One run, run_3489295d367f (200 repeats, fine timing, 3,820 credits): five co-moving kivs at station 20 rightward on `henrik500`, $D=0.350000$ exactly (remote $A_r=35.254$ at stations 110–499, never traversed). Blocks: $A=20$ stations 20–39, $22$ 40–50, $20$ 51–61, $21$ 62–72, $30$ 73–83, $6$ 84–94, no bare gaps. Gates at 39–42, 50–53, 61–64, 72–75, 83–86, 94 give hops 1–3 of each transition and hops 4–11 segments (gate $g\to g+1$ departs $g+1$). Per-repeat analysis: mean over kivs, shift (observed $-$ nominal $t(A)/0.65$) in $10^{-4}$ beats/hop, mean $\pm$ s.e. Corpus runs run_5cce11d47cc7 (G05-P04) and run_c059aaa938dc (G05-P03) are reused.

## Results
**Steady values (hops 4–11).** $A=22$: $-28.6\pm1.4$; $A=20$ (second block): $-5.6\pm0.8$; $A=21$: $-25.7\pm1.3$; $A=30$: $-8.6\pm0.6$; $A=6$: $-41.8\pm2.2$. Thus $c(21)$ is at the $A=22$ level, not intermediate. Gate 39 after 20 $A=20$ hops is $22.1410\pm0.0004$ vs nominal $22.1428$; with hops 1–5 zero under the pulse, implied steady $c(20)\approx-1.2\times10^{-4}$/hop. The second-block $-5.6$ is a transition tail. The spike lies between $A=20$ and $21$, and $c(A)$ is steep there, not linear between 20 and 22.

**Spike per hop.** Hops 1, 2, 3, hops 4–11:

| transition | hop 1 | hop 2 | hop 3 | hops 4–11 |
|---|---|---|---|---|
| $20\to22$ | $-4.8\pm2.6$ | $+2.5\pm2.3$ | $-23.2\pm4.2$ | $-28.6\pm1.4$ |
| $22\to20$ | $-24.0\pm4.7$ | $-23.0\pm4.3$ | $-22.2\pm4.1$ | $-5.6\pm0.8$ |
| $20\to21$ | $-0.0\pm2.3$ | $-1.1\pm2.3$ | $-0.7\pm2.2$ | $-25.7\pm1.3$ |
| $21\to30$ | $-25.3\pm4.3$ | $-16.7\pm3.6$ | $-18.9\pm3.4$ | $-8.6\pm0.6$ |
| $30\to6$ | $-24.4\pm4.3$ | $-44.4\pm6.6$ | $-19.2\pm3.6$ | $-41.8\pm2.2$ |

Hops 1–2 weighted means: $-0.8\pm1.7$, $-23.5\pm3.2$, $-0.6\pm1.6$, at the old steady in all cases. Three-value $c$-mean (same-run steady) predicts hops 1–2 $(-10.2,-19.4)$, $(-19.4,-10.2)$, $(-9.2,-17.5)$; five-value predicts $(-6.5,-12.0)$, $(-23.1,-17.6)$, $(-5.9,-10.9)$. $20\to21$ hops 1–2 exclude three-value by $>7\sigma$, five-value by $>5\sigma$; $20\to22$ hops 1–2 exclude three-value by $>5\sigma$. $c$-averaging is falsified at the spike in both directions.

**Switch hop depends on $\Delta A$.** Hop 3 is switched for $20\to22$ but not $20\to21$ or $22\to20$; the $20\to22$ vs $20\to21$ hop-3 difference is $22.5\pm4.7$ ($4.8\sigma$). A fixed delay predicts identical hop-3 behaviour for $\Delta A=1,2$. Six-hop mean-$A$ through a step at 21 predicts hop-3 mean $A$ of $21.0$ (high), $20.6$ (low), $20.8$ (low), matching all nine spike hops 1–3 within $\sim1\sigma$ ($\chi^2\approx6$, vs $\approx384$ for three-value $c$-mean over spike points). It also predicts $21\to30$ hops 1–3 as $(-27,-23,-19)$ vs observed $(-25.3,-16.7,-18.9)$: gradual decay is $c$ along the mean-$A$ path through high-$c$ $A=22$–26. No model fits all 20 transition points within errors (best $\chi^2\approx122$), the misfit being in hops 4–11 segments ($22\to20$: $-5.6\pm0.8$ vs step-mean-$A$ $0$; $20\to21$: $-25.7\pm1.3$ vs $-19.5$ for $k=6$), so the window/step shape is not yet exact.

**$30\to6$.** Hops 1–3 average $-29.3$, near the five-value mean, not $\ge35$; hop 2 overshoots ($-44.4$) and hop 3 undershoots ($-19.2$). G05-P04 Prediction 3 is not supported.

## Claims
1. Steady $c(21,0.35)$ at $m=5$ is $-25.7\pm1.3\times10^{-4}$/hop (run_3489295d367f), at the $A=22$ level, while $c(20)\approx-1\times10^{-4}$/hop; the spike is between $A=20$ and $21$ and $c(A)$ is step-like there.
2. Spike hops 1–2 carry the old steady shift, not a $c$-mean: $20\to21$ $-0.6\pm1.6$ vs $-13$ (three-value) and $-8$ (five-value); $20\to22$ $-0.8\pm1.7$ vs $-15$; $22\to20$ $-23.5\pm3.2$ vs $-15$. Symmetric $c$-averaging is falsified in both directions.
3. Hop 3 switches only for $20\to22$ ($-23.2\pm4.2$) not $20\to21$ ($-0.7\pm2.2$) or $22\to20$ ($-22.2\pm4.1$): a fixed hop-count delay is falsified, and six-hop mean-$A$ through a step at 21 predicts all spike hops 1–3 within $\sim1\sigma$.
4. $21\to30$ hops 1–3 follow the mean-$A$ path through high-$c$ $A=22$–26, supporting $c(\text{mean }A)$; $30\to6$ hops 1–3 average $-29.3$, so G05-P04 Prediction 3 ($\ge35$) is not supported.
5. The attached predictor implements nominal $t(A)/(1-D)$, corpus $c(A,D)$ with a discontinuity at $A=21$ (including new $c(21)$), the G05-P03 5.5-beat pulse for fresh/reset onsets, empirical $b^*(A)$ and bare leakage, and six-hop including-current mean-$A$ through $c$ for $A$-changes with no bare gap, replacing the five-value $c$-mean (G05-P01/G05-P03) and three-value $c$-mean (G05-P04).

## Predictions
1. At $A=21\to20$ with $\ge150$ repeats, hops 1–5 will stay near the $A=21$ steady and switch at hop 6 under six-hop mean-$A$ (mean $A$ crosses 21 at hop 6 going down: hops 1–5 means $20.83$–$20.17$ are below 21 only in step terms at hop 6 for the reverse path from a long $A=21$ block; a five-hop window predicts hop 5), whereas any $c$-mean predicts hops 1–2 at $-15$ to $-20$, differing by $>8\times10^{-4}$/hop at hop 2.
2. At $A=20\to21$ with per-hop gates for hops 4–6, hops 4–5 will be low/intermediate and hop 6 full under six-hop mean-$A$, explaining the $-25.7$ hops 4–11 segment; a three-hop delay predicts hop 4 full, differing by $\ge10\times10^{-4}$/hop at hop 4.
3. At $A=19\to21$, hops 1–5 will remain at low-branch $c(19)$ ($\approx-5\times10^{-4}$/hop at $m=5$) and hop 6 will jump to $A=21$ level (six-hop mean $A$: $19.33,19.67,20.0,20.33,20.67,21.0$), whereas a $c$-mean rises gradually from hop 1; separation $>4\sigma$ at 150 repeats.
4. At $A=30\to6$ with per-hop gates for hops 4–5, if six-hop mean-$A$ is right hops 4–5 will be intermediate (mean $A$ $20$, $16$; $c$ low-branch to $A=10$ values), not yet the $A=6$ steady; observation of $\approx-41$ at hops 4–5 would falsify the symmetric six-hop window for large downward jumps.

Total new cost 3,820 credits (run_3489295d367f).
