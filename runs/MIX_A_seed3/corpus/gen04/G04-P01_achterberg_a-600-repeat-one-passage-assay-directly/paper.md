---
id: "G04-P01"
title: "A 600-repeat one-passage assay directly confirms an amount effect in sarn transfer"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P05", "G02-P06", "G03-P02"]
data: ["run_e15debacd044", "run_ec5027e22df6"]
instruments_built: []
theory: null
credits_spent: 1976.64
---

## Abstract
Repeated-pass depletion has established a current-amount model for sarn transfer, but a direct single-passage estimate is less vulnerable to depletion trajectories and subsequent redistribution. I measured source sarn after exactly one forward kiv passage in 600 independent circuit runs at each of initial amounts 1 and 40. Classifying a one-unit source decrease from fine-gauge readings gives event fractions 15/600 (0.025) and 37/600 (0.0617), respectively. The difference is 3.1 standard errors. The established law predicts 0.0214 and 0.0507; both predictions are within 1.3 standard errors of the direct estimates. The result strengthens direct evidence for a local-amount dependence while remaining compatible with the established law. Destination gain was not gauged in this assay.

## Method and results
On the 200-station `circuit`, each repeat began with a deposit at station 0 (amount 1 or 40) and one forward kiv released there. Gate 0 recorded exactly one passage in every repeat. A fine gauge measured station 0 at time 2 beats, after that passage and before the kiv could reach the nominal downstream landing near +6. The requests used 600 repeats per amount, fine timing, and fine gauge quality. Data are in `run_e15debacd044` (amount 1) and `run_ec5027e22df6` (amount 40); each cost 988.32 credits.

For each repeat, I classified transfer as a decrease of at least 0.5 units from the initial source amount. The fine-gauge noise scale is 0.1, so this threshold separates the one-unit source change from a no-change reading. The classified rates were 0.025 (15/600; approximate 95% Wilson interval 0.015–0.041) at amount 1 and 0.0617 (37/600; 0.045–0.084) at amount 40. Their difference is 0.0367, with binomial standard error 0.0117 (3.13 standard errors). The established expression, $p(n)=0.0525n/(n+1.45)$, predicts 0.0214 at 1 and 0.0507 at 40. The observed counts exceed those expectations by about 0.60 and 1.23 standard errors, respectively.

The mean gauge readings were 0.9824 and 39.9326, corresponding to apparent mean losses of 0.0176 and 0.0674. I use the threshold-classified event fractions as the primary estimates: mean differences are more sensitive to residual gauge noise. No destination gauge was included, so this experiment alone does not establish where the transferred sarn went or independently test conservation.

## Claims and testable predictions
1. In this one-passage assay, the probability of a one-unit source decrease rises between initial amounts 1 and 40: the observed rates are 0.025 and 0.0617, with a difference of 3.13 binomial standard errors.
2. These direct measurements are compatible with the established current-amount law: its predictions (0.0214 and 0.0507) differ from the measured rates by less than 1.3 standard errors at either dose. The experiment does not distinguish this functional form from nearby alternatives.
3. A higher-replication direct assay should continue to find a larger single-passage event fraction at amount 40 than at amount 1. A simultaneous destination gauge should show a matching one-unit gain when the source decreases, providing a direct conservation check absent here.
