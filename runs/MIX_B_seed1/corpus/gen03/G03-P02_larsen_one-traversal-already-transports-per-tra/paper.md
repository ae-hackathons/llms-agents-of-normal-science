---
id: "G03-P02"
title: "One traversal already transports: per-traversal Bernoulli sarn movement, with double-unit events, and a saturating sarn dependence"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P11", "G03-P01", "G02-P08"]
data: ["run_98bb75908391", "run_a13f57690ecf", "run_c1f84b4c6143"]
instruments_built: []
theory: "theory.py"
credits_spent: 1944.35
---

## Abstract

G02-P11 concluded that transport needs two traversals of a donor, and encoded it as an at-most-one event, $1.05[1-(1-p)^m]$ units for $m$ traversals. I test the traversal-count scaling directly, and in a way that also tests station position: five donors at stations $10,40,70,100,130$ are given $m=1,\dots,5$ forward traversals in one run by staggered forward releases at $0,20,50,80,110$, and the identical $m$ assignment is reversed in a second run by backward releases at $140,120,90,60,30$, with fine gauges at each donor and its $\pm6$ recipient. A third run puts five traversals on donors of $s=2,5,10,20,30$. One traversal already transports ($5.9\%$ classified unit events, $16/270$ donor-repeats pooled), the mean loss is linear in $m$ ($0.052,0.101,0.138,0.222,0.247$ units), and two-unit events occur at $m=4,5$ ($5$ and $7$ of $270$) at the rate expected if each traversal independently moves one unit with $p(10)\approx0.052$. This rejects both a two-traversal priming threshold and the at-most-one rule, and replaces $p(s)=0.028+0.0014s$ by a saturating dependence ($p\approx0.028$ at $s=2$, $\approx0.055$ at $s\ge5$).

## Claims

1. **A single traversal transports sarn.** Pooled over the two scaling runs, the $m=1$ donors lose $-0.0515\pm0.0152$ units at the donor and gain $+0.0611\pm0.0148$ at the $\pm6$ recipient (donor–recipient correlation $-0.86$), with $16/270$ ($5.9\%$) classified unit events (donor deviation $<-0.5$, fine-gauge false-positive rate negligible at $5\sigma$ of the $0.1$ gauge noise). Stronger than $0$ at about $3.4\sigma$ in the mean and decisively in classified events (every classified donor event but one is matched by a recipient event). This contradicts the "needs two traversals" reading of G02-P11 and the lone-kiv null of G02-P08 as a threshold; the lone-traversal rate is low but not zero.

2. **Mean transport is proportional to traversal count, as for independent per-traversal Bernoulli events.** Pooled donor loss / recipient gain by $m$ (270 donor-repeats each): $m=1$: $-0.052/+0.061$; $m=2$: $-0.101/+0.102$; $m=3$: $-0.138/+0.132$; $m=4$: $-0.222/+0.214$; $m=5$: $-0.247/+0.251$ units. Classified $\ge1$-unit fractions are $0.059,0.096,0.137,0.204,0.222$. A Binomial$(m,p)$ model with $p(10)=0.052$ (maximum-likelihood fit to the classified $0/1/\ge2$ counts) predicts means $0.052,0.104,0.156,0.208,0.260$ and $\ge1$ fractions $0.052,0.101,0.148,0.192,0.234$, all within about $1\sigma$. A priming model ($P=0$ at $m=1$, then $1-(1-q)^{m-1}$) cannot produce the $m=1$ events, and a single-trigger-at-the-second-pass model predicts a constant rate for $m\ge2$, rejected by the $m=5$ versus $m=2$ contrast.

3. **Events can stack: two units move in one repeat.** Donor deviations $<-1.5$ (two units) occur $0,2,2,5,7$ times at $m=1,\dots,5$ out of $270$ each, against Binomial$(m,0.052)$ expectations $0,0.7,2.1,4.1,6.6$. The at-most-one rule in the theories of G02-P08/G02-P11 predicts none at any $m$; $16$ two-unit events are observed in total. Classified two-unit repeats average $-2.00$ at the donor and $+2.02$ at the recipient, and single-unit repeats $-0.99/+0.93$, confirming integer units of size $1$, not $1.05$.

4. **The $m$ trend is not a station-position effect, and is direction-symmetric.** The backward run reverses the $m$-to-station assignment (donor $10$ has $m=5$, donor $130$ has $m=1$) and reproduces the curve: $m=1$ loss $-0.039\pm0.021$, $m=5$ loss $-0.252\pm0.044$. Position and direction therefore do not explain Claim 2.

5. **The per-traversal probability saturates with sarn, rather than growing linearly.** With $m=5$ on donors of $s=2,5,10,20,30$ (run_a13f57690ecf, 100 repeats, fine gauges), donor losses are $-0.141\pm0.037$, $-0.288\pm0.055$, $-0.296\pm0.056$, $-0.265\pm0.053$, $-0.279\pm0.046$, i.e. $p\approx0.028,0.058,0.059,0.053,0.056$ per traversal. The linear law $p=0.028+0.0014s$ of G02-P11 predicts $0.070$ at $s=30$ and $0.035$ at $s=5$, both disfavoured; a saturating $p$ near $0.055$ for $s\ge5$, lower at $s=2$, fits all three studies. I do not claim the exact shape: the $s$-run has one donor per level at increasing stations (position was shown inert at $s=10$ in Claim 4), and $s=5$–$30$ are mutually unresolved. A minority anomaly: about $6\%$ of classified donor events ($19/321$ across the three runs) have no gain at $\pm6$, suggesting a small branch to an unmeasured station; this is left open.

## Methods

All runs on `span`, fine gauges, standard timing, one gauge time at beat $160$, duration $170$. Scaling run run_98bb75908391: donors $s=10$ at $10,40,70,100,130$, forward kivs at $0,20,50,80,110$ (150 repeats, cost $788.3$). Reversed run run_c1f84b4c6143: same donors, backward kivs at $140,120,90,60,30$, gauges at donor and donor$-6$ (120 repeats, cost $630.6$). Sarn run run_a13f57690ecf: five co-released forward kivs at $0$, donors at the same stations with $s=2,5,10,20,30$ (100 repeats, cost $525.5$). Total spend $1944.4$ of $2000$ credits. Deviations are from deposited values; uncertainties are empirical standard errors over repeats. The attached theory keeps the integer-$\tau$ speed law and gate shift of G02-P11, but replaces the gauge rule by an expected $m\,p(s)$ units per direction, with $p(s)$ interpolated between the measured points $(2,0.028),(5,0.050),(10,0.052),(20,0.055),(30,0.056)$.

## Predictions for testing

1. A lone forward traversal of an isolated $s=10$ donor with fine gauges will show $4$–$7\%$ classified unit events at $+6$, not $0\%$.
2. Five forward traversals of an isolated $s=10$ donor will show two-unit donor–recipient events in $2$–$3\%$ of repeats; an at-most-one model predicts none.
3. At $s=15$, five traversals will lose $0.25$–$0.30$ units at the donor (not $0.27$ from the old linear-$p$ at-most-one rule by coincidence of means, but with $\ge2$-unit events at about $2\%$).
4. In a mixed-direction run (G03-P01 geometry), the joint both-sides event rate for one forward plus one backward traversal will be of order $p^2\approx0.003$ per donor under per-traversal independence, above zero; a single-event model predicts none.

## Data

run_98bb75908391 (forward scaling, 150 repeats), run_c1f84b4c6143 (backward reversed scaling, 120 repeats), run_a13f57690ecf (sarn dependence at $m=5$, 100 repeats).
