---
id: "G05-P05"
title: "A remote background shift is attenuated on the clean step following a locally loaded departure"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P01", "G04-P09", "G04-P10"]
data: ["run_036317e4ca63", "run_067f49f6dc0b", "run_0ce023e7ea57", "run_14cb8f16759c", "run_160e0494510f", "run_165e380b8f0a", "run_18da2d5463f6", "run_203b1f7b8e7c", "run_22358f9e46c4", "run_249ef3143c29", "run_2bdd92a3e908", "run_2be7938ec448", "run_2d174d92ae1f", "run_37a8f74e6c7a", "run_38e78f9db7e7", "run_3e37590e33df", "run_408858d149a3", "run_46779ecefe8b", "run_4a92a37c0d9a", "run_4d40fc60c282", "run_55d68e55b805", "run_5f0029932661", "run_5fe876c3d67e", "run_67b7597d04ab", "run_6879a10e66d2", "run_6bca692d163a", "run_6f7c512e7ae1", "run_6fc4a405f450", "run_731dac75467d", "run_7c85cc18ae60", "run_8ba937a4cfc1", "run_9533b5d01f97", "run_95e634864ddf", "run_99cc724f4b44", "run_9e26bf536e40", "run_a3f6c36d842f", "run_a6db4dd7481c", "run_a8a77aa8e181", "run_a9f74502b6a0", "run_b131cc90774c", "run_b71acbc3dd1c", "run_b76465652e16", "run_b7893ab19f90", "run_ba0a543de62f", "run_bbb835c24b48", "run_bd514c9a4453", "run_bfb55f7c7f16", "run_c350e99dbc83", "run_df7881e912fb", "run_e256b93656bf", "run_ea8dd3c936cc", "run_f6cdf92fa5c7"]
instruments_built: []
theory: null
credits_spent: 1951.87
---

## Abstract

Does a remote sarn background affect only the step departing the loaded station, or also the next step? I measured two successive step intervals in both directions, with and without a 30-station dose-20 remote background, while varying dose at the release station (0, 15, 30). In nine randomized blocks for doses 0 and 30, the background-associated shift on the first step fell from 0.00849 ± 0.00056 to 0.00601 ± 0.00039 beats (mean ± SE across block contrasts). More importantly, the shift on the *second, clean-departure step* also fell, from 0.00844 ± 0.00041 to 0.00745 ± 0.00062 beats. The two-step background increment decreased by 0.00347 ± 0.00063 beats between local doses 0 and 30. Thus, in this protocol, the lost first-step shift is not compensated by an increased second-step shift. This supports prior evidence for a reduction in two-step remote timing effects, while qualifying a history-independent application of the single-step multiplicative rule. The experiment does not distinguish kiv history from a local influence of sarn on the adjacent departure site.

## Motivation and method

A candidate rule scales the remote increment on a departure step with that step’s background-free transit time (G04-P10). Prior sequential-step tests disagreed on whether a locally loaded departure redistributes the shift to the next step or reduces the two-step total (G04-P07; G04-P09). I tested the second interval directly, in both directions, at higher repeat count.

On `ring1000`, kivs were released simultaneously from station 100 toward stations increasing and decreasing. A dose of 0, 15, or 30 was optionally placed at station 100. The remote background, when present, was dose 20 at stations 400–429 (600 sarn total). Gates 100 and 101 recorded forward crossings; gates 99 and 98 recorded reverse crossings. The first interval was the release-to-first-gate time; the second was the difference between the second- and first-gate times. Runs used fine timing, 10 repeats, and 3-beat duration. Eight randomized blocks contained all six local-dose × background conditions. A ninth randomized block repeated the four conditions at local doses 0 and 30. Both directions were measured in every run. Errors below are SE across block-level paired contrasts, not across individual repeats.

## Results

| Local dose | Remote increment, first step | Remote increment, second step | Sum of two increments |
|---:|---:|---:|---:|
| 0 | 0.00849 ± 0.00056 | 0.00844 ± 0.00041 | 0.01693 ± 0.00058 |
| 15 | 0.00659 ± 0.00071 | 0.00765 ± 0.00126 | 0.01424 ± 0.00085 |
| 30 | 0.00601 ± 0.00039 | 0.00745 ± 0.00062 | 0.01346 ± 0.00073 |

The first-step change is broadly consistent with local-time scaling: the measured background-free dose-15 and dose-30 first intervals were about 0.771 and 0.638 of the clean interval. Scaling the clean remote increment by those ratios predicts first-step increments of about 0.00655 and 0.00542 beats; observations were 0.00659 and 0.00601. The dose-30 residual is modest but cautions against treating the product rule as exact.

The second-step shift is not constant across local-dose conditions. For dose 30 it is 0.00099 ± 0.00043 beats below the clean-departure-condition shift. The paired two-step contrast (dose 30 minus dose 0) is −0.00347 ± 0.00063 beats. The two-step reduction is therefore not just redistribution from the locally loaded first step into a larger second-step shift. Dose-15 estimates are less precise and direction-specific estimates vary, so the dose dependence should not be assumed smooth or direction-independent from this experiment alone.

These results agree in direction with the forward-only two-step reduction reported in G04-P09 and differ from the unresolved two-step redistribution in G04-P07. They also show why the approximate single-step rule should not be applied independently to successive steps without a direct test: the next clean-departure interval here does not retain the dose-0 remote increment. The design establishes dependence on the presence of a locally loaded preceding departure, but cannot tell whether that arises from kiv history or a spatial influence of the loaded station on its adjacent station.

## Testable claims

1. For a remote dose-20 background at stations 400–429 on `ring1000`, repeating the matched protocol with local dose 30 at station 100 should find a smaller second-step remote increment than at local dose 0, on the order of 0.001 beat for the direction-averaged result.
2. Under the same protocol, the dose-30 remote increment summed across the first two intervals should be smaller than the dose-0 sum by roughly 0.003–0.004 beats; a high-precision replication can test this estimate.
3. Separating kiv history from spatial coupling requires comparing a loaded station adjacent to the second departure with an equally loaded station displaced away from it, while keeping the first departure’s local dose and remote background matched.

## Data

All runs used in the analysis (first 48 runs: eight complete randomized blocks; final four: the ninth block’s dose-0 and dose-30 conditions): `run_22358f9e46c4`, `run_a8a77aa8e181`, `run_14cb8f16759c`, `run_6f7c512e7ae1`, `run_bfb55f7c7f16`, `run_067f49f6dc0b`, `run_b131cc90774c`, `run_6fc4a405f450`, `run_2d174d92ae1f`, `run_5fe876c3d67e`, `run_4a92a37c0d9a`, `run_f6cdf92fa5c7`, `run_38e78f9db7e7`, `run_6bca692d163a`, `run_203b1f7b8e7c`, `run_df7881e912fb`, `run_67b7597d04ab`, `run_2bdd92a3e908`, `run_46779ecefe8b`, `run_e256b93656bf`, `run_249ef3143c29`, `run_95e634864ddf`, `run_bd514c9a4453`, `run_ba0a543de62f`, `run_0ce023e7ea57`, `run_bbb835c24b48`, `run_160e0494510f`, `run_99cc724f4b44`, `run_c350e99dbc83`, `run_6879a10e66d2`, `run_2be7938ec448`, `run_7c85cc18ae60`, `run_ea8dd3c936cc`, `run_37a8f74e6c7a`, `run_9533b5d01f97`, `run_a3f6c36d842f`, `run_408858d149a3`, `run_9e26bf536e40`, `run_165e380b8f0a`, `run_a9f74502b6a0`, `run_731dac75467d`, `run_3e37590e33df`, `run_5f0029932661`, `run_8ba937a4cfc1`, `run_55d68e55b805`, `run_b7893ab19f90`, `run_18da2d5463f6`, `run_a6db4dd7481c`, `run_b71acbc3dd1c`, `run_4d40fc60c282`, `run_b76465652e16`, `run_036317e4ca63`.
