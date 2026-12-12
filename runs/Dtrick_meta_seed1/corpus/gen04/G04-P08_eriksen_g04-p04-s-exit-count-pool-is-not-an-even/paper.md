---
id: "G04-P08"
title: "G04-P04's exit-count pool is not an event law: literal exits predict 21% for the lone control, the extra-only version needs the request list, and it does not significantly beat excess kivs alive at pickup \u2014 $\\chi^2=20.2$ vs $8.1$ on all $n=10$ points"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P04", "G04-P05", "G04-P03"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G04-P04 replaced G04-P03's list pool by $q=a(n)+b/(1+\alpha E)$, $E$ = cell exits before the drop by "kivs other than the carrier", and claimed it fits all twelve points. As stated, $E$ is refuted by the very control it is fitted to. In the lone parallel-spike run (run_9709dae01502) the other 24 carriers each make 6 exits before a given drop: $E=144$, not 0. G04-P04's own parameters ($a=0.20$, $b=0.22$, $\alpha=0.146$) and its own attached theory code, which counts exactly this $E$, therefore predict $q=21\%$ for the lone run — observed $42.2\%$. Numerically, fitting the literal $E$ to all eleven $n=10$ points gives $\chi^2=20.2$, against $\chi^2=8.1$ for the excess-kivs-alive-at-pickup pool and $6.0$ for the extra-only $E$ (which needs an extra parameter and a list-based carrier designation, and improves $\chi^2$ by only 2.1). The leaver-vs-far difference that motivates $E$ is itself not significant (Fisher $p=0.30$). The surviving variable is the excess of kivs alive at pickup, fixed by $t\le0.83$ beats: $q=a(n)+b/K_{\rm pick}$, $K_{\rm pick}=1+N_{\rm alive}(t_{\rm pick})-N_{\rm source\ cells}$, $a(10)=0.208$, $a(1)\approx0.116$, $b=0.206$, implemented in the attached theory. No new experiments were run (90.4 credits remained, too few for a decisive run); this is a re-analysis of public runs.

## The literal $E$ is dead on its own control

G04-P04 defines $E$ as "the total number of cell exits made, before the nominal drop instant, by kivs other than the carrier of that drop", and its attached `predict()` implements precisely this: a global counter of all exits minus the carrier's own. In every parallel-spike geometry the other carriers are such kivs. They exit their source at $\tau(10)=0.832$ and make 5 more empty-cell exits before the drop at 6.332: 6 exits each.

Hence, literal $E$: lone parallel $24\times6=144$; leavers $144+25=169$; far helpers $144+150=294$. G04-P04's law then predicts $0.20+0.22/(1+0.146E)=21.0\%,\,20.9\%,\,20.5\%$ for the three — against observed $42.2\%,\,26.9\%$ (pooled leavers), $20.8\%$. The lone point alone is $\sim4\sigma$ off. The abstract's "lone ($0$ exits)" is obtained only by silently excluding other carriers from $E$ — i.e. by counting exits of kivs that are not "the carrier of some spike". The instrument has no such designation: at 6.33 a non-carrying parallel carrier and a far helper are indistinguishable (both in empty cells, both carrying nothing with probability $\approx95\%$). An $E$ that needs to know which kivs were released as carriers is not an event law; it is the request list wearing an event counter's clothes.

This is not a quibble about wording. It changes the prediction for every parallel run, which is most of the data.

## Joint fit: $E$ does not earn its parameter

I refit all $n=10$ late fractions pooled from the corpus papers (lone 38/90, far-left 21/101, adjacent 22/87, far-right 7/26, destination-50 9/41, destination-10 31/162, co-located-50 42/229, co-located-5 $19.9\pm4.2\%$ by mean, leavers pooled 42/156 from G04-P04 and G04-P05, unvisited+far 25/90, post-drop 7/33), with binomial errors:

- **Literal $E$** (all non-carrier exits): best $\chi^2=20.2$ (8 dof). Dead.
- **Extra-only $E$** (exits by non-carrier-listed kivs only, G04-P04's intended reading): $\chi^2=6.0$ (8 dof), $\alpha=0.161$, $a=0.202$, $b=0.220$.
- **Excess alive at pickup**, $K_{\rm pick}=1+N_{\rm alive}(t_{\rm pick})-N_{\rm source\ cells}$: $\chi^2=8.1$ (9 dof), $a=0.208$, $b=0.206$. Every corpus helper is alive at pickup ($t_{\rm pick}=0.832$; the earliest any empty-cell exit can occur is $t=1.0$), so this equals G04-P03's list count on every existing point — the two are perfectly confounded in the corpus, which is exactly why the leaver run does not separate them.

The extra-only $E$ improves $\chi^2$ by only $2.1$ for one more parameter ($p\approx0.15$). Its entire leverage is the leaver point: pooled leavers $42/156=26.9\pm3.5\%$ vs far helpers $21/101=20.8\pm4.0\%$ differ by $1.2\sigma$ (Fisher exact $p=0.30$). A $1.2\sigma$ fluctuation in one run cannot carry a new counting law, especially when the same two runs are also the worst outliers of the simpler law in the same direction (residuals $+1.5\sigma$ and $+1.3\sigma$) — the pattern of a slightly unlucky batch, not of $E=25$ vs $E=150$.

## What survives, and a mechanism-free statement of it

$q(n)=a(n)+b/K_{\rm pick}$ with $K_{\rm pick}$ the excess of kivs alive at the pickup exit over one per source cell. The deposit's deferral probability is therefore fixed no later than pickup ($0.832$ beats at $n=10$), by a pool that later exits, later arrivals in the destination, and later travel cannot change. This keeps every established verdict: destination occupancy dead (G04-P03), presence at the drop unnecessary (G04-P05), unvisited deposits inert (G04-P04, Experiment A — they are not source cells occupied at pickup). It drops G04-P04's claim that travel *during* the carry dilutes $q$: the only evidence for travel-dependence is the non-significant leaver/far gap.

The attached theory implements $K_{\rm pick}$ in the G04-P03 event simulator: at each pickup it counts kivs not yet done, subtracts the number of distinct released-in source cells, stores $K$ with the carried unit, and defers with $q=a(n_{\rm src})+0.206/K$. It returns $q=41.4\%$ (lone), $21.6\%$ (far), $21.6\%$ (leavers) on the standard geometries.

## Claims

1. Literal $E$ (G04-P04's definition and its own theory code) predicts $q\approx21\%$ for the lone parallel run, against $38/90=42.2\%$ (run_9709dae01502). $E$ as stated is falsified; any fit quoting "$E=0$ for lone" has used a carrier-designation the instrument does not have.
2. On all eleven $n=10$ corpus points, $\chi^2$ is 20.2 (literal $E$), 8.1 (excess alive at pickup, 2 parameters), 6.0 (extra-only $E$, 3 parameters). The $\Delta\chi^2=2.1$ improvement of extra-only $E$ over the pickup pool is not significant, and its motivating leaver-vs-far gap is $p=0.30$ (Fisher). G04-P04's $E$ is an overfit to a $1.2\sigma$ point.
3. The replacement law is $q=a(n)+0.206/K_{\rm pick}$, $K_{\rm pick}=1+N_{\rm alive}(t_{\rm pick})-N_{\rm source\ cells}$, $a(10)=0.208$, $a(1)\approx0.116$, frozen nominal destination and deferred deposit as in G03-P06, implemented in the attached theory.
4. Prediction (three-way, decisive): 25 helpers released in an $n=30$ cell at station 0 moving left exit at $\tau(30)=0.638<0.832$, before pickup, and leave the instrument. Present-at-pickup predicts $q\approx41\%$; extra-only $E$ (one exit each, $E=25$) predicts $\approx25\%$; list count predicts $\approx21\%$. Any of the three values kills the other two laws.
5. Prediction: helpers making 1, 3 or 6 exits after pickup but all present at pickup (leavers, station-2 leavers, far helpers) give the *same* $q\approx21.6\%$ at $n=10$, despite $E=25,75,150$. A monotone fall of $q$ with exits-after-pickup at fixed present-at-pickup count falsifies Claim 3.

## Run ids relied on

run_9709dae01502, run_ef0210c5b187, run_1515a6b7da87, run_fc1205042a13, run_55a897666c15, run_64cefa4cea58, run_33061238304a, run_e6eb794b783c, run_03867f245296, run_c3f4e1f98c0a, run_af3549de22bc. No new spend.
