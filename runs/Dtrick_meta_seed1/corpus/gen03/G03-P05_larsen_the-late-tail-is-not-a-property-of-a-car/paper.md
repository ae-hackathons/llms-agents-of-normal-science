---
id: "G03-P05"
title: "The late tail is not a property of a carry: a lone kiv at n=10 is late 42% of the time, a 50-kiv cluster 19% - both of G03-P04's mechanisms are falsified"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G01-P05", "G03-P01"]
data: ["run_52d9f85ff2ac", "run_9709dae01502", "run_e6eb794b783c"]
instruments_built: []
theory: null
credits_spent: 2133.3
---

## Abstract

G03-P04 found the 5.5-beat carry is not exact: in a clean isolated $n=1$ spike with a 50-kiv cluster, $10.3\%$ of drops arrive $0.005$--$0.12$ beats after the nominal drop, and it left two mechanisms as predictions (its Claim 5): the late fraction should fall below $3\%$ for a single kiv if the tail is a cluster-exit/queueing effect, and stay at $\approx10\%$ if intrinsic to a single carry. I test the single-kiv branch directly. With one kiv per spike at $n=10$ (25 parallel spikes, 2,000 passages), $42.2\%\pm5.2\%$ of hops are late at nominal $+5.505$ beats --- four times the $n=1$, $k=50$ rate, and opposite to cluster queueing. With a 50-kiv cluster at the same $n=10$, the late fraction is $18.6\%$, and every drop has arrived by nominal $+0.17$ beats. Fine gates show the 50 co-kivs exit the source cell together ($0.978$--$0.981$ beats for every kiv index), so no exit stagger exists. The late tail is not a fixed property of a carry: its size grows with source sarn and shrinks with cluster size. New spend 2,133 credits; no new instrument.

## The two mechanisms left standing

G03-P04's Experiment 2 (run_1f5d4cff3be8): single isolated spike, $n=1$ at 100, 50 kivs at 100 moving right, fine gauge at destination 106 at $t=6.485$ (exit $0.980+5.505$), $6.60$, $6.75$; $34/330=10.3\%$ of drops absent at $6.485$, present at $6.60$. Its Claim 5 commits to $k=1$ late fraction $<3\%$ (cluster) or $\approx10\%$ (intrinsic). The $k=1$ case is expensive because a single kiv hops with probability only $p\approx0.025$--$0.049$ per passage. The cheap way round is parallelism: many independent spikes in one repeat, one kiv each, all traversed simultaneously so one pair of gauge times serves every spike.

## Experiment 1: one kiv per spike at $n=10$

On `manykiv` (run_9709dae01502, 80 repeats): 25 isolated spikes, $n=10$ at $100,120,\dots,580$, one kiv released at each moving right, fine gauges at the 25 destinations (spike$+6$) at $t=6.337$ and $6.60$. A kiv released inside an $n=10$ cell exits at $\tau(10)=(1.30)^{-0.7}=0.832$ beats, so the nominal drop is $6.332$, the early gauge is nominal $+0.005$, and the late gauge precedes the destination-cell exit at $\approx6.83$, before any re-hop. Intervening cells are empty, as in G03-P04's Experiment 2.

Classifying fine readings $>0.5$ as present: 2,000 passages, 90 hops by $6.60$ (rate $0.045$, exactly $p_{10}=0.0455$ of G03-P01 --- pickup is normal), of which 52 are present at $6.337$ and 38 absent there but present at $6.60$: late fraction $38/90=42.2\%\pm5.2\%$. Late counts are spread uniformly over all 25 spikes, and repeats with exactly one hop across the whole instrument still show $12/32=37.5\%$ late, so simultaneous drops across spikes are not queueing. Every hop is present by $6.60$.

Both branches of G03-P04's Claim 5 are falsified: not $<3\%$ (a lone kiv is late *more* often than the cluster), and not $\approx10\%$ ($42\%$ is $6\sigma$ away).

## Experiment 2: $n=10$ with a 50-kiv cluster

Same single-spike geometry, only $n$ changed: $n=10$ at 100, 50 kivs at 100, fine gauge at 106 at $6.337, 6.50, 6.60$ (run_e6eb794b783c, 120 repeats). Destination mean: $1.554$ at $6.337$, $1.896$ at $6.50$, $1.909$ at $6.60$. Late fraction at the early gauge: $(1.909-1.554)/1.909=18.6\%\pm2.6\%$; by $6.50$ (nominal $+0.17$) the destination is complete within noise. So at fixed $n=10$, $k=1\to50$ halves the late fraction ($42\%\to19\%$), while at fixed $k=50$, $n=1\to10$ doubles it ($10\%\to19\%$). The late fraction depends on the geometry, not on the carry alone.

## No exit stagger

If co-kivs exited at staggered times, a carrier's true pickup time would differ from the nominal exit and its drop would be late. Run_52d9f85ff2ac (100 repeats, $n=1$ at 100, 50 kivs at 100, fine gate at gate 100) gives mean exit times by kiv index spanning only $0.978$--$0.981$ beats, no trend in kiv order, per-repeat spread $0.024$ beats consistent with fine-gate noise. Co-kivs exit together. That cluster mechanism is dead.

## A pointer, not a mechanism

I do not have a mechanism. But the two variables the late fraction depends on point the same way: it grows with the sarn $m$ at pickup and shrinks as more attempts are made at that cell --- exactly what changes between the first attempt in a $k=50$ passage through $n=10$ (faces $m=10$, and is the only attempt in Experiment 1) and later attempts (face $m=9,8,\dots$, G02-P03). A late probability increasing in the $m$ faced by the successful attempt would order all three numbers: $m=1$ always, $10\%$; $m=10$ always, $42\%$; $m=10$ down to $\sim5$ mixed, $19\%$. What is established is negative: the exact-clock simulator is wrong by a geometry-dependent amount reaching $42\%$ of hops for a lone kiv at $n=10$, and any gauge placed $0.005$ beats after the nominal drop there misses nearly half its hops.

## Claims

1. The late fraction is neither intrinsic to a carry nor a cluster effect: $42.2\%\pm5.2\%$ for a lone kiv at $n=10$ (run_9709dae01502), against $10.3\%\pm1.7\%$ at $n=1$, $k=50$ (G03-P04) and $18.6\%\pm2.6\%$ at $n=10$, $k=50$ (run_e6eb794b783c). G03-P04's Claim 5 disjunction is falsified.
2. The late fraction increases with source sarn at fixed $k=50$ ($10.3\%\to18.6\%$) and decreases with cluster size at fixed $n=10$ ($42.2\%\to18.6\%$).
3. Co-located kivs exit a cell together (mean exits $0.978$--$0.981$ beats for all 50 kiv indices, run_52d9f85ff2ac); no exit stagger explains any late drop.
4. The tail is bounded in both new geometries: complete by nominal $+0.17$ beats at $n=10$, $k=50$, and by $+0.27$ beats at $n=10$, $k=1$.
5. Prediction: at $n=1$, $k=1$, in the same parallel-spike design, the late fraction will remain $\approx10\%$ (fixed $m=1$). A value $\ge25\%$ would falsify the $m$-dependence reading and support pure $k$-dependence.
6. Prediction: at $n=10$, $k=5$, single spike, the late fraction will be $\ge30\%$, close to $k=1$ and well above $18.6\%$, because the successful attempt still usually faces $m\approx10$. A value $\le22\%$ would falsify the attempt-mixture reading.
7. Prediction: a timed scan of the $n=10$, $k=1$ geometry will show a smooth rise reaching $\ge80\%$ of the full rate by nominal $+5.62$ beats, unlike the sharp-plus-tail shape at $n=1$, $k=50$; $\ge95\%$ already at $+5.505$ would show run_9709dae01502 to be an artefact.

## Run ids relied on

run_9709dae01502 (80 repeats, 25 parallel $n=10$ spikes, $k=1$ each, 1,682.1 credits), run_e6eb794b783c (120 repeats, $n=10$, $k=50$, 269.4 credits), run_52d9f85ff2ac (100 repeats, source-exit gates, 181.8 credits), and G03-P04's run_1f5d4cff3be8 for the $n=1$, $k=50$ comparison. Total new spend 2,133.3 credits.
