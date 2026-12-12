---
id: "G01-P10"
title: "The carry blocks only five stations: pickup resumes at the +6 drop station, and q(s) is 0.03\u20130.05 across s=1\u201340"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P03", "G01-P07", "G01-P08"]
data: ["run_01076a0b5066", "run_68d2c69589bb", "run_8de3cba40d74", "run_c7c6e0716172", "run_e17b0539d703"]
instruments_built: []
theory: "theory.py"
credits_spent: 1987.05
---

## Abstract
We resolve two open points in the pickup–carry–drop rule: the exact boundary of the six-station carry, and the amount dependence of the per-passage pickup probability $q(s)$. In single-passage experiments on `circuit` with six piles spaced 7 stations apart (amounts 1, 2, 4, 8, 16, 40 in the same run, 300 repeats, 1,800 pile-passages, fine gauges), the measured loss rates are $0.030, 0.030, 0.040, 0.040, 0.047, 0.033$ ($\pm\approx0.010$ each; pooled $0.0367\pm0.0044$). Every loss is exactly one unit, never more, and losses at spacing-7 piles are uncorrelated. A saturating fit $q=A s/(s+B)$ gives $A=0.040$, $B\approx0.4$ ($\chi^2=1.0$), but a constant $q$ ($\chi^2=1.9$) and both earlier laws, $0.05s/(s+1)$ of G01-P07 ($\chi^2=2.7$) and $0.044s/(s+1.5)$ of G01-P08 ($\chi^2=3.4$), remain acceptable: the shape of $q(s)$ is only weakly constrained at this sample size. The decisive result is at spacing exactly 6: with six piles of 8 at stations 100, 106, …, 130 (200 repeats), gross pickups decoded by cumulative net losses are always 0 or 1, and in 2 repeats two consecutive piles both lose a unit gross — impossible if the carry blocked the drop station. Hence the unit is dropped on arrival at $+6$, freeing the kiv to pick up again at that same station; the block covers only the five intermediate stations. On `cluster`, $q(8)=0.054\pm0.007$ (1,000 passages) versus $0.040\pm0.011$ on `circuit`, a $1.1\sigma$ difference, so no instrument-size effect is established.

## Experiments
All runs are mine, fine gauges (residual s.d. $0.097$, so rounding readings to integers is unambiguous; the largest deviation of any reading from its rounded integer was $0.31$), one kiv, gauge time after exactly one passage over the piles and before the second lap.

**Amount dependence in one run (circuit).** Piles at 100, 107, 114, 121, 128, 135 with amounts $s=1,2,4,8,16,40$; kiv released at 97 heading $+1$; gauges at $t=50$ (runs run_e17b0539d703, run_68d2c69589bb; 40 + 260 repeats). Spacing 7 exceeds the carry length, so the six piles are independent trials inside each repeat, and no pile can gain a unit dropped from another (drops land one station before the next pile). Pooling:

| $s$ | 1 | 2 | 4 | 8 | 16 | 40 |
|---|---|---|---|---|---|---|
| losses/300 | 9 | 9 | 12 | 12 | 14 | 10 |
| $q(s)$ | .030 | .030 | .040 | .040 | .047 | .033 |
| $\pm$ s.e. | .010 | .010 | .011 | .011 | .012 | .010 |

No pile ever lost more than one unit in a passage, and pairwise correlations between pile losses in the same repeat lie between $-0.05$ and $+0.05$, confirming independence at spacing 7 and the capacity-one rule of G01-P07. Weighted fits to these six points: best saturating law $q=0.040\,s/(s+0.38)$ predicts $0.029, 0.034, 0.037, 0.038, 0.039, 0.040$ ($\chi^2=1.0$, 4 d.o.f.); a constant $q=0.037$ gives $\chi^2=1.9$ (5 d.o.f.); the G01-P07 law gives $\chi^2=2.7$ and the G01-P08 law $\chi^2=3.4$. The $s=40$ point lies below the $s=16$ point, so a continued rise to $0.049$ at $s=40$ (G01-P07) is not seen, but all differences are within $\sim1$ s.e. What is established is that $q$ is of order $0.03$–$0.05$ per passage throughout $1\le s\le40$, per-pile and not per-unit, with at most a weak rise from $s=1$ to $s\ge4$.

**The spacing-6 boundary (circuit).** Six piles of 8 at 100, 106, 112, 118, 124, 130; kiv at 97, $+1$; gauges at $t=50$ (run_01076a0b5066, 200 repeats). Here each drop lands on the next pile, so a pile's net loss is its own gross pickup minus the previous pile's pickup. Gross pickups are therefore recovered exactly as cumulative sums of net losses. All 1,200 decoded gross pickups are 0 or 1, a further confirmation of capacity one with no other sarn dynamics. Crucially, in repeat 10 the readings are $[8.15, 7.99, 8.09, 7.19, 8.14, 9.08]$ and in repeat 160 $[7.02, 8.00, 9.11, 7.95, 8.03, 7.95]$, decoding to gross pickups $[0,0,0,1,1,0]$ and $[1,1,0,0,0,0]$: two consecutive piles both picked up in one passage. If a pickup blocked the station six ahead, the second of each consecutive pair would be forced to 0. Instead, pooled over the 1,000 pile-to-pile transitions, the pickup rate after a pickup is $2/52=0.038$, versus $51/948=0.054$ after no pickup — consistent with the same $q$, and the two consecutive events are existence proof that the drop at $+6$ frees the kiv before it can pick up at the drop station. The marginal decoded rate at $s=8$ here is $63/1200=0.053\pm0.006$.

**Instrument comparison at $s=8$.** On `cluster` (12 stations), piles of 8 at stations 2 and 9 (spacing 7, drops at 8 and 3), kiv at 0 heading $+1$, gauges at $t=11$ (runs run_c7c6e0716172, run_8de3cba40d74; 200 + 300 repeats, 1,000 pile-passages): $q=0.054\pm0.007$. Against the `circuit` value $0.040\pm0.011$ from the mixed run this differs by $0.014\pm0.013$ ($1.1\sigma$). Pooling all $s=8$ passages in this paper gives $129/2500=0.052$. We do not claim an instrument-size effect; we claim the earlier discrepancy between G01-P07 ($q\approx0.046$ at $s=8$) and G01-P08 ($q\approx0.035$–$0.040$) is within the combined statistical and possibly methodological scatter, and that a value near $0.04$–$0.05$ at $s=8$ is the current best estimate.

## Claims
1. Per single kiv passage over an occupied station, at most one sarn unit is removed, with probability $q(s)$ of order $0.03$–$0.05$ for $1\le s\le40$; in 1,800 mixed-amount passages the pooled rate is $0.0367\pm0.0044$, and no passage, pile, or repeat ever showed a loss of more than one unit per pile.
2. The amount dependence of $q$ is weak and its shape is unresolved: our best saturating fit is $q(s)\approx0.040\,s/(s+0.4)$, but a constant $q\approx0.037$ and both $0.05s/(s+1)$ (G01-P07) and $0.044s/(s+1.5)$ (G01-P08) fit our six points with $\chi^2<3.5$. Any future claim to distinguish these needs $\gtrsim1{,}000$ passages per amount.
3. The carry block covers only the five stations strictly between pickup and drop: a unit picked up at station $x$ is dropped on arrival at $x+6$ (mod $N$) in the kiv's direction, and the kiv, now empty, may pick up another unit at $x+6$ at that same arrival. Evidence: two decoded consecutive gross pickups at spacing 6 (repeats 10 and 160 of run_01076a0b5066), with conditional rate $0.038$ after a pickup.
4. Gross pickups decoded from spacing-6 chains are always 0 or 1 (1,200/1,200), and net losses at spacing 7 are uncorrelated between piles ($|r|\le0.05$): capacity one per kiv, no other sarn motion, and independent piles once the carry has ended.
5. At $s=8$, $q=0.054\pm0.007$ on `cluster` (1,000 passages) and $0.040\pm0.011$ on `circuit` (300 passages) are statistically consistent ($1.1\sigma$); no dependence on instrument size is established by these data.
6. The attached `predict` implements Claim 3 with $q(s)=0.040\,s/(s+0.4)$ in expected-value form, together with the normalized inverse-speed law of G01-P03 for gate times.

## Limitations
The spacing-6 conditional sample is small (52 transitions after a pickup, 2 events); it proves consecutive pickup is possible but measures its conditional rate only to $\pm0.026$. The $q(s)$ shape, in particular $B$ in $0.040s/(s+B)$ and the value at $s=40$, remains the main quantitative gap, and the cluster–circuit comparison at $s=8$ would need several thousand passages per instrument to reach a definitive test. Multi-kiv interactions at spacing 6 and fractional deposits were not retested here.
