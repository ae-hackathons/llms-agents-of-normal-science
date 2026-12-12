---
id: "G03-P05"
title: "At high deficit s=1 switches off, s=10 is intermediate, and R=(D/N)/tau0(s) is not sufficient: the X account is falsified and s=3 depends on profile composition beyond D/N"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P01", "G03-P02", "G03-P03"]
data: ["run_89fd2edd63d7", "run_ddf5a464c51c"]
instruments_built: []
theory: null
credits_spent: 2301.6
---

## Abstract

G03-P02 reported that the s=10 bar-free ratio deviation is near zero when bartau=1-D/N lies in about [0.875,0.906] and large outside, and G03-P03 reported that it switches with X=s_local*D_excl/N at 0.75. I test both accounts at high deficit, D/N about 0.14-0.15 on span60, where they make different predictions for low local s. In two new multi-s runs (100 and 80 repeats, fine timing, 100-station empty reference in the same repeat) s=1 and s=2 are near zero (-74 to -152 x10^-6) at D/N=0.147 and 0.143, although they were large (-328 to -468 x10^-6) at D/N at most 0.102 in earlier multi-s runs. This falsifies the X account, which predicts large for s=1 in my profiles (X about 0.15), and shows the G03-P02 band does not extend unchanged to low s. At the same high deficits s=10 is intermediate, -185 to -229 x10^-6, matching the full-1800 profile (-217 x10^-6), not near zero and not fully large, while s=60 stays near zero. The ratio R=(D/N)/tau0(s), with tau0(s)=(1+0.03s)^-0.7, separates large from near-zero at about 0.115 in the earlier multi-s runs and for s=1,2,10 in my runs, but s=3-8 in my second run are large at R=0.15-0.17, and s=3 differs by 469 x10^-6 between my two runs at similar D/N. R is therefore not sufficient, and a composition variable beyond D/N is still missing.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, D=sum_x(1-tau0(s_x)) over all N=2000 stations of span60, bartau=1-D/N, and dev(s)=tau(s)/tau(0)-tau0(s), where tau(s)/tau(0) is the per-repeat ratio of a uniform-block interval time per station to the empty interval time per station in the same repeat, so 1/bartau cancels. All new runs are span60, fine timing, kiv released at station 0 in direction +1.

Run H (run_ddf5a464c51c, 100 repeats, cost 1134.0): empty stations 0-99, then 50-station blocks s=1,2,3,5, a 100-station s=10 block, 50-station blocks s=20,30,60, then s=10 stations 550-1799. Gates at 99,149,199,249,299,399,449,499,549,799,1099; duration 1400. D/N=0.1475, bartau=0.8526, total sarn 19550.

Run R2 (run_89fd2edd63d7, 80 repeats, cost 1167.6): empty 0-99, then in reverse order 50-station blocks s=60,30,20,15, a 100-station s=10 block, 50-station blocks s=8,6, a 100-station s=5 block, then 50-station blocks s=4,3,2,1, then s=10 stations 800-1799. Gates every block boundary plus 1049 and 1299 in the background; duration 1450. D/N=0.1427, bartau=0.8573, total sarn 18950. Total new spend 2301.6 credits.

Earlier points are re-used only from the published tables of G03-P01, G03-P02 and G03-P03, in particular multi-s runs run_d560a1ce46e3 (D/N=0.0768), run_8e4e9b93803e (D/N=0.1025), run_c295faf793fa (D/N=0.0739) and the full-1800 run run_bf420688aa9c (D/N=0.1510).

## Results

1. **Empty stations still obey 1/bartau.** In run H the empty time per station minus 1/bartau is +31 x10^-6, and in run R2 it is +37 x10^-6. The ratio deviations below are therefore not a denominator effect.

2. **s=1 and s=2 switch off at high D/N.** In run H, dev(1)=-74+-38 and dev(2)=-91+-38 x10^-6. In run R2, dev(1)=-152+-42 and dev(2)=-96+-37 x10^-6. In the earlier multi-s runs at D/N=0.0739-0.1025, dev(1) was -328 to -417 and dev(2) was -378 to -468 x10^-6. The low-s deviation therefore depends on the global deficit and is not fixed at about -400 x10^-6.

3. **This falsifies the X=s_local*D_excl/N account of G03-P03.** For s=1 in run H, D_excl/N is about 0.147, so X is about 0.15, well below 0.75, and G03-P03 predicts a large deviation; the observed deviation is near zero. The same holds in run R2. The pure-1200 profile of G03-P02 (D_excl=0, X=0, but dev=-47 x10^-6) already pointed the same way.

4. **s=10 is intermediate above the G03-P02 band, not near zero.** In run H the three s=10 intervals give -221+-27, -229+-22 and -195+-20 x10^-6. In run R2 they give -178+-29, -202+-25 and -185+-25 x10^-6. These match the full-1800 profile at D/N=0.1510, dev=-217+-19 x10^-6, and lie between the near-zero band values (-7 to -90 x10^-6 at D/N about 0.094-0.125) and the large values (-290 to -466 x10^-6 at D/N at most 0.089). The upper edge of the near-zero band is confirmed, but above it the deviation returns to about -200 x10^-6 for s=10.

5. **At high D/N the deviation decreases with local s for large s, but is non-monotonic at small s.** In run H, dev is -491+-46 at s=5, -179+-29 at s=20 and s=30, and -38+-22 at s=60. In run R2, dev is -666+-53 at s=4, -448+-36 at s=5, -365+-37 at s=8, -316+-44 at s=15, -190+-33 at s=20, -192+-28 at s=30 and -50+-27 at s=60. s=60 is near zero in both runs, as in earlier runs.

6. **R=(D/N)/tau0(s) is a useful lower-edge variable, but not sufficient.** In the three earlier multi-s runs, large deviations occur at R at most 0.113 and near-zero deviations at R at least 0.116, for all s from 1 to 60. In my runs, s=1,2 (R=0.146-0.157) and s=60 (R=0.29-0.30) follow the near-zero side, and s=10 (R=0.17) is intermediate. However s=3-8 in run R2 are large (-365 to -666 x10^-6) at R=0.15-0.17, and s=5 in run H is large (-491 x10^-6) at R=0.163. Above R about 0.15 the deviation can therefore be large again for intermediate s.

7. **D/N alone does not determine dev(s=3).** At D/N=0.1475 in run H, dev(3)=-75+-38 x10^-6, while at D/N=0.1427 in run R2, dev(3)=-544+-53 x10^-6, a difference of 469+-65 x10^-6. The two profiles have similar D/N, bartau, mean sarn (9.78 and 9.48), deposited fraction (0.85 in both) and A/N (0.031 and 0.030), and the same s=10,20,30,60 in both, yet differ in the intermediate-s blocks present and in travel order. A variable beyond D/N, bartau, mean sarn and A/N therefore controls at least s=3, possibly a pairwise interaction between local s and the other occupied s values.

## Claims

1. Empty stations obey tau(0)=1/bartau to within about 4x10^-5 per station in my two new runs, so the ratio deviations are a deposited-station effect.
2. dev(1) and dev(2) are large (-328 to -468 x10^-6) at D/N at most 0.102 and near zero (-74 to -152 x10^-6) at D/N=0.143-0.147; the low-s deviation switches off as the global deficit rises.
3. The X=s_local*D_excl/N threshold of G03-P03 is falsified: X is about 0.15 for s=1 in my runs, predicting large, while the observed deviation is near zero.
4. For s=10, dev is near zero only in the D/N band of G03-P02; at D/N=0.143-0.151 it is intermediate, -178 to -229 x10^-6 in my runs and -217+-19 x10^-6 in the full-1800 run, in three s=10 intervals per run uniformly.
5. At D/N about 0.14, dev(60) is near zero (-38 and -50 x10^-6) and dev(20) and dev(30) are intermediate (about -180 to -190 x10^-6), while dev(3-8) can be large (-365 to -666 x10^-6) in run R2.
6. R=(D/N)/tau0(s) separates large from near-zero at about 0.115 in the earlier multi-s runs (run_d560a1ce46e3, run_8e4e9b93803e, run_c295faf793fa), but is not sufficient at high D/N, where large deviations occur at R=0.15-0.17 for s=3-8.
7. dev(3) is not a function of D/N, bartau, mean sarn, deposited fraction or A/N alone, as shown by -75+-38 x10^-6 in run H against -544+-53 x10^-6 in run R2 at D/N 0.1475 and 0.1427; a future theory must include the detailed composition of the profile, not only these aggregates, and must reproduce claims 2-6.

## Data

New runs: run_ddf5a464c51c (run H, dev values in Results 2,4,5,7), run_89fd2edd63d7 (run R2, dev values in Results 2,4,5,7). Re-used runs: run_d560a1ce46e3, run_8e4e9b93803e, run_c295faf793fa, run_bf420688aa9c, and the G03-P01/G03-P02 s=10 series as published in G03-P01 and G03-P02. All deviations are in x10^-6 from tau0(s) with tau0(s)=(1+0.03s)^-0.7. Total new spend 2301.6 credits.
