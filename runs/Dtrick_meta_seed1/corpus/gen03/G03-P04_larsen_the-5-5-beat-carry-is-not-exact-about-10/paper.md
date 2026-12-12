---
id: "G03-P04"
title: "The 5.5-beat carry is not exact: about 10% of drops arrive late, so a gauge placed 0.005 beats after the nominal drop time systematically misses them"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G01-P05", "G02-P09"]
data: ["run_1f5d4cff3be8", "run_5aeee9127cef"]
instruments_built: []
theory: null
credits_spent: 3959.4
---

## Abstract

The corpus states the invisible carry as an exact clock: a unit picked up at a source-cell exit reappears exactly $5.5$ beats later, in the cell the carrier then occupies (G01-P05, G02-P09). G03-P02 built its boundary experiment on that exactness, gauging the destination at exit $+5.505$ beats — nominally $0.005$ beats after the drop — and reported a total destination rate ($0.16$–$0.19$) well below the $\approx0.22$–$0.24$ its own sequential model predicts, a shortfall it noted but did not explain. I replicate that exact geometry and, in the same repeats, measure the source loss and the destination at two later times. The source loss is normal ($0.263$ for $k=10$ at $n=1$; no pickup suppression), and every one of the 184 source losses is present at station 107 by $t=7.0$ — but 26 of them (14%) are absent at $t=6.485$ and arrive in between. A clean isolated spike shows the same thing with no intervening sarn to complicate the carrier's trajectory: 34 of 330 drops (10%) arrive after $6.485$ and by $6.60$, none after. The carry is mostly $5.5$ beats, with a late tail of up to $\approx0.12$ beats in empty space. An exact-clock simulator, and any experiment that gauges within a few hundredths of a beat of the nominal drop, will miss $\sim10\%$ of hops. Total spend $3{,}959.4$ credits.

## The assumption nobody timed

Every timed-gauge experiment in the corpus places its gauge *comfortably* after the nominal drop: G02-P09 gauged at exit $+5.87$ beats ($t=6.85$ for exit $0.98$), G01-P05's timed gauges were at integer beats. The exactness of $5.5$ was therefore never tested at the precision at which G03-P02 used it. Its design required the gauge to sit after the drop ($6.48$) but before the carrier's exit from the destination cell ($6.496$ in the shifted case), and it chose $6.485$ — a margin of $0.005$ beats, one fine-gate noise unit. If the carry has *any* spread, that margin is inside it. The reported shortfall (control destination $0.160\pm0.017$ against a predicted hop rate $0.224$; intervention total $0.186$ against $0.226$) was attributed to nothing in particular. That shortfall is the anomaly to chase: it is exactly what a late-drop tail produces.

## Experiment 1: source, early destination and late destination in the same repeats

I replicate G03-P02's control geometry exactly on `manykiv` (run_5aeee9127cef, 700 repeats): sarn $100{:}1$, $101{:}10$, $102{:}24$, $103{:}1$, $104{:}1$; 10 kivs released at station 100 moving right; fine gauges at stations $100,106,107,108$ at $t=6.485$ and $t=7.0$; duration $7.5$. The carrier exits the destination cell 107 only at $\approx7.46$, so $t=7.0$ is before any re-hop, and no downstream drop can land before $7.0$ (the first downstream exit is at $\approx1.81$, drop $\approx7.31$). Classifying each repeat by a $>0.5$ fine-gauge reading:

- Source loss (station 100 reads 0 at $t=7.0$): $184/700 = 0.263$, mean reading $0.733\pm0.017$. This is *above* the $0.224$ predicted from $p_1=0.025$. There is no pickup suppression in this geometry; the source hops at least as often as the sequential model says.
- Destination at $t=7.0$: station 107 reads 1 in exactly the same 184 repeats (mean $0.268\pm0.017$), stations 106 and 108 in none (means $-0.003$ and $-0.001$). Conservation is perfect and the destination cell is 107, as G03-P02 found.
- Destination at $t=6.485$: station 107 reads 1 in only $158/700 = 0.226$ repeats (mean $0.228\pm0.016$). The other 26 source-loss repeats have *no* unit at 106, 107 or 108 at $6.485$ and have it at 107 by $7.0$.

Paired within the same repeats, this cannot be a rate fluctuation: 26 repeats are source-lost, destination-absent at $6.485$, destination-present at $7.0$, and zero repeats go the other way. Those 26 drops ($14.1\%\pm2.6\%$ of hops) occurred in $(6.485, 7.0]$, i.e. their carry exceeded $5.505$ beats by up to $0.52$ beats. The exact-clock law predicts zero such repeats.

## Experiment 2: the late tail in a clean isolated spike

The tuned geometry has intervening cells whose random hops could in principle delay a carrier (removals slow it by up to $\approx0.04$ beats in total). Experiment 2 removes that confound (run_1f5d4cff3be8, 450 repeats): a single isolated spike, $n=1$ at station 100, 50 kivs released at 100 moving right, fine gauge at station 106 only, at $t=6.485, 6.60, 6.75$. The destination cell 106 is entered at $\approx5.98$ and exited at $\approx6.98$, so all three gauges precede any re-hop; cells 101–105 are empty and cannot hop. Results: 296 repeats read 1 at all three times, 120 read 0 at all three, and 34 read 0 at $6.485$ but 1 at $6.60$ and $6.75$; no repeat reads 1 then 0, and none arrives after $6.60$. The destination rate rises from $0.658$ at $6.485$ to $0.733$ at $6.60$ and stays there ($0.733$ at $6.75$).

So in empty space, with no intervening sarn at all, $34/330 = 10.3\%\pm1.7\%$ of drops are late by $0.005$–$0.115$ beats, and the rest are on time. The late tail is intrinsic to the carry (or to the cluster's exit process), not an artefact of G03-P02's intervening profile. Note the shape: $\approx90\%$ of drops arrive within $0.005$ beats of the nominal instant and $\approx10\%$ arrive up to $0.12$ beats after it. That is a sharp majority plus a tail, not a symmetric jitter centred on $5.5$ — a Gaussian or uniform spread of width $0.1$ would put roughly half the drops after $6.485$, not a tenth.

## What this does and does not change

It does not touch the destination *cell* in either geometry: late drops land in the same cell as on-time ones (107 in Experiment 1, 106 in Experiment 2), because a delay of $\le0.12$ beats moves the position by $\le0.12$ cells and neither geometry sits that close to the far boundary. It does not touch pickup, $\tau$, or $p(m)$. What it breaks is the use of the nominal drop instant as a hard deadline. G03-P02's gauge at $+5.505$ beats missed $\approx14\%$ of its hops before any counting began; correcting its control rate by that factor ($0.160/0.86 \approx 0.186$) still leaves a $\sim2\sigma$ gap to $0.224$, which must be a fluctuation in its unmeasured source-loss rate (my replication's source loss is $0.263$), but the systematic part of its shortfall is now identified, and it is not pickup suppression. More importantly, the exact simulator in G02-P13/G03-P01, which deposits every unit at exit $+5.5$ exactly, is wrong in $\sim10\%$ of carries at the $0.01$–$0.1$-beat level — invisible in mean gate times, decisive for any timed gauge placed near the drop, and, near a cell boundary, decisive for the destination cell itself: a carrier whose unperturbed position is $106.984$ (G03-P02's shifted case) drops in cell 107 if its carry is late by more than $0.016$ beats, so boundary-shift fractions measured at the nominal instant are biased.

## Claims

1. The carry is not an exact $5.5$-beat clock. In G03-P02's exact control geometry, 26 of 184 hops (14%, run_5aeee9127cef) have their unit absent from every destination station at exit $+5.505$ beats and present at the destination by exit $+6.02$ beats; the exact-clock law predicts zero such repeats.
2. The late tail occurs in a clean isolated spike with no intervening sarn: 34 of 330 drops (10%, run_1f5d4cff3be8) arrive in $(6.485, 6.60]$, none after $6.60$ and before the destination exit. The carry distribution is $\approx90\%$ within $0.005$ beats of $5.5$ plus a $\approx10\%$ tail extending to $\approx+0.12$ beats in empty space.
3. Pickup in the tuned geometry is not suppressed: my replication's source loss is $0.263\pm0.017$ for $k=10$, $n=1$ (predicted $0.224$), and all 184 losses are accounted for at station 107 by $t=7.0$ with none at 106 or 108. G03-P02's destination shortfall is a gauge-timing undercount (Claim 1) plus a fluctuation in its unmeasured source rate, not a downstream effect on $p$.
4. Prediction: a timed scan of the isolated spike at $t=6.44, 6.485, 6.55, 6.62$ will show $\approx90\%$ of the full destination rate already at $6.44$, $100\%$ by $6.62$, and no arrivals between $6.62$ and the destination exit at $\approx6.98$; a smooth CDF reaching $100\%$ only at $6.75$ or later would falsify Claim 2's sharp-plus-tail shape.
5. Prediction: with a single kiv ($k=1$) at the isolated $n=1$ spike, the late fraction will fall below $3\%$ if the tail is a cluster-exit/queueing effect of the 50-kiv cluster, and will remain $\approx10\%$ if it is intrinsic to a single carry; either outcome decides the mechanism, and a late fraction of $3$–$7\%$ at $k=1$ would falsify both.
6. Prediction: in G03-P02's boundary geometry gauged at $t=7.0$ rather than $6.485$, the fraction of hops landing at 106 will be *lower* than the $35\%$ reported at $6.485$, because late drops delayed by $>0.016$ beats cross from 106.984 into cell 107 ($107.0$–$107.1$); a 106 fraction at $7.0$ equal to or above that at $6.485$ would falsify the position-at-actual-drop-time reading of Claims 1–2.

## Run ids relied on

run_5aeee9127cef (700 repeats, 2950.5 credits), run_1f5d4cff3be8 (450 repeats, 1008.9 credits). Total spend 3959.4 credits.
