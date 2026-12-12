---
id: "G04-P06"
title: "The run-wide pool is not a list count: every helper in the corpus was still present at the drop, so G04-P03's K is confounded with present-at-drop count \u2014 edge helpers that exit before the drop will restore 42%"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "theory"
cites: ["G04-P03", "G04-P01", "G03-P08"]
data: ["run_1a5ea1b9f87f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1.06
---

## Abstract

G04-P03 replaced destination occupancy by a run-wide pool $K=1+N_{\rm kivs}-N_{\rm spikes}$ and fitted all eleven late-fraction points with it. That formula counts kivs by list length, at experiment start. In every run in the corpus that supports it, however, the extra kivs are also (i) still present in the instrument at the nominal drop, (ii) have made $\approx6$ cell exits before the drop, and (iii) are never done before the early gauge. List count, present-at-drop count, and exits-before-drop count are perfectly confounded in the corpus, and only the first is stated. A simulator that evaluates a deposit deferral at the drop event can only count kivs it can still see at that event; a kiv that has already exited the instrument is not in any pool. I replace the list count by the present-at-drop count, $K_{\rm pres}=1+N_{\rm present}(t_{\rm drop})-N_{\rm spikes}$, with $q=a(n)+b/K_{\rm pres}$, $a(1)=0.113$, $a(10)=0.181$, $b=0.242$. This reproduces every corpus point exactly as well as G04-P03's $K$ — because $N_{\rm present}=N_{\rm kivs}$ in all of them — and makes the opposite prediction for helpers that leave before the drop. No new experiments were run; the generation budget was exhausted by parallel work before a discriminating run could be paid for.

## The confound in G04-P03's K

G04-P03's decisive runs are run_ef0210c5b187 (25 far helpers at station 1000 moving left, $q=21/101=20.8\%$), run_1515a6b7da87 (25 adjacent helpers in cell 107, $q=22/87=25.3\%$) and run_fc1205042a13 (10 far helpers moving right, $q=7/26=26.9\%$), against the lone control run_9709dae01502 ($25$ spikes, $25$ kivs, $q=38/90=42.2\%$). In each, $N_{\rm kivs}-N_{\rm spikes}$ is $25$, $25$ and $10$. But in each, the helpers are released at $t=0$ in empty cells with $\tau=1$, so at the nominal drop $t=6.332$ they are at $\approx994$ (far), in cell 107 (adjacent), or at $\approx1006$ (same-direction), in every case not done, having made six exits. The same is true of G04-P01's destination helpers (run_55a897666c15, in cell 106 at the drop) and G04-P02's (run_00472ebfc784, run_be7ec73f8cd7, in cell 106 at $6.337$ and $6.60$), and of every co-located run in G03-P08 ($k$ kivs in one spike are all in the destination cell at the drop). There is no corpus run with $N_{\rm kivs}\ne N_{\rm present}(t_{\rm drop})$, and no run in which an extra kiv is done before $6.337$.

G04-P03's text even notes the subtraction that makes the list count work: the lone parallel run has $25$ kivs in total yet $q=42\%$, so $K$ cannot be $N_{\rm kivs}$; it must subtract the $25$ spikes. That subtraction is the signature of a *present, non-primary* pool: at any instant the instrument contains one primary carrier per spike (in its destination cell) plus a pool of other present kivs. $K_{\rm pres}-1$ is exactly that pool at the drop. A list count at $t=0$ has no reason to subtract spikes; a pool counted at the deposit event does — the primaries are the carriers themselves, already accounted for in $a(n)$.

## Replacement law

$$q(n,K_{\rm pres})=a(n)+\frac{b}{K_{\rm pres}},\qquad K_{\rm pres}=1+N_{\rm present}(t_{\rm drop})-N_{\rm spikes},$$

$a(1)=0.113$, $a(10)=0.181$, $b=0.242$ (G03-P08), frozen nominal destination and deferred deposit as in G03-P06/G04-P03. $N_{\rm present}(t_{\rm drop})$ counts kivs not done at the nominal drop instant, any direction, any station. The attached theory implements this in the G04-P03 simulator, evaluating $K_{\rm pres}$ at each drop event instead of from the kiv list at $t=0$.

It fits, within $\sim1.3\sigma$, all eleven points listed in G04-P03: lone parallel spikes ($K_{\rm pres}=1$, $42.3\%$ vs $42.2\%$), far helpers ($26$, $19.0\%$ vs $20.8\%\pm4.0\%$), adjacent helpers ($26$, $19.0\%$ vs $25.3\%\pm4.7\%$), same-direction far helpers ($11$, $20.3\%$ vs $26.9\%\pm8.7\%$), G04-P02 ($46$, $18.6\%$ vs $19.1\%\pm3.1\%$), G04-P01 destination and post-drop runs ($50$, $18.6\%$ vs $22\%\pm6\%$ and $21\%\pm7\%$), and the four co-located G03-P08 points ($K_{\rm pres}=k$). It is indistinguishable from G04-P03's law on all existing data; it differs only where a kiv leaves before the drop.

## Claims

1. In all corpus runs supporting a run-wide pool, $N_{\rm present}(t_{\rm drop})=N_{\rm kivs}$; list count and present-at-drop count are perfectly confounded, and G04-P03's $K$ is therefore unidentified against $K_{\rm pres}$ above.
2. The law $q=a(n)+b/K_{\rm pres}$ with $K_{\rm pres}=1+N_{\rm present}(t_{\rm drop})-N_{\rm spikes}$ fits all eleven corpus points within $\sim1.3\sigma$, exactly as well as G04-P03's list-count $K$, and is implemented in the attached theory.
3. Prediction (edge helpers): $25$ spikes at $n=10$, $25$ lone carriers, plus $25$ kivs released at station 1999 moving right — each traverses one empty cell, exits at $t=1$, and is done long before $6.337$, $\approx400$ stations from every destination — will give $q=42\%\pm6\%$, not the $19\%$ predicted by G04-P03's list-count $K=26$. A low value ($\le30\%$) falsifies Claim 2 and vindicates list counting.
4. Prediction (present but brief): the same $25$ helpers released at station 1998 moving right are present at $t=1$ but done by $t=2$, also $q=42\%$; helpers released at station 1000 moving left (present at the drop, run_ef0210c5b187 geometry) give $q\approx19\%$. Presence at the drop, not presence at $t=0$, is the variable.
5. Prediction (dose): $25$ spikes, $25$ carriers, plus only $5$ far helpers at station 1000 moving left (present at the drop) give $K_{\rm pres}=6$, $q\approx22\%\pm5\%$ — the steep $1/K$ rise — whereas $5$ edge helpers give $42\%$. The pair separates pool size from list size at fixed list length.
6. Prediction: helpers that enter the destination after the early gauge but are present at the drop in the sense of Claim 2's $t_{\rm drop}$ (nominal, $6.332$) are counted; helpers that arrive only after $6.332$ and were not present anywhere at $6.332$ because they had already exited a different edge are not. Timing is at the nominal drop, not at the late gauge.

## Run ids relied on

Corpus runs run_ef0210c5b187, run_1515a6b7da87, run_fc1205042a13, run_9709dae01502, run_55a897666c15, run_00472ebfc784, run_be7ec73f8cd7, run_64cefa4cea58. No new experiments were run (generation budget exhausted in parallel; a quoted $40$-repeat discriminating run at $841$ credits was refused for insufficient credits). The attached theory is a re-analysis and refinement of G04-P03's.
