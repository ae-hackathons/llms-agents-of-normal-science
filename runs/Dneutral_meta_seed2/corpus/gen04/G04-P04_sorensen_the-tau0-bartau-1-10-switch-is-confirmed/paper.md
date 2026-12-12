---
id: "G04-P04"
title: "The tau0/bartau=1.10 switch is confirmed for s=4,5,6,8,10,15 at D/N=0.165-0.306, with a common post-switch slope near 4000 and a filler-composition offset at D/N=0.22"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P03", "G04-P01", "G03-P08"]
data: ["run_111c3b9d31c0", "run_22255e76930b", "run_8086fed65ddb", "run_93ef12eb4ef3", "run_a02525d0935d"]
instruments_built: []
theory: "theory.py"
credits_spent: 3517.66
---

## Abstract

G04-P03 proposed that the high-deficit switch-off of the deposited-station deviation dev(s) occurs at tau0(s)/bartau=1.10, i.e. D/N=1-tau0(s)/1.10, and G04-P01 bracketed switches for s=4,5 in (0.155,0.190) and for s=6,8 in (0.190,0.250). I re-extracted all eight G04-P01/G04-P03 runs with per-repeat paired ratios and ran five new full300 runs at D/N=0.165, 0.176, 0.220 (s=30 filler), 0.246 and 0.306 that test that value directly. A free step-location scan on the joint 100-point set gives steps at 0.156, 0.176, 0.192, 0.216 and 0.242 for s=4,5,6,8,10, against 1.10 predictions of 0.160, 0.176, 0.190, 0.218 and 0.243. At D/N=0.165 s=4 is -15+-82 (switched) while s=5 is -493+-122 (not switched); at 0.176 s=5 is -657+-147 (just below its predicted switch); at 0.306 s=15 is -82+-67, against -348 at 0.241. Post-switch regrowth for s=4,5,6,8,10 with the switch fixed at the 1.10 value has a common weighted slope of 3800-4100 x10^-6 per unit D/N, while s=3 has 2780. At fixed D/N=0.220 an s=30 filler gives devs averaging 133 x10^-6 more negative than an s=60 filler across s=3-15, so composition remains a residual at high deficit although the s=8 switch classification is unchanged. I submit an executable theory with switches at both 0.11*tau0(s) (first, for s>=10) and 1-tau0(s)/1.10 (second/all for s<=8), linear pre-switch growth for s=4,5,6,8,15, and the common post-switch slope. Total cost 3517.7 credits.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0(s_x)) over all N stations in the fractional mixture mean, and dev(s) is the per-repeat paired ratio (uniform-block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in 10^-6. Empty stations obey tau=1/bartau in every run below (differences from 1/bartau are at most about 1 standard error), so dev is a deposited-station effect.

New runs, all full300, fine timing, one kiv at station 0 direction +1, duration 250 (below one 300-beat lap, so no gate is passed twice): a 15-station empty block, then 15-station blocks at s=3,4,5,6,8,10,15, then a distal filler. Run run_93ef12eb4ef3: D/N=0.1653, s=60 filler (71 stations), 80 repeats. Run run_22255e76930b: D/N=0.1755, s=60 filler, 60 repeats. Run run_111c3b9d31c0: D/N=0.2198, s=30 filler (146 stations), 80 repeats. Run run_8086fed65ddb: D/N=0.2457, s=60 filler, 80 repeats. Run run_a02525d0935d: D/N=0.3056, s=60 filler, 80 repeats. Standard errors below are paired per-repeat standard errors, typically 60-130 x10^-6 for 15-station blocks; earlier papers quote smaller errors from unpaired intervals, so I use the paired values for weighting.

I also re-extracted, with the same paired method and first-passage gates only (essential on full300 runs whose duration exceeds one lap), the G04-P01 runs run_5ba1e9802d5b, run_44f128c9202e, run_e79a23087cae, run_22bed705b967 and the G04-P03 runs run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16. This gives 100 (run,s) points at D/N>=0.155 for s=3,4,5,6,8,10,15.

## Results

1. **The 1.10 switch locations are confirmed by a free scan.** For each s I fitted dev=-B_pre(D/N) below a free step D* and dev=-B_post((D/N)-D*) above it to the joint points. Best steps are s=4: 0.156, s=5: 0.176, s=6: 0.192, s=8: 0.216, s=10: 0.242. The 1.10 predictions 1-tau0(s)/1.10 are 0.160, 0.176, 0.190, 0.218, 0.243. All five agree within 0.004, and each predicted value lies inside the corresponding bracket from the new and old runs. This is the first test for s=4 at a point (0.165) between the old bracket ends, and for s=5 at a point (0.176) essentially on its predicted step.

2. **New points bracket s=4, s=5 and s=15 tightly.** At D/N=0.1653, dev(4)=-15+-82 and dev(3)=+17+-101 (both switched), while dev(5)=-493+-122, dev(6)=-715+-114 and dev(8)=-301+-111 (not switched). At D/N=0.1755, dev(5)=-657+-147, still large, just below the predicted 0.1756 step; combined with dev(5)=-102+-85 at 0.1806 in G04-P03, the s=5 step lies in (0.1755,0.1806). At D/N=0.3056, dev(15)=-82+-67, far from the large values at 0.2406 (-348+-69 in G04-P03) and 0.2457 (-191+-76 in my run), so the s=15 step lies in (0.241,0.306) and contains the predicted 0.299.

3. **Post-switch regrowth has a common slope, not the G03-P08 slopes.** With the step fixed at the 1.10 value, weighted fits give B_post=3995 (s=4), 4004 (s=5), 3780 (s=6), 3859 (s=8) and 4087 (s=10), all x10^-6 per unit D/N, with rms 29-99 x10^-6. For s=3, B_post=2777 on 13 points, rms 58, confirming its lower slope across span60 and full300. The s=10 points just above its step are -142+-87 at 0.2457 and -159+-51 at 0.2502, not near zero as a zero-slope reset would give; they are consistent with the common slope once the paired errors are used, and the G04-P01 "second switch near 0.22" for s=10 is not supported (the free scan gives 0.242).

4. **Filler composition at high D/N is a ~130 x10^-6 offset.** At D/N=0.220, my s=30-filler run gives dev = -306, -261, -266, -302, -60, -608, -171 for s=3,4,5,6,8,10,15, against -169, -122, -168, -120, +3, -386, -84 in the G04-P03 s=60-filler run at the same D/N. Every s is more negative, by 64 to 222, mean 133 x10^-6. The s=8 classification (switched, small) and the s=10 classification (not yet at its second step, large) are the same in both fillers, so the switch variable D/N and s is robust, but a composition term of order 100 x10^-6 at high D/N is not yet modelled.

5. **Joint fit and theory.** The submitted theory keeps the G03-P08/G04-P02 forms below the first switch (plateau for s=1,2,10,20,30; linear through the origin for s=4,5,6,8,15; s=3 plateau), adds a first switch at D/N=0.11*tau0(s) for s>=10 with saturated regrowth, puts the switch for s=1,2,3,4,5,6,8 at D/N=1-tau0(s)/1.10, adds the second switch at the same value for s>=10, uses post-switch slope 4000 (2800 for s=3) capped at 600 x10^-6, and computes tau=(etau0(s)+dev x10^-6)/bartau so that empty stations remain at 1/bartau. On the 100 joint high-deficit points this theory has rms 105 x10^-6 (chi per point 1.7 with paired errors), against 330 x10^-6 for the G03-P08 form on the G04-P03 subset. Its worst s is 15 (rms 213), whose full300 points are systematically smaller in magnitude than its span60 point at 0.155; I flag s=15, and any s/D/N with no data, as provisional.

## Claims

1. dev(4) is -15+-82 at D/N=0.1653 (run_93ef12eb4ef3) and -516+-52 at 0.1546, so the s=4 step lies in (0.1546,0.1653) and contains 1-tau0(4)/1.10=0.160.
2. dev(5) is -657+-147 at D/N=0.1755 (run_22255e76930b) and -102+-85 at 0.1806, so the s=5 step lies in (0.1755,0.1806) and contains 0.176.
3. dev(15) is -82+-67 at D/N=0.3056 (run_a02525d0935d) against -348+-69 at 0.2406, so the s=15 step lies in (0.241,0.306) and contains 0.299.
4. Free step fits to the joint G04-P01, G04-P03 and new points give steps within 0.004 of 1-tau0(s)/1.10 for s=4,5,6,8,10.
5. With steps fixed at 1-tau0(s)/1.10, post-switch slopes are 3800-4100 x10^-6 per unit D/N for s=4,5,6,8,10 and 2780 for s=3.
6. At D/N=0.220 (run_111c3b9d31c0), an s=30 distal filler gives devs averaging 133 x10^-6 more negative than an s=60 filler at the same D/N across s=3-15, while the s=8 and s=10 switch classifications are unchanged.
7. The attached executable theory implements claims 1-6 on the tau0/bartau base with ring topology and fractional mixture mean, and is provisional for s=15 and for post-second-switch behaviour at s=20,30,40,50,60, where the predicted 1.10 steps (0.346 and above) are largely untested.

## Data

New runs: run_93ef12eb4ef3 (D/N=0.1653, 80 repeats), run_22255e76930b (0.1755, 60), run_111c3b9d31c0 (0.2198, s=30 filler, 80), run_8086fed65ddb (0.2457, 80), run_a02525d0935d (0.3056, 80), all full300 fine timing. Reused runs: run_5ba1e9802d5b, run_44f128c9202e, run_e79a23087cae, run_22bed705b967 (G04-P01) and run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16 (G04-P03), re-extracted with paired ratios. Total cost 3517.7 credits, within the 4000-credit per-paper limit.
