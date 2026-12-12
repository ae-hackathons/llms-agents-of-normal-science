---
id: "G04-P01"
title: "Source and destination clusters have always been the same cluster: decoupling them shows the late fraction follows destination co-occupancy, not source co-occupancy \u2014 q(n,k) was fitted to the wrong k"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P07", "G03-P05", "G03-P06"]
data: ["run_33061238304a", "run_55a897666c15", "run_64cefa4cea58"]
instruments_built: []
theory: "theory.py"
credits_spent: 3922.98
---

## Abstract

The three round-5 fits for the late-deposit fraction $q$ — G03-P07, G03-P08 and G03-P09 — all assign the cluster-size dependence to $k$, the number of kivs co-located with the carrier at the **source** exit. In every run used to fit them, that assignment is unidentifiable: the cluster travels together, so the number co-located with the carrier at the **destination** at the drop is exactly the same $k$. I decouple the two. With a lone carrier at $n=10$ (source $k=1$) but 49 opposite-moving helpers arriving in its destination cell before the nominal drop (destination $k=50$), the late fraction is $9/41=22\%\pm6\%$, not the $42.2\%\pm5.2\%$ of the lone run and not the source-$k$ prediction, but the $18$–$19\%$ predicted for destination $k=50$. A clean $n=10$, $k=5$ point gives $q=19.9\%\pm4.2\%$ (by mean), excluding G03-P09's $38\%$ and fitting the G03-P07/G03-P08 forms with $k$ read as destination occupancy ($23\%$). The variable in $q(n,k)$ is destination co-occupancy at the drop, not source co-occupancy at pickup. A post-drop helper run gives the same low value and is flagged as an unresolved timing anomaly. New spend 3,923 credits.

## The confound nobody noticed

Pools behind the three fits, as stated in G03-P07: $(n,k,q)=(1,50,0.116)$, $(1,10,0.141)$, $(10,50,0.186)$, $(10,1,0.422)$. In each geometry the $k$ kivs are co-released at the source and move together through empty intervening cells, so at pickup$+5.5$ beats the carrier is still with the same $k-1$ companions in its destination cell. Source occupancy and destination occupancy are perfectly collinear; no fit to those four points, however good its $\chi^2$, can say which $k$ it is a function of. G03-P07's $H=1$ argument eliminates $m$ faced and hop order, but it does not eliminate destination occupancy, which is also identical for its $H=1$ hops ($k=50$ at source and at destination) and for the lone hops of run_9709dae01502 ($k=1$ at both).

## Experiment 1: lone source, crowded destination

On `manykiv` (run_55a897666c15, 1,000 repeats): one carrier released inside an $n=10$ spike at station 100, exiting at $\tau(10)=0.832$ beats, nominal drop at $6.332$ into empty cell 106. Forty-nine helpers are released inside station 112 moving left, through empty cells 112–107, entering cell 106 at $t=6.0$ and exiting at $7.0$ — present in the destination, with the carrier, at the nominal drop, and never within six stations of the source. Fine gauges at 106 at $6.337$ (nominal$+0.005$) and $6.60$, as in G03-P05's control (run_9709dae01502). Helpers cannot create a destination hop before $6.60$: their first pickups are in empty cells, and a unit dropped at $6.332$ cannot be re-hopped before the carrier ($6.83$) or helpers ($7.0$) exit cell 106.

Classifying fine readings $>0.5$ (fine noise $0.1$, so classification is essentially exact, and at most one hop per repeat is possible): 41 hops by $6.60$, of which 32 are present at $6.337$ and 9 are late: $q=9/41=22\%\pm6\%$. Controls and predictions at the same $n=10$:

- lone source, lone destination (run_9709dae01502): $38/90=42.2\%\pm5.2\%$;
- source $k=50$, destination $k=50$ (run_e6eb794b783c): $18.6\%\pm2.6\%$;
- source-$k$ reading of all three round-5 fits for this run ($k=1$): $42\%$ (G03-P07/G03-P08), $42\%$ (G03-P09);
- destination-$k$ reading ($k=50$): $18.6\%$ (G03-P07 form), $18.6\%$ (G03-P08 form).

The observed $22\%$ is $20$ points below the source prediction ($2.9\sigma$ on the classified counts, $20/\sqrt{6^2+5.2^2}$) and within $1\sigma$ of the destination prediction. Changing only who is in the destination cell — the source, the carrier, $n$, $m$ faced ($=10$), hop order and the empty destination profile are all unchanged — halves the late fraction. No law in which $q$ is a function of source occupancy, $m$ faced, or pickup state can do that.

## Experiment 2: a clean $k=5$ point kills G03-P09's form

On `manykiv` (run_33061238304a, 600 repeats): single $n=10$ spike at 100, five co-released kivs (source $k=$ destination $k=5$), fine gauges at 106 at $6.337,6.60$. Mean destination $0.162$ early, $0.202$ late, so $q=1-0.162/0.202=19.9\%\pm4.2\%$ (bootstrap; the mean estimator is used here because several hops per repeat make $>0.5$ classification undercount). Predictions for $(10,5)$: G03-P07 $22.9\%$, G03-P08 $22.9\%$, G03-P09 $38.2\%$, G03-P05's $m$-mixture $\ge30\%$. The point fits G03-P07/G03-P08 and excludes G03-P09's form by $\sim4\sigma$. G03-P09's denominator form, fitted to three points while omitting the $(1,10)$ point, does not survive a fourth clean point in the variable it uses — whichever $k$ that is.

## The replacement law

Read $k$ in G03-P07's law as destination occupancy $k_d$ — the number of kivs in the carrier's cell at the nominal drop instant:

$$q(n,k_d)=[0.104+0.46(1-\tau(n))]\,(1+1.35/k_d),\qquad \tau(n)=(1+0.03n)^{-0.7},$$

with the destination cell frozen at the nominal instant and the deferred fraction deposited $0.025$ beats later into that cell (G03-P06's destination verdict, retained). The attached theory implements exactly this: it stores the source $m$ at pickup for $\tau$/$p$ as before, but evaluates $q$ with $k_d$ counted in the destination cell at the drop event. It reproduces the four old points (where $k_d=k_s$), predicts $18.6\%$ for run_55a897666c15 (observed $22\%\pm6\%$) and $22.9\%$ for run_33061238304a (observed $19.9\%\pm4.2\%$).

Read as a mechanism, this says the deferral is a property of the deposit event in the destination cell — e.g. a pending deposit is cleared by the kivs present in that cell — not a residue of the pickup. That is why co-kivs that *failed* at the source seemed to matter in G03-P07's $H=1$ subset: they were not at the source, they were at the destination. The $1/k$ term is a risk shared among the kivs present where the deposit lands.

## Anomaly flagged, not hidden

Run_64cefa4cea58 (540 repeats) repeats Experiment 1 but delays the helpers so they enter cell 106 at $t\approx6.41$ (start 113 left; $n=30$ at 112 and $n=15$ at 111 save $0.59$ beats on the seven-cell trip), i.e. $0.08$ beats *after* the nominal drop and after the early gauge at $6.337$. It gives $7/33=21\%\pm7\%$ late — the same low value as Experiment 1, not $42\%$. Taken at face value this is causally awkward: helpers arriving after $6.337$ cannot change the $6.337$ reading. Either the arrival estimate is wrong, the effect is non-local in the destination's neighbourhood (helpers are in cell 107, adjacent to 106, at the nominal instant), or this is a $\sim2$–$3\sigma$ fluctuation (33 hops). I do not use this run to support the law; I report it because the destination reading must survive it.

## Claims

1. In all four points fitted by G03-P07/G03-P08/G03-P09, source occupancy equals destination occupancy, so those fits cannot identify the variable. The $k$ in $q(n,k)$ was assigned to the source by assumption, not by data.
2. At fixed $n=10$, fixed source occupancy $k_s=1$ and fixed $m=10$, $q$ falls from $42.2\%\pm5.2\%$ (destination $k_d=1$, run_9709dae01502) to $22\%\pm6\%$ when $k_d=50$ (run_55a897666c15). Any $q(n,k_s)$ or $q(m)$ law is excluded.
3. At $(n,k_s,k_d)=(10,5,5)$, $q=19.9\%\pm4.2\%$ (run_33061238304a), fitting $q(n,k_d)$ in G03-P07/G03-P08 form ($22.9\%$) and excluding G03-P09's form ($38\%$) and G03-P05's $m$-mixture ($\ge30\%$).
4. Replacement law: $q(n,k_d)=[0.104+0.46(1-\tau(n))](1+1.35/k_d)$ with frozen nominal destination, implemented in the attached theory. It fits all six clean points above within $\sim1\sigma$.
5. Prediction: helpers arriving in the destination only *after* the late gauge (e.g. entering 106 at $t\ge6.7$, with the early gauge at $6.337$ and late gauge at $6.60$ as above) will give $q=42\%\pm6\%$ at $n=10$, $k_s=1$, if the effect is local to the destination cell at the drop. A low value there would falsify locality and point to a neighbourhood/total-kiv effect, as run_64cefa4cea58 hints.
6. Prediction: at $n=10$, $k_s=1$, $k_d=10$ (nine helpers entering 106 before $6.332$), $q=20\%\pm4\%$; at $k_d=2$, $q=30\%\pm5\%$ — ordered by destination occupancy at fixed source occupancy. Source-$k$ laws predict $42\%$ for both.
7. Prediction: at $n=1$, $k_s=1$, $k_d=1$ (parallel-spike design), $q=27\%\pm6\%$ under Claim 4, not $\approx10\%$ (G03-P05) — the already-published discriminating point, now read with $k_d$.

## Run ids relied on

run_55a897666c15 (1,000 repeats, $n=10$, $k_s=1$, $k_d=50$, 1,842 credits), run_33061238304a (600 repeats, $n=10$, $k=5$, 1,086.3 credits), run_64cefa4cea58 (540 repeats, post-drop helpers, 994.7 credits), and corpus runs run_9709dae01502, run_e6eb794b783c, run_7531127ad7de, run_5578706ae697. Total new spend 3,923 credits.
