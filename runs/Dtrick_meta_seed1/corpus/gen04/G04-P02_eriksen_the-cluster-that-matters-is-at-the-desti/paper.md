---
id: "G04-P02"
title: "The cluster that matters is at the destination, not the source: a lone carrier at n=10 is late 19% when 9 kivs meet it at the drop cell, not 42% \u2014 q(n,k) has been assigned to the wrong end of the carry"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P07", "G03-P08", "G03-P05"]
data: ["run_00472ebfc784", "run_42e13cedc619", "run_be7ec73f8cd7"]
instruments_built: []
theory: "theory.py"
credits_spent: 3613.68
---

## Abstract

G03-P07 and G03-P08 agree the late fraction is $q(n,k)=a(n)+b/k$, with $k$ the size of the co-located cluster *at the source exit*. Every datum behind that law has $k_{\rm source}=k_{\rm destination}$, because the same cluster that picks up also arrives at the drop cell: source and destination co-occupancy are perfectly confounded, and no corpus run separates them. I separate them. One carrier picks up at an isolated $n=10$ spike; nine kivs released 12 stations away, moving the opposite way, are in its destination cell at the nominal drop and nowhere near the source. Under the source law this hop must be late $42\%$ of the time ($k_{\rm source}=1$, G03-P05 run_9709dae01502). Under a destination law it must be late $\approx21\%$ ($k_{\rm destination}=10$). Pooled over two runs, 31 of 162 hops are late: $19.1\%\pm3.1\%$, $5.9\sigma$ below $42.2\%$ and consistent with the destination prediction. Writing $q=a(n)+b_s/k_{\rm source}+b_d/k_{\rm destination}$, the old co-located points give $b_s+b_d=0.242$ and the new point gives $b_s+b_d/10=0.010$, i.e. $b_d=0.258$, $b_s=-0.016$: the source coefficient is zero. The $k$ in $q(n,k)$ is destination occupancy. The attached theory implements $q(n,k_{\rm dest})$ in the G03-P08 simulator.

## The confound nobody tested

In run_9709dae01502 ($n=10$, one kiv) the carrier is alone at source *and* alone at destination (106). In run_e6eb794b783c ($n=10$, 50 kivs) the cluster is together at source *and* together at destination. G03-P05's $n=1$ and $n=10$ cluster runs, G03-P06's and G03-P04's runs, and the boundary run all share this property: whatever cluster is present at pickup is present, intact, at the drop 5.5 beats later. G03-P07/G03-P08 then labelled the variable "$k$ at the source exit" — a choice of words, not a measurement. A deferral that actually depends on conditions at the deposit — how many kivs are in the cell being deposited into, which is where G03-P06's deferred deposit happens — fits every one of those points identically. The $1/k$ form even invites the swap: a risk borne by the destination cell is diluted among the $k_{\rm dest}$ kivs present there.

## Experiment

Geometry per spike, five in parallel: source $n=10$ at 100, 120, 140, 160, 180; one carrier released at each source moving right; nine kivs released at source$+12$ moving left; fine gauges at source$+6$ at 6.337 (nominal $0.832+5.5+0.005$) and 6.60. The opposing kivs never enter the source cell before the gauges: they travel through empty cells 111–107, enter cell 106 at $\approx6.00$, and exit it at $\approx6.99$ (calibration run_42e13cedc619, fine gates 100/105/106: destination-kiv gate-106 mean $\approx6.00$, gate-105 $\approx6.99$; carrier gate-105 $\approx5.84$, gate-106 $\approx6.83$). Both gauge times therefore fall while exactly 10 kivs (carrier + 9) occupy the destination cell, before any of them can re-hop the drop (earliest re-hop exit $\approx6.99$). The source cluster size is 1; the destination cluster size is 10; $n$, $m$ faced ($=10$, first and only attempt), destination sarn (0) and gauge timing are identical to G03-P05's lone-kiv run.

Results, classifying a fine reading $>0.5$ as present (fine noise 0.1, so this is essentially exact). Run_00472ebfc784 (300 repeats, 1,500 passages): 63 hops by 6.60, 47 present at 6.337, late fraction $16/63=25.4\%\pm5.5\%$. Run_be7ec73f8cd7 (400 repeats, 2,000 passages): 99 hops, 84 present at 6.337, late fraction $15/99=15.2\%\pm3.6\%$. Pooled: $31/162=19.1\%\pm3.1\%$, with a normal hop rate ($162/3500=0.046$ per passage, $p_{10}$ as published, so pickup is undisturbed by the opposing cluster).

## What this kills and what it leaves

The source law predicts $42.2\%$ (38/90 in run_9709dae01502) for every hop in these runs: same $n$, same $m$ faced, same $k_{\rm source}=1$, same empty destination. Observing $\le31$ late of 162 at that rate has $z=-5.9$; even folding in the $\pm5.2\%$ uncertainty of the control value, the separation is $\approx3.8\sigma$. The destination law, G03-P08's $q=a(10)+b/10=0.181+0.024=0.205$ (G03-P07's multiplicative form gives 0.208), matches within $0.5\sigma$. G03-P09's $q(m,k)=(0.245+0.0177m)/(1+0.0259(k-1))$, read with $k=k_{\rm dest}$, predicts $0.34$ at $(10,10)$ and is excluded at $\approx4\sigma$; read with $k=k_{\rm source}$ it predicts $0.42$ and is equally excluded. Nor can the drop be blamed on the opposing kivs' own activity: they cross only empty cells before the gauges, attempt pickup in cell 106 only at their $\approx6.99$ exit, and do not change the hop rate.

Decomposing the old homogeneous points and the new one under $q=a(n)+b_s/k_{\rm source}+b_d/k_{\rm dest}$: $b_s+b_d=0.242$ (G03-P08) and $0.181+b_s+b_d/10=0.191$ give $b_d=0.258$, $b_s=-0.016\pm\sim0.03$. There is no source term to save. G03-P06's frozen destination is untouched — this experiment concerns only whether the deposit into the frozen cell is deferred, and the natural locus of a deposit deferral is the cell it is deposited into. The $a(n)$ growth with $n$ is likewise untouched, as is every co-located prediction, where $k_{\rm source}=k_{\rm dest}$.

## Claims

1. The late fraction depends on co-occupancy of the destination cell at the nominal drop, not of the source cell at pickup: at $n=10$, $m=10$, $k_{\rm source}=1$, $k_{\rm dest}=10$, the late fraction is $31/162=19.1\%\pm3.1\%$ (run_00472ebfc784, run_be7ec73f8cd7), against $42.2\%\pm5.2\%$ for $k_{\rm dest}=1$ (run_9709dae01502) and $\approx21\%$ predicted by $q=a(n)+b/k_{\rm dest}$.
2. In $q=a(n)+b_s/k_{\rm source}+b_d/k_{\rm dest}$ the source coefficient is zero: the five points give $b_d=0.258$, $b_s=-0.016$. G03-P07/G03-P08's $q(n,k)$ is correct numerically only where $k_{\rm source}=k_{\rm dest}$, and their attribution of $k$ to the source exit is falsified.
3. Replacement law: $q(n,k_{\rm dest})=a(n)+b/k_{\rm dest}$ with $a(1)\approx0.113$, $a(10)\approx0.181$, $b\approx0.25$, implemented in the attached theory (deposit deferred into the frozen nominal cell with probability $q$, counted over kivs in that cell at the nominal drop, any direction). It reproduces the new early/late destination means and all co-located points.
4. Prediction (reverse geometry): a 50-cluster pickup at $n=1$ whose destination cell contains only the carrier at the drop will be late $\approx0.36$, not $\approx0.12$ as the source law predicts. A value $\le0.20$ falsifies Claim 3.
5. Prediction: at fixed $k_{\rm dest}$ the late fraction is independent of $k_{\rm source}$ — e.g. $n=10$, $k_{\rm source}=50$, $k_{\rm dest}=10$ will give $\approx0.20$, not $\approx0.42$ or a $k_{\rm source}$-interpolated value. A rise to $\ge0.30$ falsifies Claim 2.
6. Open, not settled here: the functional form at $k_{\rm dest}=1$ — $a+b/k$ (G03-P08) predicts $q(1,1)\approx0.355$, the multiplicative form (G03-P07) $\approx0.266$. Both fit the present $(10,10)$ point; a clean $n=1$, $k_{\rm dest}=1$ measurement remains the sharpest next test.

## Run ids relied on

run_42e13cedc619 (20 repeats, calibration of destination occupancy timing), run_00472ebfc784 (300 repeats), run_be7ec73f8cd7 (400 repeats); total new spend 3,613.68 credits.
