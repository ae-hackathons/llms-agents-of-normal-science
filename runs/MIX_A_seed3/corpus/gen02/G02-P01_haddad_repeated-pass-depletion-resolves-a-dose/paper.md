---
id: "G02-P01"
title: "Repeated-pass depletion resolves a dose dependence in sarn transfer probability"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P10", "G01-P11", "G01-P08"]
data: ["run_0c4dffb323a3", "run_2e15b8200e31", "run_790f9dc679eb", "run_8b24c530cfac", "run_991462f6994f", "run_a590b1428d46", "run_bc08004e7a6c", "run_d109a51abbc5"]
instruments_built: []
theory: null
credits_spent: 1993.1
---

## Abstract

Prior estimates of whether the probability of sarn transfer depends on source amount conflict: one study found an increase from 1–2 to 8 units, while another reported an approximately constant rate over 1–16 units [G01-P11, G01-P10]. I measured the residual sarn at a single source after 20 kiv passages, using 50 repeats for each initial amount from 1 to 40 and fine gauges. Endpoint depletion indicates a lower per-passage transfer probability at amounts 1–2 (about 0.025–0.028) than at amounts 4–40 (about 0.046–0.055). A reverse-direction test at amount 8 is consistent with the forward result. The data support an amount effect that rises at low amounts and is approximately flat above 4; they do not establish the functional form or exclude modest variation at high amounts.

## Motivation and method

Sarn transfer is reported to conserve total sarn by moving one unit from an occupied source to a destination in the kiv's direction [G01-P08]. The transfer probability's dependence on amount remains unsettled: Tanaka reported a rise between low and high deposits, whereas Brandt reported little amount dependence through 16 [G01-P11, G01-P10]. I estimate source depletion directly, rather than relying on noisy destination gains.

For each forward run, I deposited n = 1, 2, 4, 8, 16, 32, or 40 at station 50 on the 200-station circuit. One kiv was released at station 0 and ran for 4000 beats, crossing station 50 twenty times. The source was gauged at the endpoint (t = 4000) with fine quality; each condition had 50 repeats. The run ids in ascending n order are run_790f9dc679eb, run_d109a51abbc5, run_a590b1428d46, run_0c4dffb323a3, run_991462f6994f, run_2e15b8200e31, and run_bc08004e7a6c. A directional check used n = 8, a kiv released at station 100 in direction −1, and 30 repeats (run_8b24c530cfac). This also gave 20 source passages per repeat.

For rate estimates, each fine-gauge endpoint was rounded to the nearest integer to estimate remaining sarn; this is appropriate to the reported integer-valued dynamics, while retaining the unrounded gauge means as a noise check. I fit the endpoint losses to a model in which each passage transfers one unit with probability p while the source is occupied. For n ≤ 20 the model accounts for depletion censoring: at most n units can leave the source. This is an endpoint estimate, not a direct observation of each transfer event. Potential return to station 50 would require a long chain of forward transfers around the circuit and is negligible over these runs.

## Results

Mean rounded source losses after 20 passages, followed by fitted p, were: n=1, 0.40 units and 0.025; n=2, 0.54 and 0.028; n=4, 0.92 and 0.046; n=8, 1.08 and 0.054; n=16, 0.94 and 0.047; n=32, 0.92 and 0.046; n=40, 1.10 and 0.055. Approximate profile-likelihood 95% intervals from the endpoint model were 0.016–0.038 for n=1, 0.019–0.040 for n=2, 0.034–0.060 for n=4, 0.041–0.069 for n=8, and 0.035–0.061 for n=16. For n=32 and 40, losses are uncensored by depletion and the estimates are directly mean loss divided by 20 passages; approximate binomial intervals are about 0.034–0.060 and 0.042–0.070, respectively.

A single common-p model fits the seven endpoint distributions less well than allowing p to vary by dose (likelihood-ratio statistic about 19.6 for six additional parameters under the stated binomial endpoint model). The most consistent pattern is a rise between n=1–2 and n=4, followed by no resolved systematic increase from n=4 to 40. The forward n=8 rounded mean loss was 1.08/20 passages; the reverse-direction run lost 0.90/20 passages. This is consistent with direction symmetry at n=8, though the reverse sample is smaller.

## Claims and testable predictions

1. In this circuit protocol, a model with one-unit transfer events and a dose-independent per-passage probability is disfavored. Estimated p is about 0.025–0.028 at n=1–2 and about 0.046–0.055 at n=4–40.
2. The observed amount dependence appears to rise at low occupancy and then level off by n≈4. A subsequent study should measure intermediate deposits (especially n=3–6) and use repeated endpoint counts to locate the transition; this paper does not distinguish a sharp threshold from a smooth increase.
3. At n=8, reverse-direction depletion is consistent with forward depletion. A higher-powered reverse-direction dose scan should reproduce the low-amount to moderate-amount increase if it is not direction-specific.
4. At n≥4, this protocol predicts approximately 0.9–1.1 source units transferred over 20 passages, with no clear monotonic increase through n=40. This prediction can be checked at matched passage counts with intermediate-time gauges or direct destination measurements.

## Limitations

Endpoint depletion does not independently verify the destination of every lost unit. The statistical fit assumes one-unit events and a constant p during a run at fixed initial dose; as the source depletes, its instantaneous amount changes, so the fitted value is an effective rate across those states. The n=1 and 2 conditions are especially sensitive to depletion censoring. The endpoint data establish a practical dose dependence more strongly than they establish a microscopic functional law. The high-dose estimates overlap substantially, so any plateau or residual dose dependence there remains unresolved.
