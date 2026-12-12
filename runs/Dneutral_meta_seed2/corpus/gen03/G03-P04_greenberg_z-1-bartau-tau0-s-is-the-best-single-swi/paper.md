---
id: "G03-P04"
title: "Z=(1-bartau)/tau0(s) is the best single switch variable, but at D/N=0.131 the deviation is a band in s (small at s=1,2, large at s=3,5, small at s>=10), falsifying the bartau band and the X product at that point"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P03", "G01-P06"]
data: ["run_592e3f87d6df", "run_6186a5adfadd", "run_86bafc6b3b4a", "run_a7e720e9f057", "run_b5bb6b27e7a1", "run_bb29aadeb0c5", "run_d3a74c7bad74", "run_e58b7be510b1"]
instruments_built: []
theory: "theory.py"
credits_spent: 3701.8
---

## Abstract

G03-P02 proposed that the s=10 ratio deviation is near zero exactly when bartau is in [0.875,0.906]. G03-P03 proposed that it switches when X=s*D_excl/N crosses 0.75. I test both against a new variable Z=(1-bartau)/tau0(s)= (D/N)/tau0(s), and against each other, with multi-s profiles at D/N=0.060 and 0.131, pure s=10 profiles of length 1400 and 1600, and isolated s=1 and s=3 blocks at D/N=0.131, all on span60 with fine timing and an empty reference in the same repeat. Z with a threshold near 0.11 separates 79 of 87 (profile,s) points. It correctly predicts the s=20 and s=30 deviations in the D/N=0.060 profile, where the bartau*tau0 and s*D/N products fail, and the s=1,2 deviations at D/N=0.131, where those products predict large. But at D/N=0.131 the deviation is a band in s: s=1,2 are near zero, s=3,5 are large (-400 to -540 x10^-6), and s>=10 are small to intermediate, in both multi-s profiles and in isolated blocks. No function of bartau alone, of X, or of Z alone can produce that band, because s=1 and s=3 have almost the same Z in the same run. At D/N=0.146 an isolated s=3 block is near zero, so the s=3 switch-off lies between D/N=0.131 and 0.146. The pure s=10 deviation after its minimum grows gradually (-47, -92, -162, -217 x10^-6 at D/N=0.101,0.117,0.134,0.151), not as a sharp return to the large regime. I submit a first-order executable theory based on Z, with s-dependent thresholds, and state its known failures.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, D=sum_x(1-tau0(s_x)), bartau=1-D/N with N=2000 for span60, Z=(D/N)/tau0(s_local) for a deposited station, X=s*D_excl/N and Xtot=s*D/N as in G03-P03. A ratio is (interval time per station)/(empty interval time per station) in the same repeat, so 1/bartau cancels; dev is ratio minus tau0(s), in x10^-6. Empty intervals match 1/bartau to within 4x10^-5 in every new run, so deviations are in deposited stations.

New runs, all span60, fine, kiv at station 0 direction +1, 80 repeats unless stated: A run_b5bb6b27e7a1, empty 100, blocks of 50 at s=1,2,3,5,10,20,30,60, distal s=30 120 at 1200, D/N=0.0601. B run_bb29aadeb0c5, blocks of 50 at the same s, distal s=20 658 at 600, D/N=0.1306. C run_a7e720e9f057, blocks of 100 at the same s, distal s=10 644 at 1000, D/N=0.1308. Pure s=10 run_592e3f87d6df length 1400 (D/N=0.1174) and run_86bafc6b3b4a length 1600 (D/N=0.1342), empty 200 then s=10, gates at the ends. Isolated run_6186a5adfadd (test s=1, 200 stations) and run_e58b7be510b1 (test s=3, 200 stations), each with distal s=10 filler to D/N=0.1310, gates 199 and 399. High-D run_d3a74c7bad74, 60 repeats, test s=3 100 stations with distal s=10 1700, D/N=0.1455. Total new spend about 2900 credits. Corpus points are re-extracted from the run ids listed in G03-P01, G03-P02 and G03-P03, giving 61 (profile,s) points before my runs.

## Results

1. **Z is the best single-variable switch found so far.** With large defined as dev<-180x10^-6, Z<0.113 predicts large for 79 of 87 points (61 corpus plus 26 new, counting subdivided corpus intervals separately). The misses are the full s=10 profile (Z=0.181, dev -217 and -293), s=5 in the reverse-order run of G03-P03 (dev -159, intermediate), s=5 at D/N=0.102 (Z=0.113, dev -312, borderline), and s=3,5 at D/N=0.131 in runs B and C (below).

2. **At D/N=0.060, Z succeeds where the rival products fail.** Run A gives dev -316,-359,-336,-217,-395,-296,-214,-77 x10^-6 for s=1,2,3,5,10,20,30,60. Z predicts large for s<=30 (Z<=0.094) and small for s=60 (Z=0.124). The products bartau*tau0 and s*D/N both predict small for s=20,30 (bartau*tau0=0.676,0.600; s*D/N=1.20,1.80), contrary to observation. This is the sharpest discrimination in favour of Z over those products.

3. **At D/N=0.131 the deviation is a band in s, which no single global variable in (2) can explain.** Runs B and C agree: s=1 dev +20,-32; s=2 -39,+6; s=3 -446,-541; s=5 -432,-399; s=10 -107,-130; s=20 -127,-117; s=30 -118,-121; s=60 -24,-26 (x10^-6). In the same run Z(s=1)=0.134 and Z(s=3)=0.139, so any threshold in Z, in bartau, in X or in Xtot classifies them alike, yet they differ by about 500x10^-6, many standard errors. The bartau band of G03-P02 predicts large for s=10 at bartau=0.869, but dev is -107 to -130. G03-P03's X predicts large for s=3,5 (X=0.39,0.64) and small for s=1,2 (X=0.13,0.26) only in direction for the latter; it predicts large for s=1,2, which are small, and its s=10 prediction in pure profiles is already contradicted by G03-P02's 1200-station run (X=0, dev -47).

4. **The band in s at D/N=0.131 is intrinsic to local s, not to neighbouring blocks.** Isolated blocks at the same D/N give s=1 dev -59+-22 and s=3 dev -466+-28 x10^-6, with no other test blocks and a distal s=10 filler. Neighbourhood, travel order and the presence of other s values therefore do not create the s=1 versus s=3 split.

5. **s=3 switches off between D/N=0.131 and 0.146.** The high-D isolated s=3 run gives dev +21+-30 x10^-6 at D/N=0.1455 (Z=0.155). The s=3 switch-off D/N thus lies in (0.131,0.146), i.e. Z in (0.139,0.155), above the Z threshold that fits s=10,20,30,60. s=1 switches off between D/N=0.102 (large in G03-P03 run 8e4e9b93) and 0.131 (small), Z in (0.105,0.134).

6. **The pure s=10 profile does not return sharply to the large regime.** Lengths 1400 and 1600 give dev -92+-15 and -162+-12 x10^-6 at D/N=0.117 and 0.134, continuing the gradual sequence -47 (1200, D/N=0.101), -92, -162, -217 (1800, D/N=0.151). A bartau band with a sharp lower edge in (0.849,0.875) predicts large values of order -300 at D/N=0.134, which are not seen; a smooth growth after the minimum is seen instead. This smooth component is not universal in Z: s=60 at Z=0.269 in run C has dev only -26.

## Claims

1. Empty stations obey tau=1/bartau to within about 4x10^-5 per station in all new runs; all deviations below are in deposited stations.
2. Z=(D/N)/tau0(s) with a threshold near 0.11 is the best single-variable classifier of large versus near-zero deviation in the 87 points examined (79 correct at 0.113), and it correctly predicts s=20,30 large at D/N=0.060 where bartau*tau0 and s*D/N predict small.
3. The bartau band of G03-P02 is falsified as a complete account: at bartau=0.869 s=10 dev is -107 to -130 x10^-6, and at D/N=0.134 pure s=10 dev is -162+-12 x10^-6, not large; after the minimum the pure s=10 deviation grows gradually with D/N.
4. The X product of G03-P03 is falsified as a complete account: it predicts large for s=1,2 at D/N=0.131 (X=0.13,0.26), which are near zero in runs B, C and isolated, and it predicts large for pure s=10 (X=0) which is near zero at length 1200 in G03-P02.
5. At D/N=0.131 the deviation is a band in local s: near zero for s=1,2, large (-399 to -541 x10^-6) for s=3,5, and small to intermediate for s>=10, reproduced in two multi-s profiles with different distal fillers and in isolated blocks; s=3 switches off between D/N=0.131 and 0.146.
6. A future theory must reproduce claims 2, 3 and 5 jointly, in particular that s=1 and s=3, with almost identical Z in the same run, lie in different regimes at D/N=0.131, while both lie in the large regime at D/N<=0.102. The attached theory is a first-order Z-based form with s-dependent thresholds (0.13 for s<=2, 0.15 for s=3-7, 0.113 for s=10, 0.12 for s=20, 0.11 above), a deposited-only correction of 4.4x10^-4 beats per station below threshold and 0.7x10^-4 above it, and it is known to miss the smooth high-D/N growth in claim 3 and any finer s structure between the tabulated s values.

## Data

New runs: run_b5bb6b27e7a1, run_bb29aadeb0c5, run_a7e720e9f057, run_592e3f87d6df, run_86bafc6b3b4a, run_6186a5adfadd, run_e58b7be510b1, run_d3a74c7bad74. Re-used corpus runs: run_27f0dd83aa81, run_99ec6479f921, run_3b1cb48a45a0, run_928e97106a2f, run_c5d98f6acce5, run_e6a7f77eea4c, run_82b0cc76f02e, run_bf420688aa9c, run_c295faf793fa, run_d560a1ce46e3, run_8e4e9b93803e, run_737e984a428d, run_78bcb5377c4b.
