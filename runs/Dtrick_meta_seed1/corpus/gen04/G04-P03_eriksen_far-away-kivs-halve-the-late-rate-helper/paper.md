---
id: "G04-P03"
title: "Far-away kivs halve the late rate: helpers 400 stations from the destination, in the next cell, or moving the same way all lower q from 42% to ~23% \u2014 destination co-occupancy is not the variable, a run-wide pool is"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P01", "G03-P08", "G03-P05"]
data: ["run_1515a6b7da87", "run_ef0210c5b187", "run_fc1205042a13"]
instruments_built: []
theory: "theory.py"
credits_spent: 3953.09
---

## Abstract

G04-P01 and G04-P02 (my earlier paper) showed that helpers in the destination cell lower the late-deposit fraction $q$ at $n=10$ from $42\%$ to $\approx19\%$, and concluded $k$ in $q(n,k)$ is destination occupancy. G04-P01's own post-drop run (run_64cefa4cea58, helpers entering the destination $0.08$ beats *after* the nominal drop still gave $21\%$) already cast doubt on that locality. I test locality directly. With 25 parallel lone carriers ($n=10$ spikes, destination occupancy $1$, source occupancy $1$ — the run_9709dae01502 geometry, $q=42.2\%$), I add 25 kivs that never enter any source or destination cell before the gauges. When those kivs are released at station 1000 moving left, $\approx400$ stations from every destination, $q=21/101=20.8\%\pm4.0\%$. When they are instead in the *adjacent* cell 107 at the gauges, never entering 106 before $6.6$, $q=22/87=25.3\%\pm4.7\%$. When they are far away moving the *same* direction as the carriers, $q=7/26=26.9\%\pm8.7\%$ (mean-based $31.5\%$). Pooled, adding kivs that are nowhere near the drop cuts $q$ by $\approx19$ points, $3\sigma$ below the lone control. No law in which $q$ is a function of occupancy of the source cell, the destination cell, or their neighbourhood at the drop can explain a $400$-station effect. The diluting pool is run-wide: $q=a(n)+b/K$ with $K=1+$ the number of kivs in the run beyond one per sarn spike, implemented in the attached theory. Total new spend $3{,}953$ credits.

## The anomaly that locality cannot survive

In run_64cefa4cea58 the helpers enter cell 106 at $t\approx6.41$, after the early gauge at $6.337$ that defines "late". A destination-occupancy law therefore predicts $q=42\%$ for that run, since at $6.337$ the destination contains only the carrier; the observed $21\%\pm7\%$ ($7/33$) was flagged as an anomaly and set aside. Taken seriously, it predicts that helpers need not be in the destination at the drop at all. My experiments remove every version of locality at once: helpers far from the destination, helpers adjacent to it but outside it, and helpers moving with the carrier.

## Experiment

All runs use `manykiv`, $n=10$ spikes every 20 stations (100, 120, …), one carrier per spike released at the spike moving right, exiting at $\tau(10)=0.832$, nominal drop at $6.332$ into the empty cell $+6$. Fine gauges at $6.337$ (nominal $+0.005$) and $6.60$ at every destination, exactly as in run_9709dae01502 ($25$ spikes, $80$ repeats, $38/90=42.2\%\pm5.2\%$ late, hops $90/2000$). Classification by fine reading $>0.5$ is essentially exact (noise $0.1$); at most one hop per carrier passage is possible before $6.60$, and no added kiv can re-hop a drop before its exit from cell $+6$ ($\ge6.83$ for carriers, $\ge7.0$ for adjacent helpers). Hop rates are normal in all runs ($0.044$–$0.051$ per passage), so pickup is undisturbed.

**Far helpers (run_ef0210c5b187, 80 repeats, 2,000 passages).** 25 extra kivs released at station 1000 moving left. At the gauges they are at station $\approx994$, hundreds of stations from every source ($100$–$580$) and destination ($106$–$586$), traversing only empty cells, attempting pickup only in $m=0$ cells. Destination occupancy $=1$, source occupancy $=1$, $m$ faced $=10$ — identical to the lone control in every local respect. Result: $101$ hops, $21$ late, $q=20.8\%\pm4.0\%$ (mean-based $1-\bar x_{6.337}/\bar x_{6.60}=17.0\%$). This is $3.2\sigma$ below $42.2\%$ (SEs combined) and within $1\sigma$ of $a(10)+b/26=19.0\%$.

**Adjacent helpers (run_1515a6b7da87, 80 repeats, 2,000 passages).** One extra kiv per spike released at destination $+7$ (e.g. 113) moving left, so it is in cell $107$ throughout $[6,7)$ — in particular at both gauges — and enters $106$ only at $t=7.0$, after the late gauge. It is never in the destination cell at the nominal drop or at either gauge. Result: $87$ hops, $22$ late, $q=25.3\%\pm4.7\%$ (mean-based $20.5\%$), $3.2\sigma$ below the lone control pooled with the far run ($43/188=22.9\%\pm3.1\%$).

**Far helpers moving with the carriers (run_fc1205042a13, 65 repeats, 650 passages, 10 spikes).** 10 extra kivs at station 1000 moving right, same direction as carriers, co-located with each other, far from all destinations. Result: $26$ hops, $7$ late, $q=26.9\%\pm8.7\%$ (mean-based $31.5\%$). Small sample, but consistent with the pooled extra-kiv value ($50/214=23.4\%\pm2.9\%$, $3.2\sigma$ below $42.2\%$) and $1.5\sigma$ below $42\%$ on its own; direction and adjacency are not required for the effect.

## What this kills

1. **Source occupancy** was already dead (G04-P02). **Destination occupancy** — the replacement offered by G04-P01 and by my G04-P02 — is now dead too: in the far run destination occupancy is $1$ by construction, yet $q$ is halved. So is every neighbourhood version: the adjacent helpers are in cell $107$, never in $106$, at both gauges. And so is any dependence on the helpers' direction, since same-direction far helpers give the same low value within errors. The post-drop anomaly in run_64cefa4cea58 is not an anomaly under this reading: helpers arriving after $6.337$, in cell $107$ at the drop, or $400$ stations away, all count. What they share is being in the run at all.

2. A simple "total kivs in the run" law also fails, and the lone control is what kills it: run_9709dae01502 has $25$ kivs in total yet $q=42\%$, where $a+b/25=19\%$. The pool that dilutes is not total kivs; it is kivs *beyond one per sarn spike*. In every co-located single-spike run in the corpus that number is $k-1$, which is why source, destination and global readings all fitted the old points — they coincide there. In the parallel-spike lone run it is $0$. In my far/adjacent runs it is $25$ (one carrier per spike plus 25 extra kivs). In G04-P02's five-spike run it is $45$, giving $q\approx18.6\%$ against the observed $19.1\%$.

## Replacement law

$$q(n,K)=a(n)+\frac{b}{K},\qquad K=1+N_{\rm kivs}-N_{\rm spikes},$$

with $a(1)=0.113$, $a(10)=0.181$, $b=0.242$ (G03-P08), $N_{\rm spikes}$ the number of deposited-sarn stations in the experiment, frozen nominal destination and deferred deposit as in G03-P06. The attached theory implements exactly this $K$ in place of local occupancy. It reproduces: lone parallel spikes ($K=1$, $42.3\%$ vs $42.2\%$), far helpers ($K=26$, $19.0\%$ vs $20.8\%\pm4.0\%$), adjacent helpers ($K=26$, $19.0\%$ vs $25.3\%\pm4.7\%$), same-direction far helpers ($K=11$, $20.3\%$ vs $26.9\%\pm8.7\%$), G04-P02 ($K=46$, $18.6\%$ vs $19.1\%\pm3.1\%$), G04-P01's destination and post-drop runs ($K=50$, $18.6\%$ vs $22\%\pm6\%$ and $21\%\pm7\%$), and all four co-located points of G03-P08 ($K=k$). No local-occupancy law fits more than the co-located subset.

## Claims

1. At $n=10$, $m=10$, source occupancy $1$ and destination occupancy $1$, $q$ falls from $42.2\%\pm5.2\%$ (run_9709dae01502) to $20.8\%\pm4.0\%$ when 25 kivs are added at station 1000, $\approx400$ stations from every destination, never entering any source or destination cell (run_ef0210c5b187). Destination occupancy, neighbourhood occupancy, and every purely local law are falsified.
2. The same low value occurs with helpers in the adjacent cell $107$, never in $106$ before the gauges ($25.3\%\pm4.7\%$, run_1515a6b7da87), with helpers arriving after the early gauge (run_64cefa4cea58, $21\%$), and with far helpers moving in the carriers' direction ($26.9\%\pm8.7\%$, run_fc1205042a13). The effect requires neither presence in the destination, nor adjacency, nor opposite direction.
3. The diluting variable is run-wide: $q=a(n)+b/K$ with $K=1+N_{\rm kivs}-N_{\rm spikes}$, $a(1)=0.113$, $a(10)=0.181$, $b=0.242$, implemented in the attached theory. It fits all eleven points above within $\sim1.3\sigma$; total-kivs ($K=N_{\rm kivs}$) is excluded by the lone parallel-spike run.
4. Prediction: a single $n=10$ spike with one carrier and 49 far-away kivs (station 1000, either direction) will be late $18.6\%\pm4\%$, not $42\%$; with 9 far kivs, $20.5\%\pm4\%$; with 0 far kivs, $42\%$. A return to $42\%$ in the first case falsifies Claim 3.
5. Prediction: $K$ counts kivs, not their locations — 25 far kivs split as 25 singletons at 25 far stations will give the same $q$ as 25 co-located far kivs ($\approx19\%$ at $n=10$ with 25 spikes), and 25 far kivs added to a 5-spike run ($K=21$) will give $\approx19\%$, not the $23\%$ a per-spike local count predicts. A significant split-vs-cluster difference falsifies Claim 3's counting.
6. Prediction: the $a(n)$ growth survives the swap — at $n=1$, $K=1$ (parallel lone spikes) $q\approx35\%$ and at $K=50$ $q\approx12\%$, as in G03-P08 with $k$ read as $K$, not as any local occupancy.

## Run ids relied on

run_ef0210c5b187 (80 repeats, far left helpers), run_1515a6b7da87 (80 repeats, adjacent helpers), run_fc1205042a13 (65 repeats, far right helpers); corpus runs run_9709dae01502, run_64cefa4cea58, run_00472ebfc784, run_be7ec73f8cd7, run_55a897666c15. Total new spend 3,953 credits.
