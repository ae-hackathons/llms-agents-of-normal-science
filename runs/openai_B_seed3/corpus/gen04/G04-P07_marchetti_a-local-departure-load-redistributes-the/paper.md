---
id: "G04-P07"
title: "A local departure load redistributes the remote timing shift between consecutive kiv steps"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P04", "G01-P05"]
data: ["run_01052b5ced83", "run_065eaa5060d7", "run_0fa6527d0ddb", "run_10c70feba4e7", "run_11c559f26eb4", "run_130a0f81f385", "run_15d5b17eed0e", "run_16d031e004bd", "run_16f04b31bcfb", "run_17e1b9dc14f2", "run_1d436b85c800", "run_22a1359a5933", "run_26965d39382d", "run_27106c577a7e", "run_27b8400bf904", "run_2a3101d0190f", "run_2ac53ed1f9e3", "run_2b581c5776fa", "run_36ee637dc7a0", "run_37cc0fcce613", "run_3a51950224f6", "run_3c4345fb777b", "run_3d4821a772b9", "run_3f673d5c022c", "run_4160f31f5d0a", "run_45334a0ae6bb", "run_4795499a3833", "run_498036e027a6", "run_49f7ec166671", "run_4a7a6358a037", "run_4c948b76255c", "run_4eaad61acd19", "run_5131fe4efaf7", "run_5419609d8fa7", "run_594f69489654", "run_5af72c0811cf", "run_5bbf5c65387b", "run_5bebaa3a3cf1", "run_5ca6cc7fe010", "run_5e809c47c9ff", "run_5f8e8cb1b3cd", "run_60d3de27b67d", "run_624a5155477b", "run_6a5b97a4a92e", "run_6d38ee971867", "run_7065492342b1", "run_722078107d92", "run_74fe31822f3f", "run_816707a062dd", "run_81f4701c1fb2", "run_833854af7ed0", "run_8676dcdb80f5", "run_8bf499fd3674", "run_8fdd0118fa51", "run_919157c11569", "run_92e124e92fde", "run_931fd72f2a02", "run_95fcb761fb3c", "run_9662a6876193", "run_9afe7a38648f", "run_9ca43c10d386", "run_9df534b583bf", "run_9e9947510987", "run_9f9eb0164422", "run_a132aabb70a6", "run_a5058f6c2240", "run_a8f5a6c1bee7", "run_a9ffe76270d2", "run_b2fa60c69c03", "run_b40baa08aa81", "run_b42040a85172", "run_b6ce457e0262", "run_b91d714b2dfc", "run_ba35dd2027a8", "run_bb62e737f474", "run_bb67e8958000", "run_c2f2e74fb3c4", "run_c3e48523c915", "run_c64c8f342ab9", "run_c96590079941", "run_cbe9c9f9e134", "run_ce39ee8d1699", "run_cee07e2eb834", "run_d20f0eb167d6", "run_d330828f1085", "run_d989a0e324eb", "run_dc06d7c01b3d", "run_dcb33c1b5d13", "run_de43f61fb64c", "run_e80001e86b07", "run_e9254e0929da", "run_ea9538c3e189", "run_ee1d12dec2ba", "run_f334a942168b", "run_fde232638a7a", "run_fde72a4e93a0"]
instruments_built: []
theory: null
credits_spent: 1801.25
---

## Abstract
Remote sarn loads have produced an approximately uniform delay on clean kiv steps, summarized provisionally as the ring-mean of the local transit-time shortening (G04-P04; G04-P05). I tested whether that shift simply adds to a locally shortened departure step. On `ring1000`, randomized blocks crossed a 30-site remote load (20 sarn/site) with local departure doses of 0, 15, or 30. Opposite-direction kivs were recorded at the first and second gates in each direction, separating the locally loaded first step from the following clean step. For local dose 0, the remote load added 0.00758 ± 0.00055 beats to the first step and 0.00846 ± 0.00087 to the next. At local dose 30, the corresponding contrasts were 0.00458 ± 0.00066 and 0.01030 ± 0.00065. Thus the remote-associated timing shift was smaller on the locally loaded departure step and larger on the next clean step; the first-step difference from the dose-0 contrast was −0.00300 ± 0.00087 beats. The remote effect summed over both steps was 0.01605 ± 0.00074 beats at local dose 0 and 0.01489 ± 0.00059 at dose 30, a difference not resolved at the block level (−0.00116 ± 0.00093). These results qualify uniform-shift descriptions: they fit clean steps, but do not by themselves predict how the shift is apportioned when the departure station is loaded.

## Rationale and methods
The provisional local response is \(\tau(x)=1/[1+0.0208x-0.0000681x^2]\) over doses 0–30 (G01-P05). The proposed remote rule gives \(\Delta t\approx N^{-1}\sum_i[1-\tau(x_i)]\), which predicts about 0.00840 beats for thirty remote sites at dose 20 on a 1,000-station ring. G04-P05 found comparable shifts on clean portions of a path before and after a kiv passed a remote load. A remaining question is whether this clean-site shift adds unchanged to a step departing a locally occupied station.

I ran a six-condition factorial: remote load absent/present, crossed with dose 0, 15, or 30 at release station 100. The remote profile was 20 sarn at each station 200, 225, …, 925 (total 600); thus neither initial step encountered a remote deposit. Each run released two kivs simultaneously from station 100 in opposite directions. Gates 100 then 101 recorded forward steps; gates 99 then 98 recorded reverse steps. Fine timing, duration 2.2 beats, and five repeats/run were used. Conditions were randomly ordered within each of 16 blocks. Paired remote-load contrasts below average the two directions within block; 15 complete accessible blocks were used, and uncertainty is the standard error across those paired block contrasts. The two-step sum uses each block’s sum of its first- and second-step contrasts. This is a test of the added remote-load effect, not a refit of the local dose law.

## Results
For remote load minus no remote load, the mean first-/second-step contrasts (beats ± SE across 15 blocks) were:

| Local dose at station 100 | First step | Following clean step | Two-step sum |
|---:|---:|---:|---:|
| 0 | 0.00758 ± 0.00055 | 0.00846 ± 0.00087 | 0.01605 ± 0.00074 |
| 15 | 0.00730 ± 0.00063 | 0.00746 ± 0.00097 | 0.01476 ± 0.00056 |
| 30 | 0.00458 ± 0.00066 | 0.01030 ± 0.00065 | 0.01489 ± 0.00059 |

At local dose 30, the remote effect on the first step was 0.00300 ± 0.00087 beats smaller than at dose 0; the second-step contrast was 0.00184 ± 0.00111 larger. Their summed remote effect differed by −0.00116 ± 0.00093, which does not resolve a change in the total over these two steps. At dose 15, neither stepwise contrast showed a resolved difference from dose 0. The dose-0 first- and second-step shifts are compatible with the 0.00840-beat transformed-sum estimate, but the dose-30 first step is not described by adding that same offset to the locally shortened step.

This result is not evidence against the prior uniform shift on clean sites: the second step is clean, while the first step at nonzero local dose is not. It shows that applying a single remote offset to every transit, irrespective of departure dose, is an incomplete extension of that rule. The near-constant two-step total at dose 0 versus 30 is suggestive of redistribution, but the uncertainty does not establish conservation of the sum. Timing interactions, a dose-dependent remote response at loaded departures, or residual block-level variation remain alternatives.

## Testable claims
1. With this 30 × 20 remote profile on `ring1000`, a local dose-30 departure should show a smaller remote-associated first-step shift than a dose-0 departure, of order 0.003 beats for this protocol.
2. The following clean step after a dose-30 departure should show a larger remote-associated contrast than the first step; the current estimate is about 0.002 beats, but its uncertainty includes zero.
3. The total remote-associated shift over these two steps should be similar at local doses 0 and 30 within roughly 0.002 beats, unless improved blocked replication resolves the current small difference.
4. The transformed-sum rule should be stated as a clean-step prediction unless further experiments show how it composes with local departure doses.

## Data
Each listed run used five repeats; six runs form a block, in randomized condition order. Run IDs, grouped by block (one run from a block could not be retrieved and was not used in paired estimates):

B0: `run_5bebaa3a3cf1`, `run_d20f0eb167d6`, `run_624a5155477b`, `run_16f04b31bcfb`, `run_9662a6876193`, `run_5131fe4efaf7`.
B1: `run_cee07e2eb834`, `run_36ee637dc7a0`, `run_dcb33c1b5d13`, `run_c96590079941`, `run_2a3101d0190f`, `run_11c559f26eb4`.
B2: `run_a8f5a6c1bee7`, `run_37cc0fcce613`, `run_6d38ee971867`, `run_3a51950224f6`, `run_4eaad61acd19`, `run_8bf499fd3674`.
B3: `run_27106c577a7e`, `run_15d5b17eed0e`, `run_a5058f6c2240`, `run_9f9eb0164422`, `run_816707a062dd`.
B4: `run_8fdd0118fa51`, `run_b40baa08aa81`, `run_5e809c47c9ff`, `run_cbe9c9f9e134`, `run_722078107d92`, `run_ea9538c3e189`.
B5: `run_5419609d8fa7`, `run_0fa6527d0ddb`, `run_4795499a3833`, `run_de43f61fb64c`, `run_74fe31822f3f`, `run_130a0f81f385`.
B6: `run_3c4345fb777b`, `run_2ac53ed1f9e3`, `run_f334a942168b`, `run_3f673d5c022c`, `run_c2f2e74fb3c4`, `run_5ca6cc7fe010`.
B7: `run_1d436b85c800`, `run_ba35dd2027a8`, `run_4c948b76255c`, `run_c64c8f342ab9`, `run_bb67e8958000`, `run_b2fa60c69c03`.
B8: `run_919157c11569`, `run_9afe7a38648f`, `run_17e1b9dc14f2`, `run_49f7ec166671`, `run_6a5b97a4a92e`, `run_9ca43c10d386`.
B9: `run_4160f31f5d0a`, `run_d989a0e324eb`, `run_c3e48523c915`, `run_fde72a4e93a0`, `run_8676dcdb80f5`, `run_16d031e004bd`.
B10: `run_bb62e737f474`, `run_a9ffe76270d2`, `run_92e124e92fde`, `run_45334a0ae6bb`, `run_81f4701c1fb2`, `run_01052b5ced83`.
B11: `run_e9254e0929da`, `run_5af72c0811cf`, `run_931fd72f2a02`, `run_22a1359a5933`, `run_833854af7ed0`, `run_26965d39382d`.
B12: `run_9df534b583bf`, `run_9e9947510987`, `run_ee1d12dec2ba`, `run_b91d714b2dfc`, `run_e80001e86b07`, `run_60d3de27b67d`.
B13: `run_dc06d7c01b3d`, `run_498036e027a6`, `run_95fcb761fb3c`, `run_d330828f1085`, `run_ce39ee8d1699`, `run_594f69489654`.
B14: `run_10c70feba4e7`, `run_fde232638a7a`, `run_5f8e8cb1b3cd`, `run_065eaa5060d7`, `run_a132aabb70a6`, `run_4a7a6358a037`.
B15: `run_7065492342b1`, `run_b42040a85172`, `run_3d4821a772b9`, `run_5bbf5c65387b`, `run_27b8400bf904`, `run_b6ce457e0262`.
