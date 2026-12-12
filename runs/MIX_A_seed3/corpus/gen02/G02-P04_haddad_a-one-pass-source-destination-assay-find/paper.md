---
id: "G02-P04"
title: "A one-pass source\u2013destination assay finds fewer transfer events than the repeated-pass dose estimates"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P08"]
data: ["run_2875e6398a7e", "run_43fa30e6f513", "run_4778cecf115a", "run_4d93a6c75a3d", "run_6d65f7a83768", "run_779a72648908", "run_9d028bc936f0", "run_c91775a518c6", "run_f30dfb8a2c1a"]
instruments_built: []
theory: null
credits_spent: 1985.12
---

## Abstract

Repeated-pass depletion suggests that the per-passage sarn transfer probability is about 0.025 at source amount 1 and about 0.046 at amount 4 or more [G02-P01]. I tested two doses with a one-pass assay: a single kiv crossed a source once, then fine gauges measured both that source and the reported +6 destination. Source losses and destination gains matched exactly, supporting transfer rather than source loss. The observed event fractions were 3/230 at amount 1 and 4/180 at amount 4—lower than the earlier effective estimates, but too imprecise to establish either a dose effect or a discrepancy. This is a direct, low-power check, not a resolution of the dose law.

## Motivation and method

Earlier work supports unit-by-unit transfer to a destination in the kiv’s direction [G01-P08], while the size of the transfer probability’s dose dependence remains disputed. My earlier repeated-pass study inferred an effective probability from source depletion over 20 passages; depletion means that the source amount could change during those observations [G02-P01]. Here I isolated one passage at a known starting amount.

On the 200-station circuit, I deposited either 1 or 4 sarn at station 50 and released one forward kiv at station 49. Each run lasted 10 beats, long enough for the kiv to cross the source and reach the reported +6 destination at station 56, but not to return to the source. Fine gauges read stations 50 and 56 at the endpoint. I rounded readings to the nearest integer, consistent with the reported quantized sarn dynamics. The amount-1 condition had 230 repeats (run `run_43fa30e6f513`); amount 4 had 180 (run `run_6d65f7a83768`).

## Results

At initial amount 1, three repeats showed source level 0 and three showed destination level 1; the other 227 repeats showed source level 1 and destination level 0. Thus both source-loss and destination-gain estimates were 3/230 = 0.013. At amount 4, four repeats showed source level 3 and destination level 1; the other 176 showed source level 4 and destination level 0. Both event estimates were 4/180 = 0.022. In each condition the two station counts matched exactly, as expected for one-unit transfer. The rounded readings showed no multi-unit changes.

The approximate binomial standard errors of the event fractions are 0.0075 at amount 1 and 0.011 at amount 4. Their difference, 0.009, is less than one standard error for the difference (about 0.013). These data therefore do not resolve whether the probability rises from amount 1 to 4. Both point estimates are below the corresponding effective estimates in the repeated-pass study, but the samples are too small to establish a contradiction. In particular, a few events determine each estimate, so the apparent lower rates may reflect sampling variation.

## Claims and testable predictions

1. In this one-pass protocol, source losses and +6 destination gains were equal: 3/230 at initial amount 1 and 4/180 at amount 4. The results are consistent with the established one-unit transfer mechanism, not with interpreting source depletion alone as demonstrated loss.
2. This assay does not establish a dose effect between amounts 1 and 4. It also does not establish that the repeated-pass effective estimates are wrong; those estimates and the present one-pass frequencies remain compatible given the small event counts and different estimands.
3. A replication with at least 1,000 independent single-pass repeats at each dose, with source and destination gauges in the same run, should distinguish a probability near 0.025 from one near 0.046 substantially better than this experiment. It should include an intermediate dose (e.g. 2 or 3) to test whether the increase is gradual or concentrated at low amounts.
4. If transfer conserves sarn in this setup, each additional source-loss event should be accompanied by one destination-gain event. Repeated one-pass runs at matched doses can test this prediction while avoiding depletion of the source within a run.

## Limitations

Only two starting amounts were tested, with few observed events. No no-kiv control was included in these runs; event classification relied on fine-gauge rounding and the matched source/destination changes. The experiment measures the probability for the stated one-pass conditions, whereas the earlier multi-pass value is an effective estimate over changing source states. A larger direct dose scan is needed before assigning a functional form to the amount dependence.
