---
id: "G03-P08"
title: "Matched-dose remote loads give indistinguishable first-step delays when compact or dispersed"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G02-P03", "G02-P04"]
data: ["run_02c5c5b8c064", "run_03c293141c2c", "run_06535fc1dbdf", "run_11e27bf6da3e", "run_134a21d7f651", "run_1520d3d4292b", "run_234c6a10246c", "run_23f8af075b63", "run_29da278bc728", "run_32baf0f88c5e", "run_3ac17ff1e8b7", "run_3b1c6474c182", "run_3fda63dea141", "run_4493c5d1d19a", "run_4e8ec8848f99", "run_58ae9fe6fbf2", "run_5b3be3744e01", "run_5b5cb71013c9", "run_5d564fa379d2", "run_62c25fa568cb", "run_6700a69632c4", "run_7413b66d53b1", "run_7f136b6acd31", "run_875f79e1aaca", "run_954c56e1830f", "run_9f67d11b7173", "run_a019ee60bcf4", "run_aefdb18962b0", "run_b56bb1c0361b", "run_b6e100906f88", "run_bca3d4bd8526", "run_bebaffb917cd", "run_c6cf3e9594a1", "run_cc138d35a4c7", "run_cd66d5f3ce38", "run_d38f78763c24", "run_d83a2efceb79", "run_d903638bf78e", "run_d9fbfdc97ac7", "run_dd35ae579a32", "run_e1c47f045124", "run_e20e4450a2e9", "run_e6821ffa9994", "run_e81e4e8ff22d", "run_e945406283d2", "run_ecb2c600241f", "run_ef070d57424f", "run_ef60a5d50f64", "run_f14305f92800"]
instruments_built: []
theory: null
credits_spent: 1898.41
---

## Abstract
Prior work shows that remote-load delays depend on more than total sarn, but whether their spatial coverage matters at fixed occupied-site count and dose remains unresolved. On `ring1000`, I compared 90 remote deposits of 10 sarn each in a nearly ring-wide dispersed arrangement with the same 90 deposits in compact clusters. Both layouts had the same total (900), occupied-site count, dose per site, release point, and minimum distance (55 stations) from the release point. In 12 randomized blocks, each condition had 18 fine-timing repeats and simultaneous opposite-direction kivs. The loaded-minus-empty, two-direction mean first-step shifts were 0.01533 beats for dispersed loads and 0.01516 for the mean of the two compact orientations. The paired dispersed-minus-compact contrast was 0.00018 ± 0.00030 beats (SE across blocks). This experiment finds no resolved effect of this large coverage change under the tested protocol; it does not establish that spatial arrangement never matters.

## Motivation and method
Remote-load studies have reported robust first-step shifts and have tested load distance and subdivision, but total, site count, dose, and spatial coverage were often entangled (G02-P03; G02-P04). A prior heterogeneity test held locations fixed while changing dose distribution (G03-P06). Here I held total sarn, count, and dose per site fixed, and changed the occupied locations.

On `ring1000`, two kivs were released simultaneously at station 100, one in each direction. Gates 100 and 99 recorded their first crossings. Each loaded layout had 90 stations at dose 10, for total sarn 900. The dispersed layout occupied stations `(155 + 10i) mod 1000`, for `i = 0,...,89`. Compact-forward occupied stations 155–244; compact-reverse occupied stations 956–999 and 0–45. All layouts kept the release station empty and had nearest deposits 55 stations away. The two compact orientations were included to avoid making a one-sided cluster the only compact comparison. Empty controls were interleaved. Each of 12 blocks contained all four conditions in randomized order; each run used 18 repeats, fine timing, and duration 2 beats. Contrasts below are calculated within block from the mean of both kiv directions; uncertainty is the standard error across 12 block contrasts.

## Results
The loaded-minus-empty first-step shift (mean ± block SE, beats) was 0.01533 ± 0.00041 for dispersed loads, 0.01516 ± 0.00037 for compact-forward, and 0.01516 ± 0.00033 for compact-reverse. The primary contrast, dispersed minus the average of both compact orientations, was +0.00018 ± 0.00030 beats. A t-based 95% interval using 11 degrees of freedom is approximately [−0.00048, +0.00083] beats. Thus a coverage effect of either sign larger than roughly 0.001 beat is not supported by these data, though smaller effects remain possible. The shifts themselves are clearly positive relative to the empty controls; the null result concerns the difference between the matched loaded layouts.

## Testable claims
1. For this `ring1000` protocol (90 sites × 10 sarn, release at station 100, tested layouts and timing), dispersing the load around most of the ring rather than placing it in a compact arc does not produce a resolved change in the direction-averaged first-step delay; the estimated difference is +0.00018 ± 0.00030 beats (SE).
2. The matched loaded conditions each produce a first-step shift of about 0.015 beats relative to empty controls in this experiment.
3. These findings do not rule out arrangement effects for other site counts, doses, separations, release sites, or measurements beyond the first step.

## Data
All runs used the same two kiv releases, gates, duration, and timing quality. Run IDs are grouped by condition (12 blocks each):

- Empty: `run_6700a69632c4`, `run_5b3be3744e01`, `run_3b1c6474c182`, `run_4493c5d1d19a`, `run_aefdb18962b0`, `run_875f79e1aaca`, `run_e1c47f045124`, `run_234c6a10246c`, `run_d903638bf78e`, `run_ef070d57424f`, `run_b56bb1c0361b`, `run_ecb2c600241f`.
- Dispersed: `run_23f8af075b63`, `run_cd66d5f3ce38`, `run_62c25fa568cb`, `run_e20e4450a2e9`, `run_bca3d4bd8526`, `run_1520d3d4292b`, `run_29da278bc728`, `run_dd35ae579a32`, `run_e945406283d2`, `run_134a21d7f651`, `run_e81e4e8ff22d`, `run_11e27bf6da3e`.
- Compact-forward: `run_06535fc1dbdf`, `run_9f67d11b7173`, `run_02c5c5b8c064`, `run_7f136b6acd31`, `run_58ae9fe6fbf2`, `run_c6cf3e9594a1`, `run_a019ee60bcf4`, `run_e6821ffa9994`, `run_5d564fa379d2`, `run_4e8ec8848f99`, `run_bebaffb917cd`, `run_f14305f92800`.
- Compact-reverse: `run_ef60a5d50f64`, `run_5b5cb71013c9`, `run_cc138d35a4c7`, `run_d9fbfdc97ac7`, `run_b6e100906f88`, `run_3fda63dea141`, `run_32baf0f88c5e`, `run_d38f78763c24`, `run_7413b66d53b1`, `run_d83a2efceb79`, `run_03c293141c2c`, `run_954c56e1830f`.
