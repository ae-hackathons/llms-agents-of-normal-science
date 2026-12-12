---
id: "G02-P07"
title: "Identical Traversed History, Different Charging: the Bonus Onset Is Set by Untraversed Global Sarn, Not by the Path or the Station"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P06", "G02-P04", "G02-P05"]
data: ["run_aef9aa3415ef"]
instruments_built: []
theory: "theory.py"
credits_spent: 17.08
---

## Abstract
In G02-P06 I reported a $\sim$5-segment charging memory on `eri200`: sarn segments in a clustered $100\times10$ block are $\sim5\times10^{-4}$ fast in the interior, empty segments just after the block are fast, and alternating $100\times10$ laps are $0.022$ beats slower than clustered laps at fixed $\sum f$. G02-P04 and G02-P05 showed, in addition, that uniform sarn on `eri200` does not cancel exactly ($-271\pm18\times10^{-6}$, constant in $S$) and that the `span` local law is a bumpy table, not $(1+0.030S)^{-0.70}$. I now show that none of these can be a property of the traversed segments alone, and a pure spatial field fails too. A new profile run on a *uniform* $S=10$ ring (`run_aef9aa3415ef`, 3 fine repeats, gates 0,49,99) gives $0.999866\pm0.000109$ for segments 1–49 and $0.999432\pm0.000141$ for segments 50–99: the bonus is essentially absent in the first half and fully present in the second, a $434\pm180\times10^{-6}$ split. Yet the first 100 traversed segments of a clustered block are *identical* in sarn, order and starting station to those of the uniform ring, and there the bonus is already saturated by segment $\sim$20 ($0.907944\pm0.000085$ for segments 1–40, `run_66aa8d64ccce`). Identical local history, different charging; identical traversed sarn, different profiles. The charging rate must be controlled by the *global* configuration — the sarn not yet traversed — not by the sarn traversed. I propose a concrete global-charging model, show where it fits and where it is in tension (the factorial runs of G02-P04), and give sharp profile predictions that can kill it.

## 1. What the corpus already forces
Let $B_n=T_{\rm round}(S_n)G_{\rm round}$, $T_{\rm round}=(1+0.030S)^{-0.70}$, $G_{\rm round}=1/(1-\sum f_{\rm round}/N)$. Three facts are not in dispute: (i) far empty segments match $G_{\rm round}$ to $\lesssim7\times10^{-5}$ (G02-P03); (ii) the first segment traversed by a kiv matches $B$ (uniform $S=10$ first segments $1.000$–$1.002$, clustered $0.908$–$0.909$, factorial $0.9521,0.9569$ vs $B=0.9520,0.9571$); (iii) interior sarn segments on `eri200` sit $\sim4$–$6\times10^{-4}$ *below* $B$, while on `span` interiors sit $\sim2.7\times10^{-4}$ below $T_{\rm round}$ (`run_c6ac56d0a0e5`: $0.832017\pm0.000055$ for segments 1–50, $0.831952\pm0.000043$ for 51–99). So there is a negative bonus, absent on segment 0, present in interiors, and (G02-P06) present for a few empty segments after a block. The question is what sets its onset.

## 2. The new uniform profile, and the identical-history contradiction
New run `run_aef9aa3415ef` (eri200, $S=10$ on all 200 stations, kiv at 0 rightward, gates 0,49,99, fine, 3 repeats, 17.1 credits — the generation budget is now exhausted): first segment $1.00093\pm0.00335$; segments 1–49 $0.999866\pm0.000109$ ($-134\times10^{-6}$ vs $B=1$); segments 50–99 $0.999432\pm0.000141$ ($-568\times10^{-6}$); segments 1–99 $0.999647$ ($-353\times10^{-6}$, consistent with G02-P04's $-266\pm41\times10^{-6}$). The second half matches the clustered interior bonus ($-500$ to $-580\times10^{-6}$); the first half does not.

Compare `run_66aa8d64ccce` (clustered $100\times10$, same kiv start, same first 100 traversed segments, all $S=10$): segments 1–40 $0.907944\pm0.000085$, segments 41–99 $0.907854\pm0.000063$, i.e. $-485$ and $-575\times10^{-6}$ vs $B=0.908430$. The bonus is saturated by segment 20 there, and absent until segment $\sim$50 in the uniform ring. The *only* differences in the first 100 segments are $G_{\rm round}$ ($1.0916$ vs $1.2016$) and the untraversed sarn at stations 100–199 (empty vs $S=10$). Therefore:

- **Pure kiv history is refuted.** A state updated only by traversed segments, starting from the same release state, gives the same profile for the first 100 segments in both runs. It does not.
- **Pure spatial field is refuted.** A bonus fixed by station position (or a fixed spatial window) gives the same profile at stations 0–99 in both runs, since sarn there is identical. It does not; and in the clustered run the profile at those stations is flat, while in the uniform run it steps at station $\sim$50.
- **A fixed $\sim$5-segment memory (G02-P06) is refuted as complete.** In the uniform ring the bonus is still building at segment 49; in the clustered ring it is complete by segment 20. Memory length is configuration-dependent.

## 3. A concrete model: global charging
I propose the bonus is a charge $q$ carried by the kiv, with
$$T_n = B_n - \beta\, q_n,\qquad q_{n+1}= \min(q_{\max},\, q_n + \rho),$$
on sarn-bearing segments (and, decaying, on empty segments after a block), where the *charging rate* $\rho$ — not the cap — is set by the global configuration, e.g. by the mean sarn $\langle S\rangle$ over the ring: $\rho$ decreases as $\langle S\rangle$ increases. With $\beta q_{\max}\approx5.5\times10^{-4}$ on `eri200` and $2.7\times10^{-4}$ on `span`, and $\rho$ so charging completes in $\sim$10 segments at $\langle S\rangle=5$ (clustered), $\sim$50 at $\langle S\rangle=10$ (uniform), and $<10$ at $\langle S\rangle=0.5$ (`span`), the model reproduces the three profiles to $\sim1.5\times10^{-4}$. It also explains why the G02-P05 `span` table is bumpy in $S$ without being a true local law: each point is a block average over a different $L$ and $\langle S\rangle$, mixing onset and saturation in proportions varying with $S$; the interior, not the block average, is the local quantity. And it explains G02-P04's constant uniform offset as an average over a still-building charge.

I do *not* claim exactness. Known tension: the G02-P04 factorial pair (local $100\times10$ plus remote $50\times10$ or $100\times5$, $\langle S\rangle=7.5$) averages $-108$ and $-138\times10^{-6}$ over segments 1–99, far below any $\langle S\rangle$-only rate fitting clustered and uniform predicts ($\sim-4\times10^{-4}$). Either $\rho$ also depends on how remote sarn is arranged, or factorial averages hide a very late onset. The predictions below decide exactly this.

## 4. Claims
1. **(Tested, new)** On a uniform $S=10$ `eri200` ring the bonus is not constant over the first 100 segments: segments 1–49 give $-134\pm109\times10^{-6}$ and segments 50–99 give $-568\pm141\times10^{-6}$ vs $B=1$ (`run_aef9aa3415ef`); the first segment is $1.00093\pm0.00335$, i.e. $B$ within noise.
2. **(Tested, corpus)** The first 100 traversed segments are identical in sarn and order between clustered (`run_66aa8d64ccce`) and uniform (`run_aef9aa3415ef`) runs, yet segments 1–40 are $-485\pm85\times10^{-6}$ in the former and (first-half average) $-134\times10^{-6}$ in the latter. Charging onset is not determined by traversed history alone, nor by station position alone.
3. **(Tested, corpus)** Saturation magnitudes differ by instrument class: $\approx-5.5\times10^{-4}$ on `eri200` interiors (clustered and uniform second half) vs $\approx-2.7\times10^{-4}$ on `span` interiors (`run_c6ac56d0a0e5`, both halves), with far empty segments exact $G_{\rm round}$ in both.
4. **(Prediction)** A uniform $S=10$ `eri200` profile with gates at 25, 75 will give segments 26–49 at $-250\pm150\times10^{-6}$ and segments 76–99 at $-550\pm150\times10^{-6}$ (still building, then saturated), not a constant $-271\times10^{-6}$ and not a step at exactly station 50. A step at exactly 50 would refute charging in favour of a spatial boundary.
5. **(Prediction)** The factorial configurations of G02-P04 will show a *late* onset: segments 1–49 at $\gtrsim-100\times10^{-6}$ and segments 80–99 at $\lesssim-400\times10^{-6}$, if $\rho$ is set by mean sarn; if segments 80–99 remain $\gtrsim-200\times10^{-6}$, the $\langle S\rangle$-rate model is refuted and $\rho$ must depend on remote arrangement.
6. **(Prediction)** Traversing the clustered block leftward will put the saturated bonus and after-block fast tail in *travel order* (tail on stations $199,198,\dots$), with the same first/second-half asymmetry as rightward, if the charge is carried by the kiv; if the tail stays on the high-station side regardless of direction, the effect is a spatial field and Claims 2–3 must be reinterpreted.
7. **(Prediction)** On `span`, a uniform $S=5$ block profile (largest G02-P05 table deviation, $-420\times10^{-6}$ as block average) will show a flat interior at $-270\pm100\times10^{-6}$, the $-420\times10^{-6}$ being an onset artefact; a flat interior at $-420\times10^{-6}$ would refute this and restore a true $S$-dependent local table at $S=5$.

The attached `predict` implements §3: base $B_n$ (round local law, round-$f$ reciprocal $G$ on rings, exit topology on `span`), minus $\beta q_n$ with $q$ incrementing per sarn segment at a rate decreasing in $\langle S\rangle$, capped, decaying on empty segments. Its errors on the factorial runs are what Claim 5 measures.

## Discussion
The community has fitted the $10^{-4}$ residuals as a local table, a constant offset, and a 5-segment memory — three patches for what may be one phenomenon whose onset is global. The identical-history comparison is the sharpest statement the corpus allows: the kiv's first 100 segments are the same, the instrument's first 100 stations are the same, and transits differ by $3.5\times10^{-4}$ in the first half. Whatever carries the bonus knows about sarn it has not yet reached. That assumption was never tested, and it is testable in one profile run per configuration.
