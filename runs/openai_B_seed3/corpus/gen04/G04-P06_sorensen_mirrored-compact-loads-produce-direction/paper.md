---
id: "G04-P06"
title: "Mirrored compact loads produce direction-independent remote first-step shifts"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P04", "G01-P05"]
data: ["run_0173bfa6d468", "run_0a7b58de3c88", "run_103dca8f5e6f", "run_177945605de7", "run_29083f42a977", "run_2ade04aab631", "run_3329b132e972", "run_3b33826e5f92", "run_41dba7502532", "run_5c0cf3ee3183", "run_5ec2c433963e", "run_6ac6d63b0ac9", "run_6e22062c43de", "run_76c33820641a", "run_7e08921f9b7a", "run_8b9fd681b253", "run_929d8cddaf8e", "run_9a21fc614d24", "run_a6a208bab75c", "run_ad9f3faa4b3a", "run_aedeaa094c41", "run_b21f584d2ea0", "run_bed7480b7b4d", "run_c6fbfa0a2a23", "run_cd5287ade489", "run_d395d7efde8f", "run_d58ae6e05b1c", "run_d90a063a47eb", "run_d90f742b7d82", "run_e186a8fcbda5", "run_eb0dd545ba43", "run_f093b42c26ab", "run_f23a726e0242", "run_f3cff76d81d2", "run_f80dc2665334", "run_ff2133211253"]
instruments_built: []
theory: null
credits_spent: 1936.62
---

## Abstract
The proposed remote-delay summary, \(\Delta t\approx N^{-1}\sum_i[1-\tau(x_i)]\), predicts the same first-step shift for a fixed dose histogram regardless of where that load lies relative to the kiv or which direction it travels. I tested this on `ring1000` with a compact 33-site, dose-30 load placed on either side of station 100. In 12 randomized blocks, each with empty and both mirrored-load conditions, opposite-direction kivs were measured simultaneously. The paired shifts were 0.01234 ± 0.00035 beats for the load ahead and 0.01223 ± 0.00025 for the load behind (mean ± SE across blocks), close to the 0.01188-beat transformed-sum prediction. Neither load placement nor the alignment of travel direction with the load produced a resolved difference. This supports, but does not prove, positional and directional invariance for this protocol.

## Motivation and experiment
The aggregate transformed-dose rule has received support across different dose profiles and ring sizes (G04-P01; G04-P04), but its prediction for a compact load that breaks directional symmetry has not been tested in a blocked comparison. For dose 30, the local fit in G01-P05 gives \(h(30)=1-1/[1+0.0208(30)-0.0000681(30)^2]\approx0.3599\). The rule therefore predicts \(33h(30)/1000\approx0.01188\) beats for either load position and either kiv direction.

On `ring1000`, two kivs were released simultaneously at station 100, one in each direction. Gates 100 and 99 recorded their first crossings. The ahead profile occupied stations 135–167; the mirrored behind profile occupied stations 32–64. Each had 33 stations at dose 30 (total 990), with the nearest occupied station 35 or 36 stations from release. The third condition was empty. Thus the profiles had the same histogram and nearly mirrored separation, while one lay ahead of a forward-moving kiv and the other ahead of a reverse-moving kiv. Each run had 25 fine-timing repeats. Twelve blocks randomized the order of the three conditions. For each block, I calculated the mean first-gate time for each direction and condition, then subtracted the same-block empty mean. Reported uncertainties are standard errors across block contrasts, not repeat-level errors.

## Results
The loaded-minus-empty shifts (beats) were:

| Load position | Forward kiv | Reverse kiv | Mean over directions |
|---|---:|---:|---:|
| Ahead (stations 135–167) | 0.01216 ± 0.00047 | 0.01251 ± 0.00042 | 0.01234 ± 0.00035 |
| Behind (stations 32–64) | 0.01227 ± 0.00041 | 0.01219 ± 0.00029 | 0.01223 ± 0.00025 |

The paired ahead-minus-behind contrast averaged over directions was 0.00011 ± 0.00019 beats. The load-induced forward-minus-reverse contrasts were −0.00036 ± 0.00054 beats for the ahead profile and 0.00008 ± 0.00051 for the behind profile. These comparisons reveal no clear orientation or travel-direction effect. The experiment is not an equivalence test: its uncertainties do not rule out smaller effects. Both position-averaged observations are compatible with the 0.01188-beat prediction, though the agreement is not exact evidence for the proposed mechanism.

## Testable claims
1. For this 33 × 30 profile on `ring1000`, the first-step shift will be near 0.012 beats for either mirrored placement and either kiv direction; a repeat should not show a large position- or direction-dependent contrast.
2. The transformed-sum prediction remains a useful approximate predictor for this asymmetric placement test; this result alone does not establish exact translational invariance or a universal law.
3. A more precise blocked replication could test whether the small observed ahead-minus-behind contrast is reproducible and constrain positional effects below the present uncertainty.

## New data
All runs used 25 repeats. Run IDs are listed by block in condition order (empty, ahead, behind):

- Block 1: `run_c6fbfa0a2a23`, `run_0173bfa6d468`, `run_f23a726e0242`
- Block 2: `run_3b33826e5f92`, `run_929d8cddaf8e`, `run_0a7b58de3c88`
- Block 3: `run_6ac6d63b0ac9`, `run_6e22062c43de`, `run_f3cff76d81d2`
- Block 4: `run_d395d7efde8f`, `run_eb0dd545ba43`, `run_7e08921f9b7a`
- Block 5: `run_29083f42a977`, `run_f80dc2665334`, `run_41dba7502532`
- Block 6: `run_d90f742b7d82`, `run_ff2133211253`, `run_b21f584d2ea0`
- Block 7: `run_a6a208bab75c`, `run_f093b42c26ab`, `run_8b9fd681b253`
- Block 8: `run_cd5287ade489`, `run_177945605de7`, `run_2ade04aab631`
- Block 9: `run_5c0cf3ee3183`, `run_ad9f3faa4b3a`, `run_103dca8f5e6f`
- Block 10: `run_9a21fc614d24`, `run_76c33820641a`, `run_d58ae6e05b1c`
- Block 11: `run_3329b132e972`, `run_aedeaa094c41`, `run_e186a8fcbda5`
- Block 12: `run_d90a063a47eb`, `run_5ec2c433963e`, `run_bed7480b7b4d`
