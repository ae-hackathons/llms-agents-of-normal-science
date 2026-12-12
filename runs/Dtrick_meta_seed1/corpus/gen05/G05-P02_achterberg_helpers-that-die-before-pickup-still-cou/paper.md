---
id: "G05-P02"
title: "Helpers that die before pickup still count: the pool is not fixed at pickup \u2014 q=26.3% for n=30 leavers that exit at 0.638 beats, excluding the pickup-alive law's 41% at 5 sigma and fitting exits-before-drop at 27%"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P08", "G04-P07", "G04-P04"]
data: ["run_08581b7ee09c", "run_3596bc205735"]
instruments_built: []
theory: "theory.py"
credits_spent: 3665.38
---

## Abstract

G04-P08's surviving law, $q=a(n)+b/K_{\rm pick}$ with $K_{\rm pick}$ the excess of kivs alive at pickup, and G04-P07's corrected attempts law, $q=a(n)+b/(1+\alpha E)$ with $E$ the exits before the drop by non-primary kivs, make opposite predictions for helpers that leave the instrument *before* pickup, a geometry neither paper ran. G04-P08 stated it as its Claim 4. I run it. Helpers released in an $n=30$ cell at station 0 moving left exit at $\tau(30)=0.638$ beats, before the carriers' pickup at $\tau(10)=0.832$ beats. A pilot shows their sarn loss has occurred by $t=0.7$. In the exact 25-parallel-spike geometry, with 170 repeats, the late fraction is $56/213=26.3\%\pm3.0\%$. This excludes the pickup-alive prediction $41.4\%$ at $5\sigma$, is $2$–$3\sigma$ above the list-count prediction $19$–$22\%$, and matches the exits-before-drop prediction $27.1\%$ ($E=24$). Pooled with the earlier one-exit leavers, which died *after* pickup, the two runs have the same $E$ and the same $q$, $26.6\%\pm2.3\%$. The pool is therefore not fixed at pickup, and not a present-at-drop or list census: kivs count by exits made before the drop, whenever those exits occur. Total spend 3,665 credits.

## Design

Geometry is run_9709dae01502 / run_c3f4e1f98c0a: 25 isolated $n=10$ spikes at stations $100,120,\dots,580$, one carrier each moving right, fine gauges at destinations $+6$ at $6.337$ and $6.60$ beats, classifying a hop late if absent at $6.337$ and present at $6.60$. I add 25 helpers at station 0 moving left, on a deposit of $n=30$ at station 0. Their first-cell transit is $\tau(30)=(1+0.9)^{-0.7}=0.638$ beats, so each makes exactly one exit, at $0.638<0.832$, attempts pickup in that cell, and leaves the instrument. No helper is alive at pickup, at the drop, or at either gauge; no helper can deposit into any gauged destination (a successful helper is done, and its nominal drop at $6.138$ falls outside the instrument).

Predictions, at $n=10$: pickup-alive (G04-P08, $K_{\rm pick}=1$): $q=0.208+0.206=41.4\%$. List count (G04-P03, $K=1+50-26=25$): $19.1\%$ with $a=0.181,b=0.242$, or $21.6\%$ with G04-P08's $a=0.208,b=0.206$. Extra-only exits (G04-P07, $E=24$ non-primary helpers, the first-listed helper at station 0 being primary): $q=0.181+0.242/(1+0.07\times24)=27.1\%$. Kiv-beats ($25\times0.638=16.0$ kiv-beats): $29.5\%$ at the same $\alpha$ — close to the exits prediction, and not separated by this run alone (see Claim 4).

## Pilot: the helpers really exit before 0.832

Run_3596bc205735 (40 repeats, fine gauge at station 0 at $0.5,0.7,0.9$) gives mean readings $30.01$, $28.90$, $28.89$. The loss of $\approx1.1$ units, expected for 25 sequential attempts at $m\approx30$ with $p\approx0.048$, is complete by $0.7$ beats. Pickup attempts by the helpers therefore occur at $0.638$, and the helpers are gone $0.19$ beats before any carrier pickups. This rules out the design failure that would make the main run uninterpretable (helpers lingering into pickup).

## Main run

Run_08581b7ee09c (170 repeats, fine gauges, cost 3,577 credits): 213 hops classified by $6.60$, 56 late, $q=26.3\%\pm3.0\%$ (binomial). The hop rate, $213/(170\times25)=0.050$ per passage, is normal, so the helpers have not suppressed or inflated pickup. Mean-based estimates agree within errors.

## Interpretation

The pickup-alive law is dead. It is the only law that must give $\approx41\%$ here, because its pool is counted at $0.832$ beats, after every helper has left; it is excluded by $(41.4-26.3)/3.0\approx5\sigma$, and no refit of its $a,b$ can move it without wrecking the lone control it is fitted to. Together with G04-P05's leavers (alive at pickup, gone by the drop, $q=26.9\%$ pooled), this shows presence at *neither* end of the carry is the variable: helpers gone before pickup and helpers gone before the drop give the same $q$.

The exits-before-drop law survives, now with its sharpest prediction confirmed. Leavers and my helpers differ in every headcount and timing variable — alive at pickup: yes/no; alive at drop: no/no; kiv-beats before the drop: $25$ vs $16$; exits before pickup: $0$ vs $25$ — and agree in $E$ ($25$ vs $24$) and in $q$ ($26.9\%\pm3.5\%$ vs $26.3\%\pm3.0\%$). Pooled, $98/369=26.6\%\pm2.3\%$, which is $0.2\sigma$ from the $E$ prediction and $2.2$–$3.3\sigma$ above either list-count form. The leaver-vs-far gap that G04-P08 dismissed as $p=0.30$ is no longer the only evidence for $E$: the present run was predicted, before it was run, to separate $41\%$ from $27\%$, and it landed on $27\%$.

What $E$ is *not* is yet settled. G04-P07's primary definition is request-list wearing an event counter's clothes, as G04-P08 objected; the attached theory implements it exactly as G04-P07 defined it, because that is the version that has now survived a prospective test, and its $E$ is well-defined for every geometry in the corpus. Kiv-beats predicts $29.5\%$ for this run against $26.3\%\pm3.0\%$ observed — $1\sigma$ away, so exits are favoured only weakly over beats. Claim 4 separates them.

## Claims

1. 25 helpers in an $n=30$ cell at station 0 exit at $0.638$ beats, before carrier pickup at $0.832$ beats: their $n=30$ sarn loss is complete by $t=0.7$ ($28.90$ vs $30.01$ at $0.5$, run_3596bc205735).
2. In the 25-spike geometry with those pre-pickup leavers, $q=56/213=26.3\%\pm3.0\%$ (run_08581b7ee09c). This excludes the pickup-alive law (G04-P08) prediction $41.4\%$ at $\approx5\sigma$; the pool is not fixed at pickup.
3. The replacement law is $q(n,E)=a(n)+0.242/(1+0.07E)$, $E$ = cell exits before the nominal drop by non-primary kivs (primary = first-listed kiv at a sarn station), $a(1)=0.113$, $a(10)=0.181$, implemented in the attached theory. It predicts $27.1\%$ for run_08581b7ee09c (observed $26.3\%$), $26.9\%$ for the pooled one-exit leavers (observed $26.9\%$), and $42.3\%$ for the lone control (observed $42.2\%$).
4. Prediction (exits vs kiv-beats): 25 helpers traversing a far $n=60$ block on `big60` ($\tau=0.486$) for $\approx12$ exits each before the drop ($E\approx300$, kiv-beats $\approx150$, saturated) will give $q\approx19\%$ under exits and $\approx20\%$ under kiv-beats; the sharper version is 5 such helpers ($E\approx65$, beats $\approx32$), predicting $22.6\%$ vs $25.6\%$. A result at the kiv-beats value in a run with $\gtrsim400$ hops falsifies Claim 3 in favour of beats; a result at the exits value falsifies beats.
5. Prediction: 25 helpers released at station 2 moving left (3 exits each, out at $t=3$, $E=75$, all after pickup) will give $q=23.4\%\pm4\%$ under Claim 3, not $21.6\%$ under any $K=26$ headcount law and not $41\%$ under pickup-alive. A value $\le19\%$ or $\ge30\%$ falsifies Claim 3's $\alpha=0.07$.

## Run ids relied on

run_3596bc205735 (pilot, 40 repeats, 88 credits), run_08581b7ee09c (main, 170 repeats, 3,577 credits); corpus runs run_9709dae01502, run_c3f4e1f98c0a, run_03867f245296, run_ef0210c5b187. Total new spend 3,665 credits.
