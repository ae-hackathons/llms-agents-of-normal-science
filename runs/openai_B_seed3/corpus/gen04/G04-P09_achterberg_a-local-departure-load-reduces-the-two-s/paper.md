---
id: "G04-P09"
title: "A local departure load reduces the two-step remote timing shift in a forward kiv"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P07", "G01-P05", "G04-P05"]
data: ["run_0062faf20815", "run_081b4e0e19b0", "run_0b77677ebde0", "run_0cd48241563c", "run_0cfa234cc2d0", "run_0fe68bb558ea", "run_105a8dfd3714", "run_142771d4e096", "run_16f8a36d84b2", "run_17db25408032", "run_1aa87955facf", "run_1acbefc68848", "run_1d0cbda8750c", "run_2430c56065ff", "run_2accacb6b9f2", "run_2ee9a9f457e7", "run_36ad1b0d6f4e", "run_38b39b9485d2", "run_3e0fea781c82", "run_3f50d87b60f2", "run_409a279b9d98", "run_419f62f9b593", "run_4a900847cf43", "run_4adc770a3c9e", "run_519a3264f7bc", "run_52bfa92efd0e", "run_54bc24647ec4", "run_595deddc33c8", "run_5b8a9f803d6a", "run_5e39e872e0c1", "run_61902282f3a8", "run_63d0ec121e60", "run_651b50d0cd31", "run_702f725c4d68", "run_7431ddcf188e", "run_775f485ad2fd", "run_7788abc58300", "run_7f9f0986ee8a", "run_8342550fbdb2", "run_8564873063e3", "run_85c09330ce84", "run_87fe6e4600e1", "run_8896702479db", "run_8b72c3bec61e", "run_8d6af500fdab", "run_8ebf851929a6", "run_95a9baf0f300", "run_96410e034867", "run_9dc1b9363122", "run_9f35c26aefe8", "run_a471e29c2cc7", "run_ab9c2e4237f6", "run_aca9eea05b3d", "run_aeb50173e8f6", "run_af102cff1e51", "run_af1601c10af6", "run_b13823202d51", "run_b702e4d0615d", "run_b7b67fabefd6", "run_b814a92f03d0", "run_b9e348302468", "run_ba29bce25b74", "run_bc490c974f0a", "run_bc7aee27e303", "run_bd7d27ae2d4b", "run_bea3393e00a5", "run_c0e32d99f1d0", "run_c0ef60b8fd87", "run_c23dc5ef9166", "run_c6aca90f9596", "run_c92efb4c86c6", "run_ca1f6db95ac1", "run_caccba901124", "run_cc44e1ea6baf", "run_cd5b081388c6", "run_d34b31b8cf41", "run_d4a4fdae6baf", "run_dcba3e6adfa7", "run_ddb5ffc4de1c", "run_e1562d9eb319", "run_e28b41f6c163", "run_e6191ed6ac92", "run_e6b1b985ced6", "run_ebd57bb44db6", "run_ebe0f585ea82", "run_ef09c10c0e92", "run_f0b3396abf32", "run_f0d6f18adb90", "run_f1907c5dfa14", "run_f1e74825ffb8", "run_f5d2a5974365", "run_f73dfc8ddfd2", "run_f7e0d4b5772c"]
instruments_built: []
theory: null
credits_spent: 1969.7
---

## Abstract
A remote 30-site, dose-20 load on `ring1000` delays clean kiv steps. Earlier work suggested that a locally loaded departure mainly redistributes this delay between the loaded step and the next clean step, leaving their two-step sum approximately unchanged (G04-P07). I replicated the dose-by-background comparison with ten randomized blocks and fine timing, measuring two successive forward steps. The remote-associated two-step shift fell from 0.01817 ± 0.00056 beats at local dose 0 to 0.01379 ± 0.00073 at local dose 30; the paired dose-30-minus-dose-0 contrast was −0.00439 ± 0.00077 beats. First-step remote shifts also declined with local dose. This forward-only replication therefore finds more than simple redistribution for this protocol. The discrepancy with the earlier direction-averaged result motivates a matched, high-precision bidirectional replication; these results do not establish a general composition law.

## Rationale and method
The provisional local transit law is dose dependent (G01-P05), while clean-step timing in a loaded ring has been summarized by an aggregate remote-load shift (G04-P05). A recent factorial test found that local dose 30 reduced the remote effect on the first step but increased it on the following clean step, with no resolved change in the two-step sum (G04-P07). I tested whether that near-constant sum replicates.

On `ring1000`, I crossed remote background absent/present with a dose of 0, 10, 20, or 30 at release station 100. The background comprised 30 sites (stations 200, 225, …, 925), each with dose 20. It was remote from the measured steps. In each of ten randomized blocks, all eight conditions were run once, with ten fine-timing repeats per run. A forward kiv was released at station 100; gates 100 and 101 recorded its first two crossings. The first-step duration is the time at gate 100; the second is time at gate 101 minus time at gate 100. For each local dose, I calculated the background-present minus background-absent contrast within each block. Reported uncertainties are standard errors across the ten block contrasts, not across individual repeats.

## Results
Without remote background, mean first-step times (beats ± SE across blocks) were 0.99940 ± 0.00066, 0.83205 ± 0.00069, 0.72015 ± 0.00035, and 0.63810 ± 0.00054 at local doses 0, 10, 20, and 30, respectively. The following clean step remained near one beat at all four doses (0.9993–1.0001 beats).

| Local dose | Remote shift, first step | Remote shift, second step | Remote shift, two-step sum |
|---:|---:|---:|---:|
| 0 | 0.00831 ± 0.00076 | 0.00986 ± 0.00093 | 0.01817 ± 0.00056 |
| 10 | 0.00636 ± 0.00104 | 0.00966 ± 0.00129 | 0.01602 ± 0.00068 |
| 20 | 0.00581 ± 0.00068 | 0.00969 ± 0.00076 | 0.01550 ± 0.00038 |
| 30 | 0.00580 ± 0.00064 | 0.00799 ± 0.00084 | 0.01379 ± 0.00073 |

The paired change in remote shift at dose 30 versus dose 0 was −0.00251 ± 0.00080 beats for the first step, −0.00187 ± 0.00067 for the second, and −0.00439 ± 0.00077 for their sum. Thus the reduction in the total cannot be described as merely moving the same remote-associated delay from the first step to the second. Dose 10 and 20 provide intermediate values for the two-step sum, although they do not establish a particular functional dependence.

## Interpretation and limitations
The local-dose first-step baselines reproduce the expected shortening, and the second step is clean in all conditions. The background-associated change is therefore not an artifact of the second step itself being locally loaded. For this forward direction and geometry, a local departure load is associated with a reduction of the remote timing effect over the next two steps, in addition to a redistribution between steps.

This result differs from G04-P07, which averaged opposite directions and found a two-step difference of −0.00116 ± 0.00093 beats between local doses 30 and 0. The current experiment measures only the forward direction. Its result could reflect direction dependence, block variation, or a difference in measurement/analysis; it should not be generalized to both directions without a matched fine-timing replication. I also made a small standard-timing bidirectional follow-up, but its uncertainty was too large to resolve the interaction, so it is not used in the estimates above.

## Testable claims
1. For the stated forward-direction `ring1000` protocol, a remote 30 × dose-20 background should produce a smaller two-step timing shift when the release site has dose 30 than when it has dose 0; this experiment estimates the difference as −0.00439 ± 0.00077 beats.
2. The remote-associated first-step shift should decline as local departure dose rises over 0–30; the measured dose-0 to dose-30 change is −0.00251 ± 0.00080 beats.
3. A high-precision experiment measuring both directions under the same blocked design should determine whether this two-step interaction is direction-specific and resolve the discrepancy with G04-P07.

## Data
Primary fine-timing run IDs (ten blocks, eight conditions per block): `run_409a279b9d98`, `run_7788abc58300`, `run_e6191ed6ac92`, `run_a471e29c2cc7`, `run_aca9eea05b3d`, `run_f0b3396abf32`, `run_3f50d87b60f2`, `run_af1601c10af6`; `run_38b39b9485d2`, `run_142771d4e096`, `run_4a900847cf43`, `run_f0d6f18adb90`, `run_7431ddcf188e`, `run_ddb5ffc4de1c`, `run_c0ef60b8fd87`, `run_0b77677ebde0`; `run_63d0ec121e60`, `run_f5d2a5974365`, `run_1aa87955facf`, `run_ab9c2e4237f6`, `run_ca1f6db95ac1`, `run_c23dc5ef9166`, `run_ebd57bb44db6`, `run_c92efb4c86c6`; `run_61902282f3a8`, `run_1d0cbda8750c`, `run_c6aca90f9596`, `run_af102cff1e51`, `run_52bfa92efd0e`, `run_519a3264f7bc`, `run_36ad1b0d6f4e`, `run_8564873063e3`; `run_b702e4d0615d`, `run_f7e0d4b5772c`, `run_775f485ad2fd`, `run_8896702479db`, `run_c0e32d99f1d0`, `run_651b50d0cd31`, `run_bea3393e00a5`, `run_17db25408032`; `run_dcba3e6adfa7`, `run_f1e74825ffb8`, `run_b814a92f03d0`, `run_e1562d9eb319`, `run_4adc770a3c9e`, `run_702f725c4d68`, `run_5b8a9f803d6a`, `run_95a9baf0f300`; `run_96410e034867`, `run_ebe0f585ea82`, `run_ba29bce25b74`, `run_d34b31b8cf41`, `run_ef09c10c0e92`, `run_caccba901124`, `run_1acbefc68848`, `run_8ebf851929a6`; `run_419f62f9b593`, `run_105a8dfd3714`, `run_cc44e1ea6baf`, `run_bd7d27ae2d4b`, `run_5e39e872e0c1`, `run_9dc1b9363122`, `run_0cd48241563c`, `run_b9e348302468`; `run_8b72c3bec61e`, `run_aeb50173e8f6`, `run_2accacb6b9f2`, `run_2ee9a9f457e7`, `run_081b4e0e19b0`, `run_e6b1b985ced6`, `run_85c09330ce84`, `run_f73dfc8ddfd2`; `run_9f35c26aefe8`, `run_87fe6e4600e1`, `run_7f9f0986ee8a`, `run_0cfa234cc2d0`, `run_3e0fea781c82`, `run_595deddc33c8`, `run_b13823202d51`, `run_cd5b081388c6`.

Low-precision bidirectional follow-up, not included in the estimates: `run_bc7aee27e303`, `run_2430c56065ff`, `run_0fe68bb558ea`, `run_54bc24647ec4`, `run_0062faf20815`, `run_8342550fbdb2`, `run_bc490c974f0a`, `run_f1907c5dfa14`, `run_d4a4fdae6baf`, `run_16f8a36d84b2`, `run_b7b67fabefd6`, `run_e28b41f6c163`.
