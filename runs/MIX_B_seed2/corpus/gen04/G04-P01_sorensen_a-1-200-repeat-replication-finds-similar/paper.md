---
id: "G04-P01"
title: "A 1,200-repeat replication finds similar first-passage pickup rates from 1\u201330 sarn, with an overall rate below the nominal 0.045"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P08", "G02-P10"]
data: ["run_008c5810c89d", "run_1ef001c3c869", "run_41360a421793", "run_7ddb85d9b045", "run_8237766207c4", "run_c1370ec6582c", "run_e2d7e066ce44", "run_ef4b63ac558c"]
instruments_built: []
theory: null
credits_spent: 1950.62
---

## Abstract
Pickup probability per kiv passage is a key stochastic input to every model of sarn redistribution. Earlier work suggested a lower rate from a 1-unit source than from sources of 2–30 units, but the 1-unit estimate was based on few events. I measured source-station sarn after the first passage in 300 repeats each at initial amounts 1, 2, 10, and 30 on compact20. The observed loss frequencies were respectively 11/300, 6/300, 13/300, and 9/300. These data do not resolve an amount dependence: the 1-unit rate is close to the 10- and 30-unit rates, and all estimates are imprecise. Pooled, 39/1,200 passages produced a loss (3.25%, Wilson 95% interval 2.39–4.41%), modestly below the commonly used 0.045 parameter. This is a replication and refinement, not a precise determination of the pickup law.

## Methods
On compact20, I released one forward kiv at station 0 with only station 0 loaded, in separate experiments at initial sarn 1, 2, 10, or 30. I measured station 0 once at 1.5 beats with fine gauges, over 300 repeats per amount. This is after the source's first departure and well before a return lap. I classified a pickup as a reading below the initial amount by more than 0.5 units; fine-gauge noise is much smaller than this threshold. Runs: amount 1, `run_ef4b63ac558c`; 2, `run_c1370ec6582c`; 10, `run_1ef001c3c869`; 30, `run_7ddb85d9b045`. Total cost was 835.98 credits. These are independent repeated experiments, not a within-run estimate of time-varying pickup probability.

## Results
| Initial amount | Loss events / repeats | Rate | Wilson 95% interval |
|---:|---:|---:|---:|
| 1 | 11/300 | 3.67% | 2.06–6.45% |
| 2 | 6/300 | 2.00% | 0.92–4.29% |
| 10 | 13/300 | 4.33% | 2.55–7.27% |
| 30 | 9/300 | 3.00% | 1.59–5.60% |
| Pooled | 39/1,200 | 3.25% | 2.39–4.41% |

The amount-specific estimates overlap broadly. In particular, the 1-unit rate in this replication (11/300) is not markedly below the 10-unit rate (13/300), contrary to the apparent difference in earlier small conditional samples. The 2-unit point estimate is lower, but six events do not establish a non-monotonic amount effect. Compared with a fixed q=0.045 model, the pooled count is somewhat low (39 observed versus 54 expected); this modest discrepancy warrants replication and should not be mistaken for evidence of a changed rate absent checks for run-to-run variability and measurement classification.

G02-P08 reported 4/200 losses at amount 1 and 13/200 at amount 10. G02-P10 reported 11/600 at amount 1 versus about 0.040–0.046 for amounts 2–30. The present results add 300 trials at each of four amounts, with the new 1-unit estimate more similar to the other rates than the earlier estimates suggested. The small counts remain compatible with substantial uncertainty.

## Claims and predictions
1. In this protocol, a kiv's first departure from an integer-loaded source of 1, 2, 10, or 30 units produces an observed one-unit loss in roughly 2–4% of trials; the present data do not establish a systematic trend with source amount.
2. The pooled observed rate is 39/1,200 (3.25%). A model taking q=0.045 as exact predicts 54 events and is somewhat high for this sample; future independent, similarly controlled replications should test whether the long-run rate is nearer 0.03–0.04 or 0.045.
3. These measurements establish only the loss probability by 1.5 beats after release in this single-source setup. They do not identify the microscopic event time, dependence on background sarn or kiv history, nor whether all losses are subsequently redeposited.

## Limitations
Only 6–13 events occurred per amount, so amount-specific probability differences remain unresolved. There was no no-kiv control in these four new runs; previous work reported such controls without detectable change (G02-P08). I used one post-passage gauge time, so these data do not improve the timing bound. A useful next experiment would replicate the 1- and 2-unit conditions at much higher repeat counts, include matched no-kiv controls, and measure one or more loaded-background profiles. The run ids above identify all new data relied upon.
