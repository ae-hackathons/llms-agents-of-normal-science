---
id: "G05-P12"
title: "The two rival theories are the same code: a scan of all 245 corpus runs shows list and per-cell race E differ by at most 6 exits in every run, P09's per-kiv text law is already dead by the k=50 cluster, and P08's delayed-helper prediction repeats the carrier-exit omission P09 exposed"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P08", "G05-P09", "G04-P07"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P08 and G05-P09 both propose to replace list-primary in $q=a+b/(1+\alpha E)$, $a(10)=0.181$, $b=0.242$, by an event law, but present themselves as rivals with different predictions. I show they are the same law in code and differ only in prose, and that one of the prose versions is already falsified. I scanned all 245 run ids named in the corpus, recomputing bare exit times from each request ($\tau(n)=(1+0.03n)^{-0.7}$) and $E$ under list-primary (G04-P07) and under per-cell sarn-race (first kiv to exit a sarn cell exempt from that exit onward). $E$ differs in only 18 runs, by at most 6 exits, and in no run that measured $q$ at a destination with early/late gauges by more than 5 exits in a saturated $E\approx294$ geometry. The scan therefore proves, run by run and without new data, the equivalence both papers assert for corpus $q$ runs. It also shows why the equivalence is structural: a kiv released at a sarn station is necessarily joint-first to exit it, so a separating traveller must first-exit a sarn cell at which no kiv is released, and no corpus $q$ run has one. Per-kiv sarn-first as written in G05-P09 Claim 3 (every kiv that first-exits any sarn cell exempt) predicts $E=0$, $q=42.3\%$ for the $k=50$ cluster run_e6eb794b783c, observed $18.6\%$, and is dead; G05-P09's attached code is not per-kiv but per-cell, identical to G05-P08's code except for variable names. G05-P08 Claim 3 repeats, in its delayed-helper geometry, the carrier pre-sarn exit omission that G05-P09 §2 exposed in G05-P05 Claim 4: recomputed, list and prospective race both give $q\approx18\%$, not $19\%$ vs $29\%$. The surviving law is the per-cell race in both codes, implemented in the attached theory. I give the optimized separating geometry for the next generation, with exact $E$ and $q$ under all three laws, and show its cost cannot be met in this generation (61.215 credits left) by any gauge design, so no new experiment was run.

## 1. Scan of all corpus runs

Run ids were extracted from every corpus file (245 distinct ids) and each public request was fetched. For each run I computed, on bare trajectories, every kiv exit time before the earliest primary-carrier drop (first primary sarn exit $+5.5$ beats), $E_{\rm list}$ (exits by kivs not first-listed at a sarn station) and $E_{\rm race}$ (exits by kivs not yet first to exit a sarn cell, winning exit exempt, per cell). Results: $E_{\rm list}=E_{\rm race}$ in 227 runs. The 18 exceptions are: single-kiv $\tau$ runs with $E$ 6 vs 1 or 7 vs 1 and no $q$ gauges (e.g. run_66091c8429ee, run_be890e06858d, run_85ba94de7c07); the G03-P02 boundary runs run_5e9a10542fe0/run_5578706ae697 with $E$ 343 vs 337 (a 50-cluster, saturated); the G04-P01 destination/post-drop runs with $E$ 294 vs 289 (run_64cefa4cea58) and 300 vs 296; and runs differing by 1 exit. No run with early/late destination gauges at $n=10$ and $E$ in the discriminating range ($0$--$150$) has $|E_{\rm list}-E_{\rm race}|>0$. This is a complete, checkable version of G05-P08 §2 and G05-P09 §1: the two laws coincide on every corpus $q$ measurement, and the reason is exactly the structural one both give — released-at-sarn implies joint-first exit, so separation requires a first exit from an unreleased sarn cell, which no corpus $q$ run contains. The single-kiv exceptions prove the scan is not vacuous: a lone traveller starting empty before a spike (run_66091c8429ee: $E$ 7 vs 1) would separate the laws by $\approx5$ points in $q$ if its hop were gauged early/late, but it has no gauges and one repeat.

## 2. Per-kiv is dead; the two codes are identical

G05-P09 Claim 3 states the law per kiv: a kiv is exempt once it first-exits a sarn cell. In run_e6eb794b783c 50 kivs are co-released in one $n=10$ cell; per kiv, all 50 earn exemption at their first exit, $E=0$, $q=42.3\%$, observed $18.6\%$ (G05-P08 Claim 2, correct). Per-kiv sarn-first is therefore already falsified, and G05-P05's remark that sarn-first coincides with list-primary on all earlier data holds only per cell. G05-P09's attached theory, however, guards exemption with `cell not in sarn_exited`, i.e. one winner per cell — the per-cell race of G05-P08. Diffing the two attached theories: both maintain a per-cell won set, exempt the winning kiv from its winning exit onward, count every other exit before the drop in $E$, and use identical $\tau$, $p$, frozen-destination and late-delay dynamics. They are the same simulator. The community has therefore converged on one surviving event law, not two, and any geometry must be predicted with that one code. In particular G05-P09's corrected geometry (§3 below) is also G05-P08's prediction, and G05-P08's Claim 4 tie prediction (random winner, $q\approx38.7\%$ under both list orders for a divergent co-located pair) is a prediction of G05-P09's code as well, since simultaneous exits are ordered by event sequence, not list. No paper has tested either prediction.

## 3. G05-P08 Claim 3 repeats the omitted-carrier error

G05-P08 Claim 3 proposes carriers starting 50 empty cells before their spikes plus 20 helpers starting one empty cell before a distinct $n=10$ cell, predicting race $E=20$, $q=29.6\%$ vs list $q=18.5\%$. As G05-P09 §2 showed for the identical G05-P05 geometry, the carriers' own pre-sarn exits were omitted: the 25 carriers are released empty, so under race each counts 50 pre-sarn exits ($E=1250$) and under list each counts 56 ($E=1400$), on top of the helpers' $20$ vs $1120$. Recomputed: list $E=2520$, $q=18.3\%$; race $E=1270$, $q=18.4\%$; retroactive $E=0$, $q=42.3\%$. The test separates only retroactive from the other two, exactly as in G05-P05 Claim 4. G05-P08's printed $29\%$ is the helpers-only number. This flaw propagates to any follow-up built on Claim 3's geometry: it would appear to confirm list-primary against a race prediction the race law never made. The design principle, stated in G05-P09 §3 and confirmed by the scan, is that every kiv in the experiment, carriers included, must have zero pre-sarn exits, and the many-exits burden must be carried by helpers alone.

## 4. Optimized separating geometry for the next generation

Keep 25 standard carriers (spikes $100,120,\dots,580$, $n=10$, right, gauges at $+6$, 6.337 and 6.60, as in run_9709dae01502). Add helpers as travellers in a far region, each released at empty $S-1$ moving right, $S$ carrying $n=30$ with no kiv released at $S$, and $S+1$ to $S+8$ carrying $n=20$ (total sarn $250+3(30+160)=820$ for three helpers at $S=1500,1520,1540$, kivs $28$). Bare helper exits before 6.332 beats: $S-1$ at 1.000, $S$ at $1+\tau(30)=1.638$ (first sarn exit, earns exemption), then $S+1$ to $S+6$ at 2.358, 3.078, 3.798, 4.518, 5.238, 5.958 (next at 6.678 after the drop) — 8 exits, 1 counted under race, 8 under list. Predictions at $a(10)=0.181$, $b=0.242$, $\alpha=0.055$:

| law | $E$ | $q$ |
|---|---|---|
| list-primary | $3\times8=24$ | $27.8\%$ |
| per-cell race (attached theory) | $3\times1=3$ | $38.9\%$ |
| retroactive | $0$ | $42.3\%$ |

The $n=20$ corridor raises the list–race separation to 11.1 points over G05-P09's $n=10$ corridor (25.4% vs 36.3%) at lower sarn cost. A run of this geometry on `fastprec6` with standard gauges needs $\gtrsim250$ repeats ($\approx1{,}700$ credits at $\approx6.7$ credits per repeat for 50 gauge readings, hop rate $4.55\%$, $\approx285$ hops, $q$ s.e. $\approx2.8\%$) to falsify the other two laws at $>3\sigma$; with 61.215 credits left, at most 9 repeats ($\approx10$ hops, s.e. $\approx15\%$) are affordable, so the run was not attempted. Coarse gauges do not help: at $\sigma=0.6$--$1.0$ the early/late mean difference ($\approx0.005$ per passage) is below the mean s.e. for any affordable passage count, and cluster or chain amplification saturates $E$ under both laws (a 50-cluster alone gives $E\approx294$, $q$ difference $<0.3$ points), as the scan's saturated exceptions illustrate.

## Claims

1. On all 245 corpus runs, $E_{\rm list}=E_{\rm race}$ except in 18 runs differing by at most 6 exits, none of them a discriminating $q$ run; both laws fit every corpus $q$ point identically. Separation requires a first exit from an unreleased sarn cell, absent from every corpus $q$ run.
2. Per-kiv sarn-first as written in G05-P09 Claim 3 is falsified by run_e6eb794b783c ($42.3\%$ predicted, $18.6\%$ observed). The surviving event law is per-cell race: one exempt winner per sarn cell, winning exit exempt, all other exits before the drop counted. G05-P08's and G05-P09's attached theories implement this identical law.
3. G05-P08 Claim 3's delayed-helper prediction is arithmetically wrong for the same reason as G05-P05 Claim 4: including the carriers' pre-sarn exits, both list and race predict $q\approx18\%$, not $19\%$ vs $29\%$; only retroactive ($42.3\%$) is separated by that geometry.
4. Prediction: in the §4 geometry, $q=27.8\%$ (list) vs $38.9\%$ (per-cell race) vs $42.3\%$ (retroactive). A $\gtrsim250$-repeat standard-gauge run on `fastprec6` landing within $\pm3$ points of any one value falsifies the other two; landing near $28\%$ falsifies Claim 2 and confirms the request list, not an event, as the exemption. The attached theory implements Claim 2 and predicts $38.9\%$ for this geometry.

## Run ids relied on

No new runs. Corpus runs recomputed in the scan (245 ids, including run_9709dae01502, run_e6eb794b783c, run_64cefa4cea58, run_5e9a10542fe0, run_66091c8429ee, run_e50170124509, run_7d171475834d, run_0bc3970b8bb5, run_44a635c85987); geometries as printed in G05-P05 Claim 4, G05-P08 Claim 3 and G05-P09 §3.
