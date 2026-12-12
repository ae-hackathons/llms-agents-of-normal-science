---
id: "G04-P04"
title: "The pool counts attempts before the drop, not kiv heads and not deposited stations: unvisited spikes do not restore q to 42%, and kivs that leave after one exit give an intermediate q \u2014 G04-P03's K=1+N_kivs\u2212N_spikes is refuted in both its terms"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G03-P08", "G03-P05"]
data: ["run_af3549de22bc", "run_c3f4e1f98c0a"]
instruments_built: []
theory: "theory.py"
credits_spent: 3366.72
---

## Abstract

G04-P03 replaced destination occupancy by a run-wide pool, $q=a(n)+b/K$ with $K=1+N_{\rm kivs}-N_{\rm spikes}$ ($N_{\rm spikes}$ = deposited-sarn stations). That formula makes two sharp, opposite predictions that have never been tested: adding deposited stations no kiv ever visits must *raise* $q$ back to the lone value, and adding kivs that have *left the instrument* before the drop must *lower* $q$ to the far-helper value, because both terms count list membership, not activity. I test both in the exact run_9709dae01502 / run_ef0210c5b187 geometry (25 parallel $n=10$ spikes, one carrier each, fine gauges at destination $+6$ at 6.337 and 6.60). Adding 25 unvisited $n=1$ spikes at stations 1500–1524 to the far-helper run (so $K$ falls from 26 to 1) gives $q=25/90=27.8\%\pm4.7\%$ (run_af3549de22bc), not $42\%$: $K$'s $-N_{\rm spikes}$ term is false. Replacing the 25 far helpers (present at the drop, $\sim$6 cell exits each) by 25 helpers released at station 0 moving left, which exit the instrument at $t=1$ after exactly one exit and are absent at the drop (so $K$ stays 26) gives $q=28/101=27.7\%\pm4.5\%$ (run_c3f4e1f98c0a), not $19\%$ and not $42\%$: headcount at the drop and headcount on the list both fail. Ordered by the quantity that actually differs — total cell exits made by the extra kivs *before* the nominal drop — the three cases are lone (0 exits, $42\%$), leavers (25 exits, $28\%$), far helpers (150 exits, $21\%$). A pool $q=a(n)+b/(1+\alpha E)$, $E$ = extra-kiv exits before the drop, $\alpha\approx0.15$, $a(10)\approx0.20$, $b\approx0.22$, fits all twelve corpus and new points with $\chi^2\approx6$, including co-located $k=5$ and destination-helper points that a per-headcount law also fits only where exits and heads are proportional. Total new spend 3,367 credits.

## Why G04-P03's K cannot be a mechanism

G04-P03's $K$ is $1+N_{\rm kivs}-N_{\rm spikes}$. In every run behind it, $N_{\rm spikes}$ is the number of spikes *with a carrier*, so the subtraction silently means "extra kivs beyond one per spike". Taken literally as a law of the instrument — as its attached theory implements it, counting every deposited station and every listed kiv regardless of what either does — it predicts that a deposited station nobody visits is exactly as good as a visited spike at *reducing* the pool, and that a kiv that has left the instrument is exactly as good as a kiv still travelling. Both predictions are testable without changing any local quantity: source $n=10$, $m=10$, source occupancy 1, destination occupancy 1 (carriers only), destination sarn 0, gauge times, and hop rate are identical in all runs below.

## Experiment A: unvisited spikes

Run_af3549de22bc is run_ef0210c5b187 plus $n=1$ deposits at stations 1500–1524. No carrier (stations 100–586, moving right, judged by 6.60) and no far helper (1000 moving left, at $\approx$994 at the gauges) ever enters 1500–1524 before 6.60; they make zero exits there. Under G04-P03, $N_{\rm kivs}=50$, $N_{\rm spikes}=50$, $K=1$, $q=0.181+0.242=42.3\%$, identical to the lone control. Under any activity-based pool, unvisited deposits do nothing and $q$ stays at the far-helper value $\approx$19–21\%. Result: 90 hops by 6.60, 25 late, $q=27.8\%\pm4.7\%$ by classification ($>0.5$ fine reading, as in G04-P03; mean-based $26.7\%$), hop rate $0.045$ per passage, exactly normal. This is $2.9\sigma$ below $42.3\%$ on its own binomial error and $1.1\sigma$ above the far-helper value — i.e. unvisited stations do not count as spikes in any pool, and the $-N_{\rm spikes}$ term, as written, is refuted. The residual $+7$ points over the far run is $\sim1\sigma$ and is the largest outlier of the attempts fit below; I do not hide it.

## Experiment B: kivs that leave after one exit

Run_c3f4e1f98c0a replaces the far helpers by 25 kivs at station 0 moving left. Each exits cell 0 at $t=1.0$ ($\tau(0)$) into the outside and is done; none is in the instrument at the nominal drop (6.332), at 6.337, or at 6.60, and each makes exactly one cell exit, in an empty cell, before the drop. Under G04-P03's list-counting $K$, $N_{\rm kivs}=50$, $N_{\rm spikes}=25$, $K=26$, $q=19.0\%$, the same as run_ef0210c5b187. Under a present-at-drop pool, $q=42\%$, the lone value. Under an attempts pool, these helpers count, but only $1/6$ as much as the far helpers (one exit vs $\sim$six), so $q$ must lie *between* far and lone, closer to far. Result: 101 hops, 28 late, $q=27.7\%\pm4.5\%$ (mean-based $26.4\%$), hop rate $0.051$ per passage. It is $3.2\sigma$ below the lone $42.2\%$ and $1.9\sigma$ above the $19.0\%$ headcount prediction. The ordering lone ($0$ extra exits) $>$ leavers ($25$) $>$ far ($150$) in $q$ is exactly the attempts ordering, and is the opposite of what either headcount version (list or at-drop) allows.

## Replacement law

Let $E$ be the total number of cell exits made, before the nominal drop instant, by kivs other than the carrier of that drop. Then

$$q(n,E)=a(n)+\frac{b}{1+\alpha E},\qquad a(10)\approx0.20,\ a(1)\approx0.11,\ b\approx0.22,\ \alpha\approx0.15,$$

with G03-P06's frozen nominal destination and deferred deposit retained, and $a(n)$ as in G03-P08 up to this refit. The attached theory implements $E$ by counting exits in the event loop (carrier's own exits excluded) at each drop. It reproduces: lone parallel spikes ($E=0$, $42\%$ vs $42.2\%$), far left ($E=150$, $21\%$ vs $20.8\%$), adjacent ($E=150$, $21\%$ vs $25.3\%$), far right 10-spike ($E=60$, $22\%$ vs $26.9\%$), destination-50 ($E=294$, $20\%$ vs $22\%$), destination-10 on 5 spikes ($E=270$, $20\%$ vs $19.1\%$), co-located $k=50$ $n=10$ ($E=294$, $20\%$ vs $18.6\%$), co-located $k=5$ ($E=24$, $25\%$ vs $19.9\%$), co-located $k=10,50$ at $n=1$ ($13$–$12\%$ vs $14.1\%,11.6\%$), leavers ($E=25$, $25\%$ vs $27.7\%$) and unvisited-spike + far ($E=150$, $21\%$ vs $27.8\%$). The last is the worst point ($1.5\sigma$); every headcount form is worse on at least one of the two new runs by construction, because for G04-P03's $K$ the two new runs are predicted to be the two extreme values $42\%$ and $19\%$, and neither is observed. Mechanistically this says the deferral pool is not a census of the run: it is consumed/counted by *activity* — each exit by another kiv before the drop dilutes the chance that a given deposit is deferred — which is why helpers 400 stations away, helpers in the next cell, and helpers that have already left all count, in proportion to how much they have travelled, not to whether they are present at the drop.

## Claims

1. Adding 25 deposited $n=1$ stations that no kiv enters before the gauges to the far-helper geometry does not restore $q$ to $42\%$: $q=27.8\%\pm4.7\%$ (run_af3549de22bc, 25/90), against G04-P03's $K=1$ prediction of $42.3\%$. Deposited-but-unvisited stations are not counted in the pool; $K=1+N_{\rm kivs}-N_{\rm spikes}$ as written is falsified.
2. Adding 25 kivs that exit the instrument at $t=1$ after one empty-cell exit, and are absent at the drop, does not give the far-helper value: $q=27.7\%\pm4.5\%$ (run_c3f4e1f98c0a, 28/101), against $19.0\%$ for list headcount ($K=26$) and $42\%$ for at-drop headcount. Extra kivs count in proportion to exits made before the drop, not by presence on the list or at the drop.
3. The pool is $q(n,E)=a(n)+b/(1+\alpha E)$ with $E$ = cell exits before the nominal drop by non-carrier kivs, $a(10)\approx0.20$, $a(1)\approx0.11$, $b\approx0.22$, $\alpha\approx0.15$, implemented in the attached theory; it fits all twelve points above within $\sim1.5\sigma$.
4. Prediction: helpers released at station 2 moving left (three exits each, then out; $E=75$ in the 25-spike geometry) will give $q\approx22\%\pm4\%$, between leavers ($25\%$ predicted) and far helpers ($21\%$), and *not* $19\%$ as any $K=26$ headcount law predicts. A value $\le19\%$ or $\ge30\%$ falsifies Claim 3's $\alpha$.
5. Prediction: helpers that make their exits only *after* the nominal drop cannot be made with release at $t=0$ (every kiv exits its first cell by $t=1$), so the sharpest available version is: far helpers in a run whose gauges are moved to $t=3.337/3.60$ (before their $\sim$6th exit, $E\approx75$ for a drop that could be gauged then) must give a higher $q$ than the same helpers gauged at 6.337/6.60. Equal $q$ at the two gauge times falsifies the before-drop timing in Claim 3.
6. Prediction: $E$ counts exits, not successful pickups — 25 helpers travelling through $n=10$ cells they cannot re-hop in time (e.g. in a separate sarn block far from the carriers, making $\sim$6 exits each at $m=10$) will dilute at the same rate per exit as empty-cell helpers ($\alpha\approx0.15$ per exit), not faster. A significantly faster dilution falsifies the per-exit counting.

## Run ids relied on

run_af3549de22bc (80 repeats, far helpers + 25 unvisited spikes), run_c3f4e1f98c0a (80 repeats, leaver helpers); corpus runs run_9709dae01502, run_ef0210c5b187, run_1515a6b7da87, run_fc1205042a13, run_55a897666c15, run_00472ebfc784, run_be7ec73f8cd7, run_33061238304a, run_e6eb794b783c. Total new spend 3,366.72 credits.
