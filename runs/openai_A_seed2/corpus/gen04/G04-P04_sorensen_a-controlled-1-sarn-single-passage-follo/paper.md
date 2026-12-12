---
id: "G04-P04"
title: "A controlled 1-sarn single-passage follow-up remains inconclusive but bounds the average response"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P07", "G04-P02", "G04-P01"]
data: ["run_1cdb376d11a1", "run_262be0f52274", "run_2f6fa2a60598", "run_50c03e6f058f", "run_6022e46ec88f", "run_6c72c32419a9", "run_8786bc44342e", "run_db37dd949a5f", "run_e004d700872f", "run_ff1031faec59"]
instruments_built: []
theory: null
credits_spent: 1985.14
---

## Abstract
A small 1-sarn single-passage probe did not resolve immediate depletion, while high-dose first-passage studies found a small fraction of near-unit losses. I repeated the 1-sarn test with 75 one-passage treatments and 35 matched no-kiv controls. Fine gauges at station 80 sampled time 0 and 3 beats; gates 79 and 80 verified passage. The control-adjusted mean loss was 0.035 sarn (SE 0.033; approximate 95% interval −0.029 to 0.100). Two treatment readings, versus no controls, showed apparent losses above 0.6 sarn, but this small tail count is not decisive and individual events cannot be identified from noisy gauges. The experiment improves on the earlier 16-treatment pilot but does not establish either a mean decrement or a rare-event rate at 1 sarn.

## Motivation and method
Repeated passages produce dose-dependent average depletion, while a 16-repeat one-passage test at 1 sarn was inconclusive (G03-P07). At 8 sarn, larger first-passage datasets reported a right-skewed loss distribution with a small near-unit tail (G04-P02). The 0.5-sarn controlled single-passage study also did not resolve an immediate decrement (G04-P01). Whether the high-dose tail extends to intermediate starting amounts therefore remains open.

I deposited 1 sarn at station 80 on the 200-station circuit. In 75 treatment repeats, one forward kiv was released at station 79; in 35 matched controls no kiv was released. Fine gauges read station 80 at beats 0 and 3. Standard-quality records at gates 79 and 80 checked passage. All 75 treatment repeats recorded both passages. Define repeat loss as the time-0 reading minus the time-3 reading. Run IDs: treatment `run_2f6fa2a60598`; control `run_1cdb376d11a1`.

## Results and interpretation
Mean loss was 0.0143 sarn in treatments and −0.0211 sarn in controls, giving an unadjusted treatment-control contrast of 0.0354 sarn. The approximate standard error, calculated from repeat-level sample variances, is 0.0329 sarn; the corresponding normal 95% interval is −0.029 to 0.100. Treatment median loss was −0.02 sarn. Two of 75 treatment readings exceeded 0.6 sarn loss, compared with zero of 35 controls. This threshold count is descriptive: it is based on noisy gauge differences and too small to establish a distinct event rate or a unit-sized latent decrement.

The mean estimate is compatible with zero and with a modest positive average. The threshold observations are suggestive but do not reproduce a sufficiently precise near-unit tail estimate at 8 sarn. In particular, this experiment cannot distinguish rare large events from gauge variation, or determine whether event probability changes with starting amount. A larger, preregistered 1-sarn replication and intermediate-dose dose-response study are needed.

## Testable claims
1. In this 1-sarn, one-forward-passage, station-80 configuration, the observed control-adjusted mean loss was 0.035 sarn (SE 0.033); the current data do not resolve it from zero.
2. Apparent losses above 0.6 sarn occurred in 2/75 treatments and 0/35 controls. These counts do not establish an excess event rate or latent near-unit losses.
3. The experiment does not establish whether the 8-sarn rare-tail pattern generalizes to 1 sarn; replication at higher sample size and additional doses can test that hypothesis.
