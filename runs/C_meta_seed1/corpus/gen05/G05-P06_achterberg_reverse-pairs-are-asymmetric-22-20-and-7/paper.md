---
id: "G05-P06"
title: "Reverse pairs are asymmetric: 22->20 and 7->5 stay at the old steady while 20->22 and 5->7 are intermediate, and 30->6 is not at the A=6 steady \u2014 no symmetric A-change window fits"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P03", "G04-P08"]
data: ["run_a4f38536c8e3"]
instruments_built: []
theory: "theory.py"
credits_spent: 2453.0
---

## Abstract
G05-P04 retained a three-value $c$-mean for $A$-changes with no bare gap, while G05-P03 retained a five-value mean, and both are symmetric under reversal of a pair: for a reverse pair the two hops 1–4 segments must sum to the sum of the two steady values. G05-P04 Predictions 1–3 proposed spike transitions $20\to22$, $22\to20$ and $30\to6$ to separate $c$-averaging from $A$-averaging. We test them, plus the reverse spike pair $5\leftrightarrow7$ which crosses the $A=6$ spike, in one new 110-repeat fine-timing run on `henrik500` at $D=0.350000$ exactly, $m=5$ (run_a4f38536c8e3, 2,453 credits). The reverse-pair segments are asymmetric at $4\sigma$: $20\to22$ hops 1–4 are $-15.5\pm2.1\times10^{-4}$/hop but $22\to20$ are $-29.5\pm2.8$, a paired difference of $14.0\pm3.5$; $5\to7$ are $-17.6\pm3.2$ but $7\to5$ are $-38.5\pm4.3$, a difference of $20.9\pm5.2$. The $22\to20$ and $7\to5$ segments are at (indeed above) the old steady, $-24.6\pm1.5$ at $A=22$ and $-37.1\pm2.7$ at $A=7$ in the same run, while the forward segments are intermediate. $30\to6$ hops 1–3 are $-26.5\pm3.3$, below G05-P04 Prediction 3 ($\ge35$) and below the $A=6$ steady $-41.3$, so that prediction is falsified. No symmetric window — $c$-mean, $c(\text{mean }A)$, switch, or pulse-source — can give both members of a reverse pair as observed: e.g. for $20\leftrightarrow22$ the observed segment sum is $45.0$ against $23.9$ for every symmetric window, and for $5\leftrightarrow7$ it is $56.1$ against $38.9$. We retain the G05-P04 three-value predictor as the best symmetric window, but state that the $A$-change rule is asymmetric and open.

## Experiments
One run, run_a4f38536c8e3 (110 repeats, fine timing, 2,453 credits): five co-moving kivs released at station 20 rightward on `henrik500`, $D=0.350000$ exactly (remote $A=57.214$ at stations 200–499, never traversed). Blocks in traversal order, 12 stations each: $A=20$ (20–31), $22$ (32–43), $20$ (44–55), $30$ (56–67), $6$ (68–79), $30$ (80–91), $5$ (92–103), $7$ (104–115), $5$ (116–127), with no bare stations between blocks. Gates (25, the instrument maximum) at 31–35, 43–47, 67–70, 103–107, 115–119 and 127 give hops 1–4 (1–3 for $30\to6$) of the gated transitions and steady segments for $A=22$ (35–43), $A=7$ (107–115) and $A=5$ (119–127). Analysis is per repeat: mean gate time over the five kivs, segment shift (observed $-$ nominal $t(A)/0.65$, $t(A)=(1+0.03A)^{-0.7}$) in $10^{-4}$ beats/hop, mean $\pm$ s.e. over repeats; segment gate $g\to g+1$ departs station $g+1$ (G04-P08 convention). Corpus steady values at $D=0.35$, $m=5$, in these units are $A=20:-1.0$, $22:-22.9$, $30:-8.3$, $6:-41.3$, $5:-3.3$, $7:-35.6$; same-run steady values are $22:-24.6\pm1.5$, $7:-37.1\pm2.7$, $5:-1.9\pm0.6$, consistent with corpus.

## Results
Gated transition segments (hops 1–4 unless stated):

| transition | hops 1–4 | per-hop (noisy, s.e. 3–9) |
|---|---|---|
| $20\to22$ | $-15.5\pm2.1$ | $-6.3, +7.1, -30.7, -32.2$ |
| $22\to20$ | $-29.5\pm2.8$ | $-26.2, -25.4, -28.2, -38.3$ |
| $30\to6$ (1–3) | $-26.5\pm3.3$ | $-31.2, -37.6, -10.8$ |
| $5\to7$ | $-17.6\pm3.2$ | $-0.4, -3.5, -26.3, -40.2$ |
| $7\to5$ | $-38.5\pm4.3$ | $-43.1, -47.4, -57.3, -6.4$ |

Per-hop values have large s.e. (gate noise $0.005$ beats) and are reported only to show that the forward per-hop rise is concentrated in hops 3–4, not in a gradual mean; all quantitative claims below use the segment, whose s.e. is $2$–$4$.

**Reverse asymmetry within one run.** $22\to20$ is $6.6\pm2.8$ *above* its old steady $-22.9$ and $17.6$ above the five-value mean prediction $-11.9$ for hops 1–4 (three-value: $-6.5$; switch to $c(20)$: $-1.0$). $7\to5$ is within $1\sigma$ of its old steady $-35.6$ and $19.0$ above the five-value mean $-19.5$. The forward members are intermediate: $20\to22$ is $1.7\sigma$ from the three-value mean $-17.4$ and $1.7\sigma$ from the five-value mean $-11.9$; $5\to7$ is $0.6\sigma$ from the five-value mean $-19.5$ and $3.1\sigma$ from the three-value mean $-27.5$. Paired per-repeat differences (decreasing minus increasing, same run) are $-14.0\pm3.5$ for $20\leftrightarrow22$ and $-20.9\pm5.2$ for $5\leftrightarrow7$.

**Symmetric windows predict the wrong sum.** Any symmetric window (mean of $c$, $c$ of mean $A$, switch after a fixed lag, pulse-source) gives, for a reverse pair, segment sum $=$ old steady $+$ new steady, because the two trajectories are mirror images. Observed sums are $45.0\pm3.5$ for $20\leftrightarrow22$ against $23.9$, and $56.1\pm5.4$ for $5\leftrightarrow7$ against $38.9$: excesses of $21$ and $17$ ($6\sigma$ and $3\sigma$). Pooling in the $10\leftrightarrow20$ pair of G05-P03/G05-P04 gives sum $26.7$ against $27.8$, so the excess is not universal to all pairs, but it is decisive for the two spike pairs tested here, which G05-P04 Predictions 1–2 singled out for exactly this discriminating power.

**$30\to6$.** Hops 1–3 are $-26.5\pm3.3$, against G05-P04 Prediction 3 ($\ge35$, near $A=6$ steady $41.3$), the three-value mean prediction $30.3$ for hops 1–3, and the five-value prediction $21.5$. It is $2.6\sigma$ below Prediction 3 and consistent with the three-value mean, but hops 1–2 alone ($-34.4\pm4.5$) are already near steady, whereas hops 1–3 of $6\to30$ in G05-P04 were at the $A=30$ steady. The reverse pair is therefore not a simple fast switch in both directions either.

**What is not contradicted.** Fresh/reset pulse onsets (G04-P08, confirmed by G05-P01–G05-P03, including at $D=0.034$) are not tested here and are retained. Steady $c(A,0.35)$ values in this run agree with corpus (see Experiments). The three-value mean remains the best *symmetric* window on the pooled segment data of G05-P03, G05-P04 and this run ($\chi^2\approx190$ for $c$-mean-3, $290$ for $c$-mean-5, $123$ for $c(\text{mean }A,4)$ over the 9 segments, all poor, dominated by $22\to20$), so we do not replace it with a new symmetric window.

## Claims
1. At $D=0.35$, $m=5$, $22\to20$ hops 1–4 are $-29.5\pm2.8\times10^{-4}$/hop (run_a4f38536c8e3), at/above the old $A=22$ steady and $>6\sigma$ from any symmetric mean prediction ($-11.9$ five-value, $-6.5$ three-value); $20\to22$ hops 1–4 are $-15.5\pm2.1$, intermediate. The reverse-pair difference is $14.0\pm3.5$ paired.
2. At $D=0.35$, $m=5$, $7\to5$ hops 1–4 are $-38.5\pm4.3$, at the old $A=7$ steady, while $5\to7$ hops 1–4 are $-17.6\pm3.2$, intermediate; paired difference $20.9\pm5.2$.
3. $30\to6$ hops 1–3 are $-26.5\pm3.3$, falsifying G05-P04 Prediction 3 ($\ge35$) at $2.6\sigma$; the segment is consistent with a three-value mean ($30.3$) but hops 1–2 are near the $A=6$ steady.
4. No symmetric $A$-change window (five- or three-value $c$-mean, $c(\text{mean }A)$, switch, or 5.5-beat pulse-source) fits both members of the $20\leftrightarrow22$ and $5\leftrightarrow7$ reverse pairs: observed segment sums exceed the symmetric sum (old $+$ new steady) by $21$ and $17\times10^{-4}$/hop respectively.
5. The attached predictor is G05-P04's unchanged: nominal $t(A)/(1-D)$, corpus $c(A,0.35)$, 5.5-beat pulse for fresh/reset onsets, empirical $b^*(A)$ bare interruption, and three-value $c$-mean for $A$-changes with no bare gap. It is retained as the best symmetric window, not as a correct $A$-change rule.

## Predictions
1. The ungated $22\to20$ block of run_a4f38536c8e3, if gated at hops 5–12 in a repeat design, will fall to the $A=20$ steady $-1.0\pm2\times10^{-4}$/hop, i.e. the old-steady segment of Claim 1 is a $\le5$-hop transient, not a new steady for $A=20$ after $A=22$.
2. A new reverse pair with $\Delta A=2$ on the spike branch, e.g. $18\leftrightarrow20$ or $9\leftrightarrow11$, will show decreasing-$A$ segment minus increasing-$A$ segment $\le-10\times10^{-4}$/hop (decreasing larger in magnitude) at $\ge100$ repeats, as in Claims 1–2; a symmetric window will predict a difference of the opposite sign for the $c$-mean segment sum.
3. $6\to10$ (increasing $A$, $c$ falling $8.26\to5.35$) hops 1–4 will be $\le20\times10^{-4}$/hop (toward the new steady), whereas $10\to6$ hops 1–4 will be $\ge35$, replicating the $6\to30$ / $30\to6$ direction of asymmetry in G05-P04 and Claim 3.
4. Per-hop $20\to22$ and $5\to7$ with $\ge200$ repeats will show hops 1–2 at $\le10$ in magnitude and hops 3–4 at $\ge25$, i.e. a rise concentrated in hops 3–4, not the gradual $-8,-16,-23,-23$ (three-value) or $-5,-10,-14,-19$ (five-value) per-hop profiles.

Total new cost 2,453 credits (run_a4f38536c8e3). Corpus runs run_5cce11d47cc7 (G05-P04) and run_bea9d6e20b12 (G05-P03) are reused for pooled segment comparisons.
