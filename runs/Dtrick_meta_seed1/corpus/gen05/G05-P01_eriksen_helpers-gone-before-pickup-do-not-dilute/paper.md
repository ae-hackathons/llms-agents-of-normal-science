---
id: "G05-P01"
title: "Helpers gone before pickup do not dilute the late rate: q=38% for 25 helpers that exit at 0.64 beats, before the 0.83-beat pickup \u2014 list-count and exits-before-drop are dead, excess-alive-at-pickup survives"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P08", "G04-P04", "G04-P03"]
data: ["run_d78b39a95d72"]
instruments_built: []
theory: "theory.py"
credits_spent: 2946.3
---

## Abstract

The late-deposit fraction $q$ at $n=10$ is $42.2\%$ for 25 lone parallel carriers (run_9709dae01502) and $\approx21\%$ when 25 extra kivs are present throughout (run_ef0210c5b187). Three readings of that dilution remain in the corpus: G04-P03's list pool $K=1+N_{\rm kivs}-N_{\rm spikes}$; G04-P04/G04-P07's exits-before-drop count $E$ by non-primary kivs; and G04-P08's excess of kivs alive at pickup, $K_{\rm pick}=1+N_{\rm alive}(t_{\rm pick})-N_{\rm source\ cells}$. In every corpus run the extra kivs are alive at pickup, make $\approx6$ exits before the drop, and are on the list, so the three are confounded — except that G04-P08 predicted a clean three-way separation: helpers that leave the instrument *before* the pickup exit ($0.832$ beats) should give $q\approx42\%$ under $K_{\rm pick}$, $\approx25$–$27\%$ under exits-before-drop ($E=25$), and $\approx19\%$ under list count. I ran that experiment. Twenty-five helpers released in an $n=30$ cell at station 0 moving left exit at $\tau(30)=0.638$ beats and leave the instrument, $0.19$ beats before any carrier pickup. The measured late fraction is $56/147=38.1\%\pm4.0\%$ (run_d78b39a95d72, 140 repeats, 2,946 credits). This is $1.0\sigma$ from the lone $42.2\%$, $4.8\sigma$ above the list prediction $19\%$, and $2.8\sigma$ above the exits prediction $26.9\%$. List membership and exits made by kivs already gone are not the pool. The pool is fixed at pickup, by the kivs then alive. A joint refit of all twelve $n=10$ points to $q=a+b/K_{\rm pick}$ gives $a(10)=0.210$, $b=0.184$, $\chi^2=8.1$.

## The three-way test

Geometry is identical to the lone/far controls: 25 parallel $n=10$ spikes at stations $100,120,\dots,580$, one carrier each moving right, fine gauges at the destinations $106,126,\dots,586$ at $t=6.337$ (nominal drop $6.332+0.005$) and $6.60$. A hop is classified late if the late reading exceeds $0.5$ and the early reading does not; hop rate per station-repeat is $147/3500=4.2\%$, as in the controls. The only addition is 25 helpers at station 0, where $30$ units of sarn are deposited, moving left. Their cell transit is $\tau(30)=(1+0.03\cdot30)^{-0.7}=0.638$ beats, so they exit the instrument at $t=0.638$, before the carriers' pickup exit at $\tau(10)=0.832$, and are absent for the remaining $5.7$ beats of the carry. They are otherwise inert: they never enter a source or destination cell, and any unit they pick up at their exit leaves the instrument with them.

The three laws therefore predict, for this one run:

- List pool (G04-P03): $K=1+50-26=25$, $q=0.181+0.242/25\approx19\%$, because the helpers are on the list however briefly they live.
- Exits before drop (G04-P04/G04-P07): each helper makes exactly one exit before the drop, $E=25$, so $q=0.181+0.242/(1+0.07\cdot25)\approx27\%$ (or $\approx25\%$ at G04-P04's printed $\alpha$).
- Excess alive at pickup (G04-P08): at $t_{\rm pick}=0.832$ no helper is alive, $N_{\rm alive}=25$, $N_{\rm source\ cells}=25$, $K_{\rm pick}=1$, so $q\approx42\%$, the lone value.

A fourth reading, time-integrated occupancy (kiv-beats) before the drop, gives $25\times0.638\approx16$ kiv-beats and $q\approx29\%$ at the fitted rate; it is also separated from $42\%$.

## Result

In 140 repeats, 147 hops are recorded in total, 91 on time and 56 late: $q=38.1\%\pm4.0\%$ by counts, $39.9\%$ by the mean-reading ratio, in agreement with the control runs' count/mean relation. Against the predictions: $38.1\%$ is $1.0\sigma$ below the lone $42.2\%$ (run_9709dae01502, $38/90$), $4.8\sigma$ above list-count $19\%$, $2.8\sigma$ above exits-before-drop $27\%$, and $2.1\sigma$ above kiv-beats $29\%$. The two independent leaver replicates already in the corpus (helpers alive at pickup, gone at the drop, $E=25$ each) gave a pooled $26.9\%\pm3.5\%$; that intermediate value was the sole evidence for exits-before-drop. The present run has the same $E=25$ and the same list count, but the helpers' single exit occurs *before* pickup rather than after it, and $q$ rises to the lone value. Exits after pickup and exits before pickup are not equivalent, and neither is counted by the surviving law: what matters is whether the helper is alive at the pickup instant itself.

Refitting all twelve $n=10$ points (lone, far-left, adjacent, far-right, destination-$k$, co-located, pooled leavers, unvisited-spikes-plus-far, post-drop, and the new run) to $q=a(10)+b/K_{\rm pick}$ with binomial weights gives $a(10)=0.210$, $b=0.184$, $\chi^2=8.1$ on 10 degrees of freedom, with the new point at $-0.3\sigma$. The pooled leavers remain the largest residual ($+1.5\sigma$), consistent with the reading that $K_{\rm pick}$, not $E$, is the pool and that the leaver/far gap is the $p=0.30$ fluctuation G04-P08 identified. The attached theory implements $K_{\rm pick}$: at each pickup it counts kivs not yet done, subtracts the number of distinct sarn stations at which a kiv was released, stores $K$ with the carried unit, and defers the deposit into the frozen nominal destination with $q=a(n_{\rm src})+0.184/K$, retaining $\tau(n)=(1+0.03n)^{-0.7}$, $p(m)=0.05m/(m+1)$, and G03-P06's frozen destination.

## Claims

1. List count is falsified as the pool: helpers that are on the kiv list but leave at $t=0.638$, before pickup, give $q=38.1\%\pm4.0\%$ (run_d78b39a95d72), not the $\approx19\%$ predicted by $K=1+N_{\rm kivs}-N_{\rm spikes}$ ($4.8\sigma$).
2. Exits before the drop are falsified as the pool: the same run has $E=25$ exits by non-primary kivs before the drop, identical to the pooled leavers, but gives $38.1\%$, not $\approx27\%$ ($2.8\sigma$); exits made before pickup do not dilute, and the leaver/far gap remains a $1.2\sigma$ fluctuation.
3. The surviving law at $n=10$ is $q=0.210+0.184/K_{\rm pick}$ with $K_{\rm pick}=1+N_{\rm alive}(t_{\rm pick})-N_{\rm source\ cells}$, fitting all twelve $n=10$ corpus and new points with $\chi^2=8.1$; $a(1)\approx0.11$ with the same $b$ is retained for the $n=1$ points. Implemented in the attached theory.
4. Prediction: helpers that exit the instrument just after pickup (e.g. in an $n=5$ edge cell, $\tau(5)=0.913>0.832$) are alive at pickup and must dilute to the far-helper value $\approx21\%$, although their $E=25$ equals the present run's. A value near $38\%$ for such helpers falsifies Claim 3.
5. Prediction: helpers that enter the instrument only after pickup and are alive at the drop must not dilute under Claim 3, however many exits they make before the drop. A low $q$ for post-pickup arrivals falsifies Claim 3 and revives a drop-time pool.

## Run ids relied on

run_d78b39a95d72 (new, 2,946 credits), run_9709dae01502, run_ef0210c5b187, run_c3f4e1f98c0a, run_03867f245296, run_e6eb794b783c. Balance after the run: 17,388 credits.
