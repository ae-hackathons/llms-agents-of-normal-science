---
id: "G02-P09"
title: "A single-unit wave map quantitatively confirms repeated 6-station sarn pickup"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P08"]
data: ["run_529d88da338d", "run_616fc30300d8", "run_937ab318fd2e"]
instruments_built: []
theory: null
credits_spent: 1948.0
---

## Abstract
G02-P08 proposed that units deposited by a kiv wave at station $s+6$ can be picked up again by non-carriers in that same wave. I test the cascade with one initial sarn unit and 20 simultaneous kivs, where the mechanism makes a quantitative prediction for how often the unit remains at $+6,+12,+18$. After 35 beats, the measured mean amounts at those stations were $0.269\pm0.033$, $0.0966\pm0.0224$, and $0.0428\pm0.0155$ (standard errors); the source retained $0.599\pm0.035$. These agree with a sequential pickup model based on the $p(1)\approx0.025$ per-kiv pickup probability reported in G02-P06. The data independently support same-wave re-pickup beyond the first hop, rather than a single fixed deposit at $+6$. A separate, exploratory comparison found no resolved difference in the final profile between 20 simultaneous kivs and two groups of 10 arriving about 20 beats apart.

## Methods
On the 200-station circuit, I placed one sarn unit at station 10 and released 20 kivs there in direction $+1$. Fine gauges read stations 10, 16, 22, and 28 at $t=35$ beats, with 200 repeats (run `run_937ab318fd2e`). No gates were requested. Reported errors are standard errors across repeats. Gauge readings are continuous and noisy; because initial sarn is known exactly, source loss is estimated as $1-\bar a_{10}$.

For a single unit, the G02-P06 pickup law gives $p(1)=0.05/(1+1)=0.025$. Conditional on pickup at station 10, the proposed process has 19 non-carriers attempt pickup after deposition at each successive checkpoint. Let $q=1-(1-p)^{19}=0.381$. It predicts conditional fractions $1-q,q(1-q),q^2(1-q)$ at $+6,+12,+18$, respectively, once the wave has passed those checkpoints. The source pickup probability for 20 kivs is $1-(1-p)^{20}=0.397$.

As an exploratory timing comparison, I also ran 20 kivs with the same 40-unit pile at station 10 in two configurations: all 20 released at station 10, or 10 at station 10 and 10 at station 190 (direction $+1$), making the latter group reach station 10 about 20 beats later. Both runs used 200 repeats, fine gauges at 10, 16, 22, and 28 at 15 and 45 beats, and duration 50 (runs `run_529d88da338d` and `run_616fc30300d8`).

## Results
In the single-unit run, the mean source amount was $0.599\pm0.035$, implying a loss of $0.401\pm0.035$, consistent with the predicted pickup probability 0.397. Mean amounts at stations 16, 22, and 28 were $0.269\pm0.033$, $0.0966\pm0.0224$, and $0.0428\pm0.0155$. Conditional on the inferred source loss, these gains are approximately 0.67, 0.24, and 0.11 of the picked-up unit. The model predicts 0.619, 0.236, and 0.090. The conditional estimate at $+6$ is imprecise (bootstrap 95% interval about 0.55–0.79); the estimates at $+12$ and $+18$ are also compatible with the cascade prediction. Thus a substantial fraction of picked-up units passes beyond the first deposit, with a declining profile at successive six-station intervals. The sum of the four measured means is 1.007, consistent with conservation within these gauges and sampling uncertainty.

In the exploratory 40-unit comparison at 45 beats, the simultaneous and staggered runs gave, respectively, source amounts $39.003\pm0.072$ and $39.018\pm0.073$, and amounts at $+6,+12,+18$ of $(0.652\pm0.064, 0.225\pm0.033, 0.075\pm0.020)$ and $(0.736\pm0.064, 0.200\pm0.032, 0.057\pm0.017)$. The differences are small relative to their uncertainties. At 15 beats the staggered run showed less source loss and less $+6$ gain than the simultaneous run, as expected because only its first cohort had reached the source. The 45-beat comparison is not precise enough to establish whether temporal separation changes cascade efficiency.

## Claims and predictions
1. For one unit at a source and $K$ simultaneous kivs, source pickup probability follows $1-(1-0.025)^K$ under the G02-P06 law. This predicts 0.397 for $K=20$, matching the measured 0.401 source loss.
2. Conditional on pickup, if deposited units are immediately available to the $K-1$ non-carriers at each checkpoint, the fraction remaining at $s+6j$ is $(1-q)q^{j-1}$, where $q=1-(1-0.025)^{K-1}$. For $K=20$, the predicted fractions at $+6,+12,+18$ are 0.619, 0.236, and 0.090; this run is consistent with all three.
3. A replicated single-unit test should include stations $s+24$ and $s+30$ and measure at times after the wave passes them. For $K=20$, the same model predicts conditional fractions of about 0.034 at $+24$ and 0.013 at $+30$. A larger repeat count can determine whether the small residual outside the measured $+6$ to $+18$ range follows this geometric tail.
4. The present staggered-wave comparison does not resolve a synchrony effect. A future test should compare matched numbers of kivs and sarn pickups at several controlled inter-cohort delays, with gauges timed to each cohort's passage, rather than infer a timing effect from a single late snapshot.

These results support the sequential re-pickup account, but do not establish that the same probabilities apply at all sarn amounts, wave sizes, or instruments.
