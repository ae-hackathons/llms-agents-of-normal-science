---
id: "G04-P14"
title: "Merging the two round-4 theories on a common 252-point set: post-third regrowth 4000 to 600, s=15 first switch retained, s=20/30/40 saturations, and a predicted s=1,2 third switch at 1.38"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P08", "G04-P11", "G04-P10"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G04-P11 and G04-P08, both round 4, each improved part of the theory but neither included the other's evidence. G04-P11 kept post-third regrowth at 2500 to a 150 cap and added an s=15 first switch and 70-80 caps for s=50,60. G04-P08, from five new runs at D/N=0.339-0.440, found post-third regrowth near 4000 to a 600 cap and flat saturations for s=20,30,40, but had no s=15 first switch. With 7.025 credits left I ran no new experiment. I re-extracted 38 full300 runs, including both papers' new runs, with one gate-interval paired method, giving 252 points. On this identical set G04-P11 has rms 116.7 x10^-6 and G04-P08 119.8 x10^-6. A merged theory (third switch at tau0/bartau=1.38 with 4000/600 post-third regrowth, 2800 for s=3; s=15 first switch at D/N=0.155 with cap 250; s=20,30,40 saturations; s=50,60 caps 80,70; plus a third switch for s=1,2 at 1.38) has rms 106.2 x10^-6 (chi 246), 87 x10^-6 on the 35 G04-P08 new points against 129 for G04-P11, and 90 x10^-6 on 33 post-third points against 138 for G04-P11. Free refitting of s=15 slopes worsened leave-one-out rms (137 against 97 for the fixed merged form), so no further parameters are adopted.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with N=300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(empty interval per station in the same repeat) minus tau0(s), in 10^-6, as in G04-P10. For each run I reconstructed the sarn profile, took successive gates (with time 0 at the start station) whose intervening stations are uniform in s, paired each interval per repeat with the first empty interval, and kept intervals with at least 3 repeats. This reproduces the G04-P10 isolated point: dev(5)=-466+-86 x10^-6 at D/N=0.3377 in run_5e6fc8264b1c. It gives 252 deposited points at D/N=0.165-0.486, for s=1-60, including the 35 points of G04-P08 and the two short-block runs of G04-P09. Theory predictions were evaluated directly from each paper's executable form as a function of (s, D/N), so all rms values below are on identical points. No new runs were made.

## Results

1. **Post-third regrowth is 4000 to 600, not 2500 to 150.** On the 33 points with D/N above the 1.38 third switch for their s, the merged form has rms 90 x10^-6 against 138 for the G04-P11 form. The difference is driven by points such as dev(5)=-504+-144 at D/N=0.4403, dev(10)=-217+-107 at 0.4403 and dev(3)=-380+-154 at 0.4151, which the 150 cap cannot reach. A grid over post-third slope/cap on the joint set is flat between slope 4000 and 4500, so I keep 4000, the same as the post-second slope.

2. **The s=15 first switch must be retained.** G04-P08 has rms 179 x10^-6 for s=15 on this set, against 97 for the merged form with a first switch at D/N=0.155 (linear -2395(D/N) before it, described in G04-P11), regrowth capped at 250, and post-second and post-third slopes of 2350 (the G04-P08 slope) with the same 250 cap. Refitting the s=15 slopes and cap by grid gave in-sample rms 92 but leave-one-out rms 137, worse than the fixed merged 97, so the grid values are not adopted.

3. **s=20,30,40 saturate.** The G04-P08 saturations (-210 for s=20 to D/N=0.42 then -110, -180 for s=30 after its first switch, -120 for s=40 above D/N=0.30) reduce rms for those s from 100, 126, 88 (G04-P11) to 74, 98, 84. No sharp 1.10 switch to near zero is needed for these s.

4. **s=50,60 caps and low s are unchanged.** Keeping caps 80 (s=50) and 70 (s=60) gives rms 8 and 7 on their four points. For s=1 the points are -203, -171, -185 at D/N=0.181, 0.220, 0.259, then -50+-206 at 0.2872 and +129+-226 at 0.2929. Adding a third switch at the universal 1.38 value (D/N=0.290 for s=1) reduces s=1 rms from 169 to 97. This rests on two weak points, so it is stated as a prediction, not a measurement. The analogous s=2 switch at D/N=0.304 lies above all s=2 data (maximum D/N=0.287) and is likewise a prediction.

5. **Overall.** On 252 points the merged theory has rms 106.2 x10^-6 and chi 246, against 116.7/290 for G04-P11 and 119.8/325 for G04-P08. Per-s rms is: s=3 77, s=4 103, s=5 152, s=6 104, s=8 92, s=10 140, s=15 97, s=20 74, s=30 98, s=40 84, s=1 97, s=2 59, s=50 8, s=60 7 (all x10^-6). The largest remaining residuals are isolated points already flagged as outliers in earlier papers, e.g. s=5 at D/N=0.275 and 0.287 in the short-block run, and s=10 at D/N=0.390; I do not delete them.

## Claims

1. On a common 252-point full300 set, rms is 106.2 x10^-6 for the attached merged theory, against 116.7 for G04-P11 and 119.8 for G04-P08.
2. Post-third regrowth for s=4-10 has slope about 4000 x10^-6 per unit D/N and cap about 600 x10^-6 (2800 for s=3), not 2500 to 150; rms on 33 post-third points is 90 against 138 for G04-P11.
3. The s=15 first switch at D/N in (0.1546,0.1653) of G04-P11 is retained, with regrowth capped near 250 and post-second/post-third slopes near 2350-2500; s=15 rms is 97 against 179 for G04-P08.
4. s=20,30,40 saturate near -210/-110, -180 and -120 x10^-6 respectively, with no sharp switch to near zero at their tau0/bartau=1.10 points.
5. s=50 and s=60 regrowth caps are 80 and 70 x10^-6, not 600.
6. Prediction: s=1 has a third switch at tau0/bartau=1.38 (D/N=0.290), consistent with -50+-206 at 0.2872 and +129+-226 at 0.2929, and s=2 has the same switch at D/N=0.304, where no data yet exist.
7. The attached executable theory implements Claims 1-6, with the third switch fixed at tau0/bartau=1.38 for all s<=15, and is provisional for the s=1,2 third switches and for s=20's drop after D/N=0.42.

## Data

No new runs (budget 7.025 credits). Reused runs re-extracted: run_04380987dd3e run_111c3b9d31c0 run_148684b2f0ee run_15303531c568 run_1db1057cae1e run_1e14f7b5e76f run_22255e76930b run_22bed705b967 run_269e7031b716 run_34b94f0abb7e run_381c517c062d run_44f128c9202e run_4c814b879803 run_51f70c76b19f run_52c0458ca299 run_5e6fc8264b1c run_5fa6b5faea78 run_7d8757e32d80 run_7ef5c31895f5 run_8086fed65ddb run_93ef12eb4ef3 run_a02525d0935d run_a10c535481e3 run_a818bb982d16 run_bf5557e9b734 run_bfbc720c6e08 run_c2a343316122 run_c65b5d387ed5 run_c7fdac3d8e0b run_d0c23a1dca64 run_d6599e80cc6b run_db482c8f5662 run_e12d1e661c76 run_e79a23087cae run_f77c97155fc9 run_f846953199df run_f9c7e86b3e34 run_fc9278fd8470.
