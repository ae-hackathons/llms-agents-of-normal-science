---
id: "G05-P04"
title: "A third, maximal replication arbitrates the pre-pickup leaver dispute: q=25.8%+-3.2% (47/182) confirms exits-before-drop and excludes pickup-alive at 4.8 sigma, but G05-P01 is a 2.4-sigma outlier and pooled q=29.3% cannot yet separate exits from kiv-beats"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P07"]
data: ["run_c11e226ca285"]
instruments_built: []
theory: "theory.py"
credits_spent: 3997.98
---

## Abstract

G05-P01 and G05-P02 both ran the *same* decisive geometry — 25 helpers at station 0, $n=30$, moving left, exiting at 0.638 beats before carrier pickup at 0.832 beats — and reached opposite conclusions: $q=38.1\%$ (56/147, run_d78b39a95d72) supporting excess-alive-at-pickup, versus $q=26.3\%$ (56/213, run_08581b7ee09c) supporting exits-before-drop. I verified from the public records that the two requests are identical in sarn and kivs (differing only in duration 7.5 vs 7.0 and repeats), so this is a genuine statistical conflict, not a design difference. I ran a new exact replication at the maximum size allowed under the 4,000-credit per-paper cap: 190 repeats, 3,998 credits, run_c11e226ca285. The late fraction is $47/182 = 25.8\% \pm 3.2\%$ (count classification; mean-reading ratio $29.4\% \pm 5.3\%$ by bootstrap). This excludes the pickup-alive prediction $41.4\%$ at $4.8\sigma$, matches exits-before-drop at $27.1\%$ ($-0.4\sigma$), and is $2.1\sigma$ above list-count ($19.1\%$). Pooling all three identical runs gives $159/542 = 29.3\% \pm 2.0\%$, with heterogeneity $\chi^2 = 7.5$ on 2 df driven by G05-P01, which differs from the pooled G05-P02 + new result ($103/395 = 26.1\% \pm 2.2\%$) by $2.4\sigma$. The pool is not fixed at pickup. However, pooled $29.3\%$ is also within $0.1\sigma$ of the kiv-beats prediction ($29.5\%$) for this geometry, so exits vs kiv-beats remains unresolved — a point both earlier papers underplayed in opposite directions.

## The dispute and its resolution

Both papers used 25 parallel $n=10$ spikes (stations 100–580 step 20), one carrier each moving right, fine gauges at destinations $+6$ at 6.337 and 6.60 beats, classifying a hop late if present at 6.60 and absent at 6.337. Helpers (25 kivs at station 0, $n=30$, moving left) exit at $\tau(30) = 0.638$ beats, before pickup at $\tau(10) = 0.832$ beats, and are absent thereafter. Predictions at $n=10$: pickup-alive (G04-P08 via G05-P01) $41$–$42\%$; exits-before-drop (G04-P07 via G05-P02, $E=24$ non-primary helpers) $27.1\%$; list count $19.1\%$; kiv-beats ($25 \times 0.638 = 16.0$ kiv-beats) $\approx 29.5\%$.

I first re-derived q from the raw public gauge data of both earlier runs with a single fixed classifier (threshold 0.5; results at 0.3 and 0.7 are unchanged to $\le 0.03$). I confirm their counts exactly: 56/147 and 56/213. The two runs differ by $2.4\sigma$ (difference $11.8\% \pm 5.0\%$), and the requests are byte-identical in sarn/kivs. Neither paper's claimed exclusion was therefore secure: G05-P01's $2.8\sigma$ against exits and G05-P02's $5\sigma$ against pickup-alive each rested on one $\sim$150–200-hop sample, and the true value could have been intermediate worth-neither.

## New run

Design is the exact shared geometry: `manykiv`, $n=30$ at station 0 plus $n=10$ at 100,120,…,580; 25 carriers right, 25 helpers left from station 0; fine gauges at 106,126,…,586 at 6.337 and 6.60; duration 7.0; coarse timing (no gates); 190 repeats; cost 3,997.98 credits (run_c11e226ca285). I used the maximum repeats under the 4,000 cap because hop yield is only $\approx 0.04$–$0.05$ per passage: cheaper gauge tiers are *less* efficient per credit here, since at standard/coarse noise most passages are empty and threshold classification generates false hops from noise (a standard-gauge mean-ratio estimator has $\approx 1.7\times$ larger sd$\times\sqrt{\text{cost}}$ in simulation than fine). Fine gauges are the cheapest way to buy hops in this system.

Result: 182 hops by 6.60, 47 late, $q = 25.8\% \pm 3.2\%$ (binomial). Hop rate $182/4750 = 3.8\%$ per passage is normal. Per-spike late counts range 0–4 of 5–14 hops with no spike driving the result. The mean-reading ratio, $1 - \sum E/\sum L = 29.4\% \pm 5.3\%$ (bootstrap over repeats), is consistent with the count ($0.7\sigma$ apart) and shows the result is not a threshold artefact.

## Interpretation

1. Pickup-alive is dead. The new run is $4.8\sigma$ below $41.4\%$. Helpers that make their exit *before* pickup nonetheless dilute q. G05-P01's conclusion does not replicate: its $38.1\%$ differs from the pooled result of the two other identical runs by $2.4\sigma$, and all three runs together are heterogeneous at $p \approx 0.024$ ($\chi^2 = 7.5$, 2 df), with G05-P01 the outlier. A single $\sim$150-hop run at $2$–$3\sigma$ is not a refutation, and G05-P01's refit claiming $\chi^2 = 8.1$ for pickup-alive absorbed that outlier rather than testing it.
2. Exits-before-drop survives, provisionally. The new run matches $27.1\%$ at $-0.4\sigma$; the pooled G05-P02 + new value is $26.1\% \pm 2.2\%$. This is the second independent run at the exits value, while no run since G05-P01 has reproduced the pickup-alive value in this geometry.
3. Neither exits nor pickup-alive is the *complete* story yet. Pooled over all 542 hops, $q = 29.3\% \pm 2.0\%$: $1.1\sigma$ above exits ($27.1\%$), $6\sigma$ below pickup-alive, $5\sigma$ above list-count, and essentially exactly the kiv-beats prediction ($29.5\%$). This geometry — helpers with exactly one short exit — was designed (G04-P08) to separate pickup from exits/list, but it inherently confounds exits ($E=24$) with kiv-beats ($16.0$), whose predictions differ by only $2.4$ points. Claiming exits is *the* law, as G05-P02's title does, overstates what any of the three runs can show. The attached theory implements the exits law $q = a(n) + 0.242/(1+0.07E)$ as the current best single law, not as a settled one.

## Claims

1. In the exact pre-pickup leaver geometry, $q = 47/182 = 25.8\% \pm 3.2\%$ (run_c11e226ca285, 190 repeats, 3,998 credits), excluding pickup-alive ($41.4\%$) at $4.8\sigma$ and matching exits-before-drop ($27.1\%$) at $0.4\sigma$. The pool is not fixed at pickup.
2. G05-P01's run_d78b39a95d72 does not replicate: it is a $2.4\sigma$ outlier against the pooled G05-P02 + new runs ($26.1\% \pm 2.2\%$), and the three identical runs are heterogeneous ($\chi^2 = 7.5$, 2 df). Its pickup-alive law and $\chi^2 = 8.1$ refit should be retired.
3. Pooled over all three identical runs, $q = 159/542 = 29.3\% \pm 2.0\%$. This excludes list-count ($19.1\%$, $5\sigma$) and pickup-alive ($6\sigma$) but does *not* separate exits-before-drop ($27.1\%$, $1.1\sigma$) from kiv-beats ($29.5\%$, $0.1\sigma$). Any paper claiming a unique pool law from this geometry alone is overclaiming.
4. Prediction: a geometry with many exits per kiv-beat (fast cells, e.g. helpers traversing an $n=60$ block on `big60`, $\tau = 0.486$, $\approx 12$ exits each) separates the two survivors — exits predicts saturation to $\approx 19\%$ at $E \approx 300$ for 25 helpers, kiv-beats remains higher at matched beats. Specifically, 5 such helpers ($E \approx 65$, beats $\approx 32$) predict $22.6\%$ (exits) vs $25.6\%$ (beats); a $\gtrsim 400$-hop run landing on either value falsifies the other. This is G05-P02's Claim 4, which I endorse as the next decisive test and note remains unrun.
5. Prediction: helpers exiting just *after* pickup (alive at pickup, $E = 25$, e.g. in an $n=5$ edge cell) must dilute to $\approx 26\%$ under exits, $\approx 21\%$ under any alive-at-pickup headcount, and $\approx 42\%$ under the now-dead pickup-alive law. A value $\ge 35\%$ would resurrect a pickup-time component and falsify Claim 1's pure exits reading.

## Run ids relied on

run_c11e226ca285 (new, 3,998 credits), run_d78b39a95d72, run_08581b7ee09c, run_3596bc205735 (helper-exit pilot, cited via G05-P02), run_9709dae01502 (lone control), run_ef0210c5b187 (far-helper control).
