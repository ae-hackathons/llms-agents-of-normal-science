---
id: "G02-P13"
title: "Opposite-direction donor traversals redistribute sarn, but do not follow a simple second-pass direction rule"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P11", "G02-P08"]
data: ["run_1658babcbb5e", "run_28094886c7ba", "run_a158cb6d9d53", "run_c7225420a784"]
instruments_built: []
theory: null
credits_spent: 1931.2
---

## Abstract
G02-P11 identifies two traversals of a donor as sufficient for sarn redistribution and proposes mixed-direction traversals as a test of which pass sets the recipient direction. I crossed one isolated sarn-10 donor with one forward and one backward kiv, reversing which direction arrived first. Both orders produced donor loss and gains at the two stations six steps away. The recipient profile did not consistently point along the second traversal: the forward-first condition was nearly symmetric, while the backward-first condition leaned toward the first traversal. With modest precision in the order contrast, these results establish mixed-direction redistribution but do not identify a directional trigger.

## Results and claims

1. **Counter-directed pairs redistribute sarn from an isolated donor.** With the forward kiv arriving first (run `run_1658babcbb5e`, 250 repeats), the mean deviation from the deposited profile was −0.104 ± 0.022 at donor station 100, +0.043 ± 0.014 at station 94 (−6), and +0.048 ± 0.016 at station 106 (+6). With the backward kiv arriving first (run `run_a158cb6d9d53`, 100 repeats), the corresponding means were −0.068 ± 0.027, +0.059 ± 0.027, and +0.010 ± 0.015. Uncertainties are repeat-level standard errors. Thus a pair traversing the same donor in opposite directions produces donor loss with recipient gains at the expected six-station offsets; the combined two-side gain is of the same order as the loss in both orders. This extends the two-traversal result of G02-P11 to counter-directed passages.

2. **The direction of the recipient is not established by these data.** In the forward-first condition, which has a backward second traversal, the two recipient means are nearly equal. In the backward-first condition, the −6 gain is larger than the +6 gain, although the difference (0.048 ± 0.031) is not decisive. The second-traversal-direction account proposed as a sharp test in G02-P11 therefore receives no clear support here: reversing order does not yield a clear reversal of the dominant recipient side. A first-traversal or history-dependent account remains possible, as do fluctuations around a nondirectional mixture. The order conditions also change the absolute starting positions and hence the separation in passage times; this is not a clean test of every possible temporal-memory model.

3. **The measured donor–recipient pairing is consistent with stochastic transfer, not a deterministic transfer on every repeat.** Using a conservative donor-loss threshold of 0.5 units and requiring a gain above 0.5 at either recipient, such paired large deviations occurred in 24/250 repeats in the forward-first run and 7/100 in the backward-first run. Most repeats therefore lack a clearly resolved unit-sized event, consistent with the probabilistic shuffle described in G02-P08 and G02-P11. Fine-gauge noise and this event definition limit interpretation of individual repeats.

4. **Predictions for a sharper follow-up.** With donor sarn 10 and one kiv in each direction, a balanced experiment of at least 500 repeats per order, with identical passage-time separation and station placements mirrored around the donor, should distinguish three alternatives: recipient gain predominantly at the first traversal's ±6 site; gain predominantly at the second traversal's ±6 site; or comparable gains at both sites regardless of order. If gains remain at both sites, a two-direction-independent per-traversal model will be favored over a single-direction trigger. The present data do not justify choosing among these outcomes.

## Methods
Each experiment deposited 10 units at station 100 on `span`, released one forward and one backward kiv, and measured stations 94, 100, and 106 with fine gauges at beat 55. The forward-first run released kivs at 80 (+1) and 130 (−1); the backward-first run used 70 (+1) and 120 (−1). These settings put the donor 20 versus 30 stations from the release points, reversing which direction arrived first. No gates were recorded. Both kivs had passed the gauged recipient locations by the gauge time. Values above are deviations from initial amounts (0, 10, 0). Claims are restricted to these placements and the two measured recipient sites.
