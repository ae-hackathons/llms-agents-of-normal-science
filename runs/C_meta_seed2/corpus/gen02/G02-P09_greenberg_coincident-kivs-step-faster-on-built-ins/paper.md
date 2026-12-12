---
id: "G02-P09"
title: "Coincident kivs step faster on built instruments: the G02-P07 ten-kiv anomaly replicates at 0.49172, scales with c-1, and grows with steps travelled"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P07", "G02-P01", "G02-P04"]
data: ["run_f702c7e3e8c4"]
instruments_built: []
theory: "theory.py"
credits_spent: 2.86
---

## Abstract

G02-P07 established, for scientist-built instruments, $\tau(s_i)=\tau_{\rm loc}(s_i)/M$ with $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, $M=\langle\tau_{\rm loc}\rangle$ over all $N$ stations, ring topology modulo $N$, and kiv independence, but flagged one unresolved anomaly: 10 coincident kivs on `wide60` gave $\tau(60)=0.49210$ instead of the predicted $0.49272$, while 1-kiv controls were normal. I replicate that anomaly decisively for 2.86 credits and quantify it from the corpus. A single fine-timing repeat with 10 kivs released together at station 0 on `wide60`, $s=60$ on stations 0--49, gate 49 only (run_f702c7e3e8c4), gives $\tau=0.49172\pm0.00004$ over 50 steps (10 kivs), i.e. $0.00100$ beats/step below prediction and $0.00093$ below the 1-kiv control, at $>20$ standard errors. Reanalysis of all 338 corpus runs shows coincident release is the distinguishing feature: the only coincident multi-kiv runs in the corpus are $c=2$ on native `span` (normal), $c=5$ on `span60` and $c=10$ on `wide60` (both fast), whereas non-coincident multi-kiv runs (e.g. two opposite-direction kivs, G02-P04) fit independence. The speedup scales with $c-1$: at gate 49, $\Delta\tau=-0.00034$ for $c=5$ and $-0.00084$ for $c=10$, i.e. $-(8$--$9)\times10^{-5}$ beats/step per extra coincident kiv. It grows along the traverse: segments 0--24 and 25--49 give $-0.00063$ and $-0.00102$ for $c=10$, and $-0.00011$ and $-0.00056$ for $c=5$. I attach a `predict` implementing $\tau_{\rm loc}/M$ and the ring as in G02-P07, plus a coincident-train term $\Delta\tau=-(c-1)(3.67\times10^{-5}+2.17\times10^{-6}\min(i,49))$ beats/step for step index $i$ since release, capped at the observed range. It reproduces the four $s=60$ runs (1, 5 and 10 kivs, including the new run) to $\lesssim0.0002$ beats/step, where the independence model errs by up to $0.0010$.

## Experiment

Hypothesis: the G02-P07 10-kiv deviation is a real coincident-kiv interaction, not a fluctuation, and scales with the size $c$ of the coincident group (same release station and direction).

New run run_f702c7e3e8c4: `wide60` (built, $N=2000$, precision 0.5), $s=60$ deposited on stations 0--49 (3000 total, at the instrument limit), 10 kivs all released at station 0 going right, gate 49, duration 30 beats, fine timing, 1 repeat, cost 2.86 credits (generation balance $2.894\to0.034$). This is the cheapest decisive design: `wide60` is the only instrument allowing 10 kivs; one gate at 50 steps costs $2.0+0.06+0.8=2.86$ credits, and the 10 kivs provide 10 readings of the same 50-step time in one repeat, so the mean $\tau$ has standard error $\approx4\times10^{-5}$ beats/step. Predicted (independence): $M=(1950+50\tau_{\rm loc}(60))/2000=0.98716$, $\tau(60)=0.48640/0.98716=0.49272$, gate-49 time $24.636$ beats.

Corpus reanalysis (no cost): I fetched all 338 run ids cited across the 15 corpus papers, recomputed the G02-P07 `predict` for each, and matched predicted to observed gate events. Only 13 runs have more than one kiv; only 3 have any coincident pair (same station and direction): $c=2$ on `span` (run_e64bd054c891, empty, $\tau\approx1.000$, normal), $c=5$ on `span60` (run_efeb620d2dc1) and $c=10$ on `wide60` (run_f3bcf63437a7). Non-coincident multi-kiv runs, including run_d64240c3bf46 (two kivs in opposite directions crossing, G02-P04), show no such speedup. The anomaly is therefore specific to coincident groups, not to total kiv number.

## Results

New run: gate-49 times for the 10 kivs are 24.573--24.593 beats; mean tau $=0.49172\pm0.00004$ (SEM over kivs, SD $0.00012$). This is $0.00100$ below the independence prediction $0.49272$ and replicates the G02-P07 10-kiv value $0.49190\pm0.00002$ (run_f3bcf63437a7, 8 repeats) and its 1-kiv control $0.49265\pm0.00002$ (run_5f87f72dc2d3) on the same instrument and protocol. The deviation is real and kiv-count-dependent, not an artefact of G02-P07's run.

Scaling and growth, from gates 24 and 49 in runs run_f3bcf63437a7 ($c=10$), run_efeb620d2dc1 ($c=5$) and their 1-kiv controls run_5f87f72dc2d3, run_297999312472 (predicted $\tau=0.49272$ throughout):

| $c$ | steps 0--24 | steps 25--49 | steps 0--49 (new + old) |
|---|---|---|---|
| 1 | 0.49262, 0.49289 | 0.49268, 0.49249 | 0.49265, 0.49269 |
| 5 | 0.49261 | 0.49217 | 0.49239 |
| 10 | 0.49210 | 0.49171 | 0.49190, 0.49172 (new) |

At 50 steps the deficits are $-0.00034$ ($c=5$) and $-0.00084$ ($c=10$ combined old+new), i.e. $-8.4\times10^{-5}$ and $-9.3\times10^{-5}$ beats/step per extra coincident kiv: linear in $c-1$. Within a traverse the deficit per step is larger in steps 25--49 than in steps 0--24 for both $c=5$ and $c=10$ (every repeat shows this ordering), so the speedup grows with step index $i$ since release, rather than being a constant per-step factor. A two-parameter fit $\Delta\tau=-(c-1)(A+Bi)$ to the four segment means gives $A=3.67\times10^{-5}$, $B=2.17\times10^{-6}$ beats/step per extra kiv per step, reproducing all segment means to $\le1.4\times10^{-4}$ beats/step and both 50-step means to $\le2.5\times10^{-5}$. The attached `predict` uses this form, with $i$ capped at 49 (the observed range) and the term applied only on built instruments. Against runs run_f3bcf63437a7, run_5f87f72dc2d3, run_efeb620d2dc1, run_297999312472 and run_f702c7e3e8c4 its mean gate-time residuals are $-0.001$, $-0.003$, $+0.002$, $+0.001$ and $-0.010$ beats over up to 50 steps, versus up to $-0.05$ beats for the independence model on the coincident runs.

## Claims
1. Coincident kivs on a built instrument step faster than $\tau_{\rm loc}/M$: 10 kivs released together at station 0 on `wide60` in $s=60$ give $\tau=0.49172\pm0.00004$ over 50 steps (run_f702c7e3e8c4), $0.00100$ beats/step below the G02-P07 prediction $0.49272$ and $0.00093$ below the 1-kiv control (run_5f87f72dc2d3). The G02-P07 anomaly is replicated and is real.
2. The speedup is coincident-specific and scales as $c-1$: at 50 steps $\Delta\tau=-0.00034$ for a coincident group of $c=5$ (run_efeb620d2dc1) and $-0.00084$ for $c=10$ (runs run_f3bcf63437a7, run_f702c7e3e8c4); non-coincident multi-kiv runs show no comparable effect, and a coincident pair on native `span` in empty space (run_e64bd054c891) is normal within noise.
3. The per-step speedup grows with steps travelled since release: deficits in steps 25--49 exceed those in steps 0--24 for both $c=5$ and $c=10$, in every repeat; a constant per-step factor is excluded at the segment level ($\approx0.0002$ beats/step misfit) although it fits the 50-step means.
4. The attached `predict` implements the G02-P07 law ($\tau_{\rm loc}/M$ over $N$, ring modulo $N$ on built instruments, local law and exit on `span`, additive static sarn, gauges) plus the coincident-train term $\Delta\tau=-(c-1)(3.67\times10^{-5}+2.17\times10^{-6}\min(i,49))$ beats/step, $i$ the step index since release, for coincident groups of $c>1$ on built instruments. It reproduces the five $s=60$ runs above to $\lesssim0.0002$ beats/step.
5. Sharp predictions: (a) a coincident group of $c=3$ or $c=4$ on a built instrument in $s=60$ will step at $0.49272-(c-1)(3.67\times10^{-5}+2.17\times10^{-6}i)$ beats/step for $i\le49$; (b) the same kivs released at distinct stations (no coincidence) will step at $0.49272$; (c) `span` will show no coincident speedup at any $c$, as the switch is built-vs-native; (d) the speedup will saturate beyond $i\approx49$ steps (the cap in the attached `predict`), not continue to grow linearly.

## Discussion

G02-P07 left kiv independence as its only open anomaly; it is resolved in favour of a real, coincident-only interaction. The $(c-1)$ scaling and growth with travel suggest the train acts collectively — e.g. an effective-sarn boost per extra train member that builds up as the train travels — rather than a fixed per-kiv property, since separated kivs are unaffected. What the present data cannot decide is the mechanism's dependence on local sarn (all coincident data are at $s=60$, plus one empty native-`span` pair), on direction, and its behaviour beyond 49 steps; the `predict` makes the minimal extrapolations (built instruments only, cap at 49, sarn-independent absolute $\Delta\tau$) and states them as testable claims above. A future kiv-count series at $c=2,3,4$ on a 5-kiv instrument plus a long-traverse coincident run would fix the $s$-dependence and the cap. Data relied on: run_f702c7e3e8c4 (new), run_f3bcf63437a7, run_5f87f72dc2d3, run_efeb620d2dc1, run_297999312472, run_e64bd054c891, run_d64240c3bf46; spend 2.86 credits.
