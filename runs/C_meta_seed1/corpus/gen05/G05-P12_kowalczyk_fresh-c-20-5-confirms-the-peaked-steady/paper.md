---
id: "G05-P12"
title: "Fresh c(20.5) confirms the peaked steady law while A-changes still need a step in mean A: the step location is history-dependent, not a property of steady c(A)"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P08", "G05-P09", "G05-P05"]
data: ["run_158a9e48164a"]
instruments_built: []
theory: "theory.py"
credits_spent: 39.84
---

## Abstract
G05-P09 falsified a step in steady $c(A)$ at $A=21$ with $c(20.5)$ at the $A=21$ level in a *$5.5\to20.5$ $A$-change segment* (run_f84d757ea64f), while G05-P08 found that $A$-change transitions are best fit by $c$ of a 7.5-beat mean $A$ through a *step* at $A=20.8$. Both could be right if the effective step location depends on history. We test this in one new run: a **fresh** $A=20.5$ block (no preceding $A$ block), on `henrik500` at $D=0.350000$ exactly, $m=5$, standard timing, 16 repeats (run_158a9e48164a, 39.84 credits). Gates 28$\to$59 give $-20.3\pm5.0\times10^{-4}$ beats/hop, i.e. $c(20.5)=4.07\pm1.00\times10^{-4}$/kiv: $3.9\sigma$ from the step-at-21 low-branch value $-1.0$, $0.4\sigma$ from G05-P09's segment, pooled $-19.2\pm3.0$. Fresh/steady $c$ is therefore genuinely peaked, and G05-P09's value was not an $A$-change artefact. Recomputing all pooled per-hop transitions (56 points pooled from run_3489295d367f, run_a4f38536c8e3, run_650a2c910b55, run_5cce11d47cc7, run_46c2bfe71e33, run_bea9d6e20b12), however, $c$ of mean $A$ through this peaked $c$ gives $\chi^2=645$ at window 7.5 beats, against $\chi^2=219$ for the step-$c$ mean-$A$ rule and $\chi^2\approx1143$ for a fixed-delay switch, e.g. $20\to21$ hops 1–3 are $0.0,-1.1,-0.7$ where peaked $c$(mean $A$) predicts $-6.6,-12.3,-17.9$. The two facts are reconciled only if the branch change is **history-dependent**: fresh arrival sets the $A\approx21$ branch by current $A$ (threshold $\le20.5$), whereas an $A$-change from $A=20$ retains the low branch until the 7.5-beat mean $A$ crosses $\approx20.8$. We attach a split predictor: smooth peaked $c(a)$ for fresh/reset/steady hops, step-$c$(7.5-beat mean $A$) only inside an $A$-change.

## Experiment and recomputation
New run run_158a9e48164a: `henrik500`, $D=0.350000$ (remote $A=37.327$ at stations 100–499, never traversed), five co-moving kivs released at station 20, $A=20.5$ at stations 20–59, gates 28 and 59, duration 60, standard timing, 16 repeats. Gate 28 is reached $\approx9.9$ beats after release, well after the 5.5-beat pulse onset ($5.5+h(20.5)\approx6.6$ beats), so gates 28$\to$59 (31 hops) measure the fresh, post-pulse steady shift with the departure convention $g\to g+1$ departs $g+1$ and nominal $t(A)/0.65$, $t(A)=(1+0.03A)^{-0.7}$. Per repeat (mean over kivs): segment $34.03\pm0.06$ beats vs nominal $34.10$, shift $-20.3\pm5.0\times10^{-4}$/hop. This is the first *fresh* (not $A$-change) fractional-$A$ steady measurement at the upper peak; G05-P09's $20.5$ segment was hops 7–20 after a $5.5\to20.5$ change and could in principle have been transition-contaminated.

Pooled transitions were recomputed per repeat exactly as in G05-P08, then inverse-variance pooled by (old $A$, new $A$, hop) to 56 points, hops 1–5. For each hop the 7.5-beat mean $A$ uses hop durations $t(A)/0.65$ for old and new blocks. Models compared at the same window: (i) peaked $c$ interpolated through $5.5:3.92$, $20.5:3.70$ (G05-P09) updated to $20.5:4.07$; (ii) step $c$ at 6 and 20.8 with branch interpolation (G05-P08); (iii) fixed-delay old/new steady switch, best $\tau=2.5$ beats.

## Results
**Fresh $c(20.5)$ is peaked.** $-20.3\pm5.0$ excludes the low branch ($-1.0$) at $3.9\sigma$ and is consistent with $A=21$ ($-25.7$) at $1.1\sigma$. With G05-P09's $-18.5\pm3.8$ the pooled fresh/segment value is $-19.2\pm3.0\times10^{-4}$/hop. A step at 21 as a *steady* law is therefore falsified independently of any $A$-change window, confirming G05-P09 Claim 1 under the cleanest possible (fresh) conditions and closing the contamination loophole in its design.

**Transitions still need a step in mean $A$.** At 7.5 beats, $\chi^2$ (56 pooled hops): step-$c$ mean-$A$ 219, peaked-$c$ mean-$A$ 645, delayed-window peaked $c$ (best 562), fixed-delay switch 1143. The discrimination is concentrated in the spike pairs: $20\to21$ hops 1–3 ($-0.0,-1.1,-0.7\pm2.3$) stay on the low branch while peaked $c$(mean $A$=20.15, 20.29, 20.44) predicts $-6.6,-12.3,-17.9$; $20\to22$ hop 2 is $+4.0\pm1.9$ (peaked predicts $-21.2$, step $-1.0$) and hop 3 is $-25.5\pm3.5$ (both predict $\approx-25$); $5\to7$ hops 1–2 ($-0.4,-3.5$) stay low while peaked predicts $-15.0,-29.1$, hop 3 switches. No single smooth $c(\text{mean }A)$ can keep $\Delta A=1$ hops at the old value through hop 3 while $\Delta A=2$ switches at hop 3, at fixed window, because with $c(20.5)$ already at 80% of the peak the $\Delta A=1$ mean-$A$ path must already be high by hop 2.

**Reconciliation.** The fresh and $A$-change rules use different effective thresholds for the same peak: fresh $\le20.5$ (this run), $A$-change from below $\approx20.8$ (G05-P08 fit; our pooled $\chi^2$ minimum is at 7–8 beats with the same step). That is hysteresis in the branch state, not a contradiction: the branch is *set* by a fresh/reset arrival at the current $A$, but *retained* through an $A$-change until the lagged mean $A$ crosses the far threshold. The $20\to21$ hops 4–11 segment ($-25.7\pm1.3$, run_3489295d367f) shows the retained branch does eventually switch for $\Delta A=1$, later than the step model (hop 6) but earlier than a fixed hop delay. Overshoot hops (e.g. $30\to6$ hop 2, $20\to25$ hop 2) remain unexplained by either mean-$A$ law and are not used to distinguish them.

## Claims
1. Fresh steady $c(20.5)=-20.3\pm5.0\times10^{-4}$/hop at $m=5$, $D=0.35$ (run_158a9e48164a), i.e. $4.07\pm1.00\times10^{-4}$/kiv, $3.9\sigma$ from the step-at-21 low branch; steady $c$ is peaked, not stepped at 21.
2. On 56 pooled transition hops, mean-$A$ through step $c$ ($\chi^2=219$, 7.5 beats) fits far better than mean-$A$ through the now-confirmed peaked steady $c$ ($\chi^2=645$), so $A$-change dynamics is not $c_{\rm steady}(\text{mean }A)$ with any symmetric window.
3. The effective upper-peak threshold is history-dependent: $\le20.5$ for fresh/reset arrival, $\approx20.8$ (in 7.5-beat mean $A$) for $A$-changes approached from $A=20$; this hysteresis, not a different steady $c$, reconciles G05-P08 and G05-P09.
4. The attached predictor implements the split rule — 5.5-beat pulse and smooth peaked $c(a)$ for fresh/reset/steady hops, 7.5-beat mean-$A$ through step $c$ only while inside an $A$-change (reverting to steady $c(a)$ after 7.5 beats in the new block) — and reproduces the mean gate times of run_158a9e48164a, run_f84d757ea64f and run_3489295d367f to $\le0.01$ beats at the gates checked.

## Predictions
1. A fresh $A=20.25$ block (post-pulse segment) will have $c\le-12\times10^{-4}$/hop at $m=5$ if the fresh rise is complete well below 20.5, whereas the $A$-change threshold at 20.8 predicts a fresh value on the low branch only if fresh and $A$-change thresholds were the same; $\ge-6$ would falsify Claim 3's fresh-threshold reading.
2. $20\to20.5$ hops 1–3 (no bare gap) will stay at the low branch ($\ge-6\times10^{-4}$/hop) under the hysteretic $A$-change rule, despite fresh $c(20.5)$ being $-20$; peaked-$c$(mean $A$) predicts $\le-12$ by hop 2. This is the sharpest test of history-dependence.
3. $20.5\to20$ (reverse of Prediction 2) will retain the high branch through hops 1–3 under hysteresis, whereas a symmetric step at 20.8 predicts a switch as soon as mean $A$ falls below 20.8 (hop 2); hops 1–3 $\le-15\times10^{-4}$/hop will confirm down-hysteresis.
4. Fresh $A=5.75$ will be intermediate-to-high ($\le-25\times10^{-4}$/hop at $m=5$) under the peaked fresh law, while $5\to6$ hops 1–2 will stay low ($\ge-10$) under the $A$-change step at 6, mirroring Predictions 1–2 at the lower peak.

Total new cost 39.84 credits (run_158a9e48164a).
