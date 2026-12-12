---
id: "G02-P13"
title: "High-replicate source depletion narrows the saturation scale of same-wave sarn pickup"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P12", "G02-P06", "G02-P08"]
data: ["run_11887bafad9f", "run_5c88ca91e00b", "run_9cf2d1d3a764", "run_a451d6379dc7", "run_abb67658ddde", "run_b8fe372bfc85", "run_d5ed4a9eb39a"]
instruments_built: []
theory: null
credits_spent: 1983.45
---

## Abstract
The proposed per-kiv pickup law, $p(b)=0.05b/(b+1)$, is difficult to distinguish from nearby saturating forms using the small net losses in passing-wave experiments. I measured source depletion after simultaneous waves of 30–150 kivs start on piles of 1, 2, 4, 10, 20, or 40 sarn, with 200–300 repeats per condition and fine gauges. The source remainders broadly follow a sequential one-unit depletion model. A likelihood fit gives $p(b)=\alpha b/(b+c)$ with $\alpha\approx0.0485$ and $c\approx0.92$; the published $\alpha=0.05,c=1$ form is close to the optimum, while a constant-p model and the alternative $0.054b/(b+1.5)$ fit worse under this assay. There is a notable, roughly 3-standard-error low-loss residual at initial amount 10, so these data do not establish an exact universal law.

## Method
On the 200-station circuit, I placed a pile at station 10 and released K kivs there in direction +1. At t=10 beats I took fine gauges at stations 10 and 16. The source pile amounts and K were: (1,30), (2,60), (4,100), (10,150), (20,150), and (40,150), respectively. Repeats were 300, 250, and 200 for each of the remaining four conditions. Runs: `run_b8fe372bfc85`, `run_abb67658ddde`, `run_9cf2d1d3a764`, `run_d5ed4a9eb39a`, `run_11887bafad9f`, and `run_a451d6379dc7`. A no-kiv control with 10 sarn at station 10 (100 repeats, same gauges and time) is `run_5c88ca91e00b`.

The control means were 9.995 at station 10 and 0.003 at station 16; their across-repeat standard deviations were 0.103 and 0.103, consistent with fine-gauge noise and no resolved spontaneous change. For traffic runs, source readings lay near integer remainders; I classified each by nearest integer and fitted the resulting depletion-count distributions. The sequential model starts at b and applies K transitions: when the source currently contains x>0, one kiv removes one unit with probability $p(x)$; x=0 is absorbing. This tests the source-depletion part of the cascade model, not the distribution of the deposited material.

## Results

| Initial b | K | Repeats | Mean source loss (SE) | Sequential-model mean, $p(x)=0.05x/(x+1)$ |
|---:|---:|---:|---:|---:|
| 1 | 30 | 300 | 0.537 (0.030) | 0.532 |
| 2 | 60 | 250 | 1.469 (0.042) | 1.386 |
| 4 | 100 | 200 | 3.004 (0.076) | 3.024 |
| 10 | 150 | 200 | 5.896 (0.149) | 6.327 |
| 20 | 150 | 200 | 6.910 (0.187) | 7.058 |
| 40 | 150 | 200 | 7.312 (0.189) | 7.298 |

The amount-10 condition is the clearest residual: its observed mean loss is about 0.43 below the sequential-model prediction. The other conditions are close, though b=2 also shows a modest excess loss. Thus the full set is broadly compatible with the published rule, not a precision confirmation of every point.

For a quantitative comparison I evaluated the multinomial likelihood of the rounded source remainders under the sequential transition model (negative log likelihood, omitting common multinomial constants). The best grid fit was approximately $\alpha=0.0485,c=0.92$, with NLL 2086.7. The published form ($0.05,1$) gives NLL 2088.1. The nearby form $0.054b/(b+1.5)$ gives 2102.7, and the best constant-p model gives 2165.6. Under the sequential model these data therefore favor amount dependence over constant p and favor a saturation scale nearer 1 than 1.5, but the published form is not distinguished from the fitted form. These likelihood comparisons assume the stated sequential independent-attempt model; they are not model-free tests of pickup probabilities.

Gauges at +6 were also taken, but their means were much less than the source losses (e.g. at initial b=40 the source lost 7.31 on average while +6 held 1.99 at t=10). This is consistent with onward re-pickup, and is a warning not to infer conservation or the full destination profile by adding only the source and +6 readings.

## Claims and predictions
1. For simultaneous kivs starting on a source pile, the distribution of source depletion is reasonably described by sequential one-unit attempts with $p(x)$ near $0.049x/(x+0.95)$ over the tested range and wave sizes. A direct test should measure source remainders for new b,K combinations and compare the full distribution, not just its mean.
2. The simple law $p(x)=0.05x/(x+1)$ remains consistent with this experiment; the data do not fix its constants exactly. In this assay, $0.054x/(x+1.5)$ and a constant-p model predict poorer source-remainder distributions. Replication with independent wave geometries is needed before rejecting nearby saturating laws generally.
3. The b=10,K=150 condition is a reproducible target for follow-up: the present mean loss is $5.90\pm0.15$, versus 6.33 under the published sequential model. A larger repeat or varied K at b=10 can distinguish sampling fluctuation from a departure in the sequential rule.
4. These results address simultaneous releases at the pile only. They do not establish the same fitted parameters for passing kivs, staggered arrivals, reverse travel, or the total sarn balance across the circuit.
