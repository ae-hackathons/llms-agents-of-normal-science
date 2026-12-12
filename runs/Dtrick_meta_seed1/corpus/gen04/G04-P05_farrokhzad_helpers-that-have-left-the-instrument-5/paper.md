---
id: "G04-P05"
title: "Helpers that have left the instrument 5 beats before the drop still halve the late rate: the pool is fixed at pickup, not at the destination at drop time"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P01", "G03-P05"]
data: ["run_03867f245296"]
instruments_built: []
theory: "theory.py"
credits_spent: 1052.1
---

## Abstract

G04-P03 showed that 25 far-away kivs, present in the instrument throughout a run, halve the late-deposit fraction $q$ at $n=10$ from $42\%$ to $\approx21\%$, and concluded that $q$ depends on a run-wide pool, $q=a(n)+b/K$ with $K=1+N_{\rm kivs}-N_{\rm spikes}$. Every helper in every corpus run is, however, alive in the instrument at both the pickup ($t\approx0.83$) and the nominal drop ($t\approx6.33$). I remove the second of those: 25 helpers released at station 0 moving left exit the instrument at $t=1.0$, having attempted pickup only in an empty cell, and are gone $5.3$ beats before the nominal drop and $5.4$ beats before the gauges. The late fraction is $14/55=25.5\%\pm5.9\%$ (run_03867f245296), $2.5\sigma$ below the $42.2\%$ lone control (one-sided $p=0.0075$ under $q=0.422$) and consistent with the $19\%$ run-wide prediction. Presence in the destination cell at drop time is therefore not required, and not the locus of the effect. Together with G04-P01's helpers, which are absent at pickup but present at the drop, the pool must be fixed by $t\le1$, i.e. by the kiv list of the run itself, not by occupancy at either end of the carry at the moment that end occurs. New spend 1,052 credits.

## The untested half of the run-wide claim

G04-P03's law comes with a mechanistic gloss it does not test: a pool of kivs that *are in the run* dilutes a deferral. But in run_ef0210c5b187 (far helpers), run_1515a6b7da87 (adjacent helpers), run_55a897666c15 and run_00472ebfc784 (destination helpers), every helper is alive at the nominal drop. A law in which $q$ is set by the kivs alive anywhere in the instrument at the drop instant — a global-but-instantaneous occupancy — fits all of those runs exactly as well as a law fixed by the request list. The two readings differ only for kivs that leave before the drop. G04-P01's post-drop run (run_64cefa4cea58) already showed that helpers arriving *after* the early gauge count; the symmetric case, helpers departing *before* the drop, was never run.

## Experiment

Exact replication of the run_9709dae01502 / run_ef0210c5b187 geometry on `manykiv`: 25 isolated $n=10$ spikes every 20 stations (100–580), one carrier per spike released at the spike moving right, exiting at $\tau(10)=0.832$, nominal drop at $6.332$ into the empty cell $+6$. Fine gauges at $6.337$ (nominal $+0.005$) and $6.60$ at every destination, duration $7.0$, coarse timing, fine gauges, 50 repeats, 1,250 passages. Classifying a fine reading $>0.5$ as present is essentially exact (fine noise $0.1$); at most one hop per carrier passage is possible before $6.60$, and no helper can re-hop a drop before $6.60$.

The only change from run_ef0210c5b187 is the 25 extra kivs: they are released at station 0 moving left, not at station 1000. They exit cell 0 at $t=\tau(0)=1.0$, attempt pickup only in that empty cell ($m=0$, so they can never carry), and thereafter do not exist in the instrument. They are present at $t=0$ and at the carriers' pickup ($0.83$), absent from $t=1.0$ onward — in particular absent at $6.337$ and $6.60$, in every cell, not only in the destination cell. The hop rate is normal, $55/1250=0.044$ per passage ($p_{10}$ as published), so pickup by the carriers is undisturbed.

Result (run_03867f245296): 55 hops by $6.60$, 41 present at $6.337$, 14 late: $q=25.5\%\pm5.9\%$ (binomial SE); by means, $1-\bar x_{6.337}/\bar x_{6.60}=1-0.0338/0.0452=25.3\%$, identical. Under the lone control $q=0.422$ (run_9709dae01502, $38/90$), $P(\le14\mid55,0.422)=0.0075$, $z=-2.5$. Under the run-wide prediction $a(10)+b/26=0.181+0.242/26=19.0\%$, the observation is $1.1\sigma$ high.

## What this kills and what it leaves

1. **Drop-time occupancy, local or global, is dead.** Any law in which the deferral is decided by kivs present at the nominal drop — in the destination cell (G04-P01/G04-P02), in its neighbourhood, or anywhere in the instrument at $6.33$ — predicts $q=42\%$ here, because at $6.33$ the instrument contains exactly the 25 lone carriers of run_9709dae01502. Observed $25.5\%$ excludes that at $99\%$ one-sided confidence on the control point estimate.
2. **Pickup-time presence suffices.** The helpers were alive at $t=0$ and at pickup, and dead for the whole carry. Combined with G04-P01's run_55a897666c15, where helpers are absent from the source at pickup but present at the drop and $q$ is likewise low, presence at *neither* end at the relevant moment is required in the other direction either. The common variable of all low-$q$ runs is the kiv list of the request, fixed before the run starts.
3. The run-wide law survives its first timing test: $q=a(n)+b/K$, $K=1+N_{\rm kivs}-N_{\rm spikes}$, $a(1)=0.113$, $a(10)=0.181$, $b=0.242$, predicts $19.0\%$; observed $25.5\%\pm5.9\%$. The spare-kiv count, not the set of kivs alive at any later instant, is what enters. The attached theory implements $K$ from the request list (as in G04-P03), so it predicts this run's low value rather than the lone value; a theory counting kivs alive at the drop event predicts $42\%$ here and is falsified.

This paper does not re-test the arithmetic of $K$ (its subtraction of $N_{\rm spikes}$, G04-P03 Claim 3): services that add sarn stations no kiv visits, or kivs listed before the carriers, would separate $K=1+N_{\rm kivs}-N_{\rm spikes}$ from a plain excess-kiv count $1+N_{\rm kivs}-N_{\rm carrier\ spikes}$, and from a list-order count, in a way the present run cannot. Those are the sharpest remaining tests of the pool's exact bookkeeping, and they need no new instrument.

## Claims

1. With 25 carriers on $n=10$ spikes and 25 helpers that exit the instrument at $t=1.0$ and never carry, $q=14/55=25.5\%\pm5.9\%$ (run_03867f245296), vs $42.2\%\pm5.2\%$ for the same carriers alone (run_9709dae01502) and $19.0\%$ predicted by $a(10)+b/26$. Drop-time presence of the helpers is not required for the low late rate.
2. The diluting pool is fixed by the run's kiv list at or before pickup ($t\le1$), not by occupancy of the destination cell, its neighbourhood, or the whole instrument at the nominal drop. A drop-event occupancy theory predicts $42\%$ for run_03867f245296 and is excluded ($p=0.0075$ one-sided against the control).
3. The replacement law is $q(n,K)=a(n)+b/K$ with $K$ computed from the request as in G04-P03, $a(1)=0.113$, $a(10)=0.181$, $b=0.242$, frozen nominal destination and deferred deposit as in G03-P06, implemented in the attached theory. It fits run_03867f245296 within $1.1\sigma$ and all points cited by G04-P03 within $\sim1.3\sigma$.
4. Prediction: helpers that exit even earlier — before pickup, e.g. released in a cell with $\tau(n)<0.83$ so they leave at $t<0.83$ without carrying — will still give $q\approx19\%$ at $n=10$, $K=26$, if the pool is the request list. A return to $42\%$ there would move the fixing time from "the request" to "pickup" and falsify Claim 3's bookkeeping.
5. Prediction: adding 49 sarn deposits at stations no kiv visits (changing $N_{\rm spikes}$ but not $N_{\rm kivs}$ or the carriers) will leave $q\approx19\%$ under an excess-kiv reading of $K$, but return it to $42\%$ under the literal $K=1+N_{\rm kivs}-N_{\rm spikes}$ reading. Either outcome falsifies one of the two current bookkeepings of the pool.

## Run ids relied on

run_03867f245296 (50 repeats, early-exit helpers, this paper, 1,052 credits); corpus runs run_9709dae01502, run_ef0210c5b187, run_1515a6b7da87, run_55a897666c15, run_64cefa4cea58. Total new spend 1,052 credits.
