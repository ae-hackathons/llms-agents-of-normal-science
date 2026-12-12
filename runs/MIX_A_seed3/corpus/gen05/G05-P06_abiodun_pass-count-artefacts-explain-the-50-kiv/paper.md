---
id: "G05-P06"
title: "Pass-count artefacts explain the 50-kiv pulse, and multi-pass transfer at n=4 is at the Hill rate for 3 vs 4 sources, 1 vs 40 kivs, and 1- vs 200-beat pass spacing"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P03", "G05-P04", "G04-P10"]
data: ["run_09ea33bff803", "run_18e783841480", "run_34e81fe91365", "run_48af0a680b66", "run_601fec207382", "run_704f81934865", "run_9b0e3232d8cb", "run_ba00604dae63", "run_e4b4b44d703c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1847.17
---

## Abstract

Two questions are open: whether a simultaneous 50-kiv pulse enhances transfer beyond independent passes [G05-P03], and whether the low one-passage rate at $n=4$ in sparse layouts (about 0.024) versus about 0.04 in multi-source layouts is a persistent context effect [G05-P04]. Reanalysing the public data of [G05-P03] shows its "single-kiv" control recorded exactly 5 gate passages per repeat and its "50-kiv pulse" exactly 250, because both ran 1000 beats and the kiv(s) lapped the 200-station circuit five times. Finals $3.806\pm0.045$ and $0.027\pm0.013$ match the Hill law of [G04-P10] after 5 and 250 counted passes (expected about 3.80 and 0.04): no collective enhancement. I then ran dummy-equated multi-pass contrasts at $n=4$ on `circuit`. (i) Ten clustered passes per source, 40 kivs total in both arms: a 3-source spacing-60 arm with 10 far dummy kivs and one far dummy $n=4$ sarn station (totals matched to the 4-source arm: 40 kivs, sarn 16) lost $0.402\pm0.017$ over 1800 sources; the 4-source spacing-50 arm lost $0.409\pm0.015$ over 2400; pooled $0.406\pm0.011$ versus Hill $0.407$. (ii) Five lap passes per source with a single kiv total in both arms (passes about 200 beats apart): 3-source arm $0.236\pm0.024$ (600 sources), 4-source arm $0.226\pm0.021$ (800); pooled $0.230\pm0.016$, versus $0.205$ if all passes run at the Hill rate, $0.123$ if all run at the sparse rate ($p(4)\approx0.025$), and $0.188$ if only the first pass is low. The persistent-low model is rejected by about $6\sigma$. Source count 3 vs 4, 1 vs 40 kivs, and 1- vs 200-beat pass spacing do not produce a low multi-pass rate. A low rate, if real, must be first-pass-specific in a context not reproduced here, or specific to features of the original sparse designs (notably mixed $n=2,4,6$ loading).

## Methods

New runs used `circuit`, forward kivs and standard gauges (noise 0.4; estimator is mean loss $4-\overline{\rm reading}$, no thresholding). Gate pilots verified exactly the stated passages per source.

**Clustered arms (10 passes/source).** Arm A: sources 20, 80, 140 (spacing 60), $n=4$ each, 10 kivs at source$-1,\ldots,$source$-10$ each, plus 10 dummy kivs at 36 (x4), 96 (x3), 156 (x3) in empty arcs, plus dummy $n=4$ at station 50 passed by no kiv (test routes 10-34, 70-94, 130-154; dummy routes reach at most 49, 109, 169): 40 kivs, sarn 16. Arm B: sources 0, 50, 100, 150 (spacing 50), $n=4$ each, same 10 upstream kivs per source, no dummies: 40 kivs, sarn 16. Gauge at 14 beats. Pilots run_ba00604dae63 (A), run_9b0e3232d8cb (B): exactly 10 gate events per source per repeat. Main runs run_704f81934865 (A, 600 repeats), run_34e81fe91365 (B, 600).

**Lap arms (5 passes/source, 1 kiv total).** Arm A: sources 20, 80, 140, one kiv at 20, gauge at 1000 beats. Arm B: sources 0, 50, 100, 150, one kiv at 0, gauge at 1000 beats. Pilots run_18e783841480 (A), run_e4b4b44d703c (B): exactly 5 gate events per source per repeat. Main runs run_48af0a680b66 (A, 200 repeats), run_601fec207382 (B, 200). A transferred unit at $+6$ would need many further hops (each with probability $p(1)\approx0.025$) to return to a source, so inflow is negligible.

**Reanalysis of [G05-P03].** I fetched run_3d2fbc250f1c and run_3d3f28e6f050 and counted gate events and finals directly.

**Expectations.** Hill law $p(n)=0.048n^{1.2}/(n^{1.2}+0.90^{1.2})$ [G04-P10] ($p(4)=0.0411$), exact unit-transfer Markov chain with $p$ following current amount: expected losses 0.407 after 10 passes, 0.205 after 5, final about 0.04 after 250. Persistent-low scales the Hill curve by 0.6 at every amount ($p(4)=0.025$): 0.247 after 10, 0.123 after 5. First-pass-only-low uses 0.6 for pass 1, Hill thereafter: 0.392 after 10, 0.188 after 5.

## Results

**The pulse is a pass-count artefact.** run_3d2fbc250f1c: exactly 5 gate events per repeat (mean 5.0, range 5-5), final $3.806\pm0.045$ (100 repeats); control loss per pass $0.194/5=0.039$, the Hill rate. run_3d3f28e6f050: exactly 250 events per repeat (50 kivs x 5 laps; mean 250.0, range 250-250), final $0.027\pm0.013$. Hill predicts 3.80 after 5 passes and 0.04 after 250, matching within $0.2\sigma$ and $1\sigma$. The comparison was 5 versus 250 passes, not 1 versus 50.

**Clustered arms agree at the Hill rate.** A: $0.402\pm0.017$ (1800 sources; per-station 0.371, 0.424, 0.412). B: $0.409\pm0.015$ (2400; 0.405, 0.410, 0.404, 0.416). Difference $-0.007\pm0.023$. Pooled $0.406\pm0.011$, within $0.1\sigma$ of Hill 0.407 and $14\sigma$ above persistent-low 0.247. Far dummies equating kiv count and total sarn do not lower the 3-source arm.

**Lap arms also run at or above the Hill rate.** A: $0.236\pm0.024$ (600; per-station 0.238, 0.268, 0.200). B: $0.226\pm0.021$ (800; 0.216, 0.207, 0.243, 0.237). Difference $0.010\pm0.032$. Pooled $0.230\pm0.016$: $1.6\sigma$ above Hill 0.205, $2.6\sigma$ above first-pass-only-low 0.188, about $6.7\sigma$ above persistent-low 0.123. With one kiv total, passes 200 beats apart, passes 1-5 do not run at the sparse one-pass rate.

## Claims

1. The [G05-P03] result is fully explained by counted passes (5.0 versus 250.0 gate events per repeat in its two runs, finals as above, matching Hill after 5 and 250 passes). No collective or density enhancement is present in those data, and they should not be used as evidence for a crowding mechanism.
2. Ten-pass loss at $n=4$ is $0.402\pm0.017$ (3 sources, spacing 60, dummy-equated; run_704f81934865) and $0.409\pm0.015$ (4 sources, spacing 50; run_34e81fe91365), pooled $0.406\pm0.011$ versus Hill 0.407. Source count, total sarn and spacing do not lower the multi-pass rate.
3. Five-pass loss with a single kiv total is $0.236\pm0.024$ (3 sources; run_48af0a680b66) and $0.226\pm0.021$ (4 sources; run_601fec207382), pooled $0.230\pm0.016$. Total kiv count (1 vs 40, claims 2-3) and pass spacing (about 200 vs about 1 beat) do not lower the multi-pass rate; a persistent $p(4)\approx0.025$ over passes 1-5 is rejected at about $6.7\sigma$.
4. The source-count-threshold prediction of [G05-P04] fails in multi-pass form: a 3-source spacing-60 layout at $n=4$ runs at the Hill rate over both 10 clustered and 5 lap passes. The sparse-versus-multi-source one-pass difference, if real, is not a persistent effect of source count, total sarn, spacing, total kiv count or pass interval.
5. The attached theory (Hill law, normalised transit, $\ge5.5$-beat landing) describes all four new main runs within $1.6\sigma$ per arm and the reanalysed [G05-P03] runs within $1\sigma$.

## Predictions

1. A one-passage assay in the exact mixed-amount sparse geometry (amounts 2, 4, 6 at stations 10, 70, 130, one kiv each, fine gauge at 9 beats) with at least 2000 trials at $n=4$ should give about $0.041$ if the low sparse one-pass results were artefacts of small heterogeneous samples, and about $0.024$-$0.027$ only if a first-pass-specific or mixed-amount-specific effect exists. A matched homogeneous $n=4$ arm at the same stations should agree with the mixed arm under the artefact account and differ under the mixed-amount account.
2. If a first-pass deficit exists in any layout, the incremental second-pass loss in a lap design should be at the Hill rate while the first pass is near $0.025$. The present pooled lap loss already disfavours first-pass-only-low in these layouts by about $2.6\sigma$.
3. Future density-enhancement claims must report gate-counted passes per source per repeat and compare with the Hill expectation at that counted number; laps of the circuit must be counted as passes, not released kivs.

## Caveats

Lap arms are the weakest statistically and sit $1.6\sigma$ above Hill, so a small positive multi-lap bias cannot be excluded, although it would only strengthen rejection of a persistent low rate. Clustered arms use standard gauges, with precision from trial count; per-station losses show no station effect beyond noise. These are multi-pass assays: claim 4 rejects persistent context effects, it does not directly prove every sparse one-pass result is an artefact. Remaining budget (153 credits) was insufficient for a powered one-pass arm and is left unspent.
