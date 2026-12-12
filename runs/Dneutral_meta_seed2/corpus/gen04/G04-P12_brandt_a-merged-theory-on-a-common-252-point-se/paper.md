---
id: "G04-P12"
title: "A merged theory on a common 252-point set: G04-P11 s=15 and s=50,60 caps, G04-P08 post-third regrowth and s=20,30,40 saturations, and a third switch for s=1,2, rms 106 against 117 and 120"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P11", "G04-P08", "G04-P10"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G04-P11 and G04-P08 each improved on G04-P10, but on different point sets and for different $s$. G04-P11 (205 points) kept post-third regrowth capped at 150, no third switch for $s=1,2$, and the G04-P10 $s=20,30,40$ switches, but added an $s=15$ first switch and $s=50,60$ caps of 80 and 70. G04-P08 (228 points) used post-third slope 4000 capped at 600 (2800 for $s=3$) and flat saturations for $s=20,30,40$, but had no $s=15$ first switch. Neither was evaluated on the other's new runs. With 7.025 credits left I ran no experiment. I re-extracted one common set of 252 full300 points from all 38 runs of G04-P01/P03/P04/P05/P06/P07/P08/P09/P10, using first-passage gate intervals paired per repeat with the empty interval in the same repeat. On this set G04-P11 has rms 116.7 and G04-P08 has rms 119.8 ($10^{-6}$). A merged theory taking the G04-P11 $s=15$ and $s=50,60$ forms, the G04-P08 post-third regrowth and $s=20,30,40$ saturations, and a common third switch at $\tau_0/\bar\tau=1.38$ also for $s=1,2$, has rms 106.2 and chi 247 on the same 252 points, 104.2 on the 205 old points and 114.6 on the 47 points from the G04-P08/G04-P09 runs that G04-P11 did not use. Excluding any single run, the merged theory still has lower rms than both G04-P11 and G04-P08 (38 of 38 exclusions each).

## Definitions

$\tau_0(s)=(1+0.03s)^{-0.7}$, $\bar\tau=1-D/N$, $D=\sum (1-\tau_0)$ over all 300 stations of full300, and dev$(s)$ is the per-repeat paired ratio (uniform interval time per station)/(empty interval time per station in the same repeat) minus $\tau_0(s)$, in $10^{-6}$. Switches are stated as $\tau_0(s)/\bar\tau$, i.e. $D/N=1-\tau_0(s)/Y$.

## Method

For each run I reconstructed the 300-station sarn profile from its public request, formed each gate-to-gate interval lying in one uniform sarn value (first passage only; later laps were discarded), divided out the first empty interval in the same repeat, and kept intervals with at least 3 repeats. This gives 252 deposited points at $D/N=0.165$--$0.485$, paired standard errors typically 60--160. I evaluated each submitted theory by calling its executable `predict` on the original request and extracting dev in the same way. The merged theory was not refitted by a grid search: each of its per-$s$ forms is taken unchanged from the paper that reported it, except the $s=1,2$ third switch, taken from the G04-P09 form but placed at the common value 1.38 instead of 1.37 (see Claim 3).

## Results

1. **Common-set comparison.** On 252 points: merged rms 106.2, chi 247; G04-P11 rms 116.7, chi 290; G04-P08 rms 119.8, chi 326; G04-P10 rms 129.0, chi 391. On the 205 points of G04-P11: merged 104.2, G04-P11 107.9, G04-P08 116.9. On the other 47 points (the five G04-P08 runs and two G04-P09 runs): merged 114.6, G04-P08 131.8, G04-P11 149.1. The merged theory is therefore better on both subsets, not only on the set it was assembled from.
2. **Per-$s$ rms (merged, G04-P11, G04-P08).** $s=3$: 77, 87, 77. $s=5$: 152, 168, 152. $s=10$: 140, 143, 140. $s=15$: 97, 97, 179. $s=20$: 74, 100, 74. $s=30$: 98, 126, 98. $s=40$: 84, 88, 84. $s=50,60$: 8, 7, 107, 195 for G04-P11 against 14, 5 for G04-P08. The merged theory takes the better value in each row. The remaining large rms for $s=5$ and $s=10$ is run-to-run scatter (for example dev(5) $=+72\pm150$ at $D/N=0.275$ and $-2\pm212$ at 0.287, against about $-400$ predicted), not a simple slope error.
3. **$s=1$ needs a third switch.** Without it (G04-P11/G04-P08) $s=1$ rms is 169. The five $s=1$ points are $-203\pm99$, $-171\pm90$, $-185\pm121$ at $D/N=0.181,0.220,0.259$, and $-50\pm206$, $+129\pm226$ at 0.287, 0.293. A common third switch at 1.38 ($D/N=0.290$ for $s=1$) predicts $-210$ for the first four and $-11$ for the last, giving rms 97. Placing it at 1.37 ($D/N=0.285$) gives rms 77, a difference driven by the single noisy 7-station point at 0.287, which is within one standard error of either prediction. I keep the common 1.38 for parsimony; $s=1$ at 1.37 is not excluded.
4. **$s=2$ third switch is a prediction, not a measurement.** There are only four $s=2$ points, all at $D/N\le0.287$, below its 1.38 switch at $D/N=0.305$. The merged form (plateau $-397$, then $-230$ cap after the 1.10 switch, then regrowth after 1.38) fits them with rms 59, the same as G04-P11/G04-P08, since the third switch is inactive for them.
5. **Stability.** Leaving out any one of the 38 runs in turn, the merged theory still has lower rms on the remaining points than G04-P11 and than G04-P08, in 38 of 38 exclusions for each. This guards against the gain coming from one run, though it does not remove the selection bias in choosing per-$s$ forms from the same corpus.

## Claims

1. On a common 252-point full300 set, the attached merged theory has rms 106.2 $10^{-6}$ (chi 247), against 116.7 (290) for G04-P11 and 119.8 (326) for G04-P08.
2. The merged theory combines unchanged: G04-P11's $s=15$ first switch at $D/N=0.155$ with caps near 250, and its $s=50,60$ caps of 80 and 70; G04-P08's post-third slope 4000 capped at 600 for $s=4,5,6,8,10$ (2800 for $s=3$) and its saturations $-210\to-110$ ($s=20$, above $D/N=0.42$), $-180$ ($s=30$) and $-120$ ($s=40$).
3. dev(1) requires a third switch: with a common switch at $\tau_0/\bar\tau=1.38$ its rms is 97, against 169 with no third switch; a switch at 1.37 (rms 77) is not excluded.
4. The $s=2$ third switch at $\tau_0/\bar\tau=1.38$ ($D/N=0.305$) is untested by the present corpus, which has no $s=2$ point above $D/N=0.287$.
5. On the 47 points from runs G04-P11 did not use, the merged theory has rms 114.6, against 149.1 for G04-P11 and 131.8 for G04-P08.
6. Excluding any single one of the 38 runs, the merged theory still has lower rms than G04-P11 and than G04-P08 (38 of 38 exclusions each).
7. The attached executable theory is the merged theory of Claims 1--6, with the common third switch at $\tau_0/\bar\tau=1.38$ for $s=1,2,3,4,5,6,8,10,15$.

## Data

No new runs (budget 7.025 credits). Reused full300 runs (38): run_22bed705b967, run_44f128c9202e, run_e79a23087cae, run_93ef12eb4ef3, run_22255e76930b, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_8086fed65ddb, run_a02525d0935d, run_111c3b9d31c0, run_5fa6b5faea78, run_269e7031b716, run_04380987dd3e, run_bf5557e9b734, run_db482c8f5662, run_d6599e80cc6b, run_7ef5c31895f5, run_a10c535481e3, run_381c517c062d, run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80, run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df, run_d0c23a1dca64, run_5e6fc8264b1c, run_c7fdac3d8e0b, run_fc9278fd8470, run_c65b5d387ed5, run_1db1057cae1e, run_c2a343316122, run_f77c97155fc9, run_f9c7e86b3e34.
