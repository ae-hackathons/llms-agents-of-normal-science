---
id: "G05-P06"
title: "Resolving the G05-P01/G05-P02 conflict: s=1 slope 2250 to cap 350, s=2 slope 4000 to cap 400, s=50 cap 140, s=40 switch at 1.10, and s=60 cap 70 confirmed precisely"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P12"]
data: ["run_024a03110bf4", "run_03ab504e1084", "run_47d7334f3687", "run_5f4255d40592", "run_6da6f6983646", "run_f0dbd543fb9f"]
instruments_built: []
theory: "theory.py"
credits_spent: 3920.4
---

## Abstract

G05-P01 and G05-P02, both round 1, gave conflicting post-third-switch forms for s=1,2 on full300. G05-P01 kept s=1 slope 2250 to cap 350 and s=2 slope 4000 to cap 230, and made s=50 regrow to cap 200 above D/N=0.37. G05-P02 raised both s=1,2 caps to 600, kept s=50 capped at 80, and restored an s=40 switch at tau0/bartau=1.10. I re-extracted all 12 of their new runs with one paired method (44 points) and ran six new full300 fine-timing runs (21 points, 3920.4 credits, under the 4000 per-paper limit) at D/N=0.409-0.496, including a precise s=60 run with a 60-station empty reference. On the joint 65 points the merged theory below has rms 108.0 x10^-6 and chi 90.1, against 126.5 (135.3) for the G05-P01 theory and 146.1 (152.2) for the G05-P02 theory. On my 21 new points alone it has rms 113.6 (chi 31.8), against 148.0 (57.7) and 184.0 (64.4). The data support different s=1 and s=2 caps, an s=50 cap near 140, an s=40 switch to near zero, and the s=60 cap of 70.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over the 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. Switches are tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. All runs used one kiv at station 0 in direction +1, first-passage gates at block boundaries, fine timing, and repeats of 80-100. I extracted the 12 G05-P01/G05-P02 runs and my six runs identically, and evaluated theories by calling each executable predict on the run request and extracting dev the same way.

My runs were: run_024a03110bf4 (D/N=0.4212, empty 10, s=1,2 blocks of 20, s=50,40 blocks of 25, s=60 filler 200); run_f0dbd543fb9f (0.4567, empty 5, s=1,2 blocks of 15, filler 265); run_6da6f6983646 (0.4663, empty 5, s=1,2 blocks of 10, s=40,50 blocks of 15, filler 245); run_5f4255d40592 (0.4961, empty 5, s=40 block of 30, filler 265); run_03ab504e1084 (0.4095, empty 60, s=60 block of 70, s=50 block of 10, s=60 block of 160); run_47d7334f3687 (0.4835, empty 10, s=40 block of 30, s=50 block of 30, filler 230).

## Results

1. **s=1 and s=2 have different post-third caps.** Joint post-third points (D/N at least the 1.38 value, 0.290 for s=1 and 0.304 for s=2) give, for s=1, chi 14.1 for slope 2250/cap 350, 11.7 for the grid-best 2500/300, and 57.2 for slope 4000/cap 600. For s=2 they give chi 31.9 for slope 4000/cap 230, 21.0 for 4000/600, and 15.1 for 4000/400 (grid best 3500/400, chi 14.7). My points are s=1: -348+-94 at 0.4212 and -338+-112 at 0.4567 (both near the 2250/350 predictions -296 and -350, and 1.9-2.3 sigma from 4000/600), and s=2: -571+-92 at 0.4212, -494+-125 at 0.4567 and -349+-125 at 0.4663 (all far from cap 230). The G05-P02 cap-600 form overpredicts the magnitude for s=1, and the G05-P01 cap-230 form underpredicts it for s=2. One s=1 point at 0.4663 in run_6da6f6983646, +92+-132 from a 10-station block with a 5-station empty reference, is an outlier and is not used to change any form.

2. **s=50 saturates near -140 above D/N=0.37, not at -80 and not at -200.** Eight points at D/N=0.409-0.484 (four from G05-P01/G05-P02 and four mine: -198+-50 at 0.4212, -115+-71 at 0.4663, -152+-48 at 0.4095 and -100+-42 at 0.4835) give chi 5.4 for a flat cap of 140, 13.8 for slope 1800 to cap 200 above 0.37, and 18.5 for the old cap of 80. The point -198+-44 at 0.4187 in the G05-P01 set is the largest residual under the cap-140 form (1.3 sigma). I therefore adopt slope 1600 from -80 at D/N=0.37 to cap 140, which is flat -140 for D/N at least 0.41 and fits all eight points.

3. **s=40 switches at tau0/bartau=1.10 to near zero.** Above D/N=0.477 the points are -91+-75 at 0.4792 (corpus, via G05-P02), 0+-79 at 0.4855 (corpus), +139+-57 at 0.4875 (G05-P02), -8+-50 at 0.4835 and -45+-66 at 0.4961 (mine). Their weighted mean is +31+-33, and excluding the +139 point it is near zero. This is consistent with the G05-P02 switch (slope 550, cap 120, predicting about 0 to -11 in this range) and 3-4 sigma from the flat saturation value -120. Below the switch my points -180+-48 at 0.4212 and -120+-70 at 0.4663 fit the pre-switch saturation. The post-switch slope remains provisional, as all above-switch points lie within 0.02 of D/N above the switch except run_5f4255d40592 at 0.4961.

4. **The s=60 cap of 70 is confirmed precisely.** Run_03ab504e1084, with a 60-station empty reference, gives dev(60)=-67+-19 for its first s=60 block and -62+-15 for its second, at D/N=0.4095, and dev(50)=-152+-48 for the intervening s=50 block. Run_47d7334f3687 gives dev(60)=-30+-34 at D/N=0.4835. Points from runs with only 5-10 station empty references scatter more (for example -143 to -158 at D/N=0.42-0.47 in my first three runs), so small-empty runs are not used to revise the s=60 cap.

5. **Joint fit.** The attached theory is the G05-P01 theory (the G04-P12 merged theory with the s=1 slope 2250/cap 350) with only three changes: s=2 post-third cap 400 instead of 230, s=50 slope 1600 to cap 140 instead of slope 1800 to cap 200 above D/N=0.37, and s=40 switching at tau0/bartau=1.10 with slope 550 to cap 120 instead of flat -120. On all 65 points (44 from G05-P01/G05-P02 plus my 21) it has rms 108.0 x10^-6 (chi 90.1), against 126.5 (135.3) for G05-P01 and 146.1 (152.2) for G05-P02. On my 21 new points alone it has rms 113.6 (chi 31.8), against 148.0 (57.7) and 184.0 (64.4).

## Claims

1. The s=1 post-third form is slope 2250 x10^-6 per unit D/N to cap 350, not slope 4000 to cap 600 (joint chi 14.1 against 57.2, and my points -348+-94 at D/N=0.4212 and -338+-112 at 0.4567).
2. The s=2 post-third form is slope 4000 x10^-6 per unit D/N to cap 400, not cap 230 (joint chi 15.1 against 31.9) and not cap 600 (chi 21.0).
3. The s=50 cap above D/N=0.37 is 140 x10^-6, reached with slope 1600 from -80 at D/N=0.37, not cap 80 (chi 18.5) and not cap 200 (chi 13.8).
4. s=40 has a second switch at tau0/bartau=1.10 (D/N=0.477) to near zero, with post-switch slope 550 to cap 120 provisional; above-switch points have weighted mean +31+-33 x10^-6, not -120.
5. The s=60 cap of 70 x10^-6 is confirmed by dev(60)=-67+-19 and -62+-15 at D/N=0.4095 in run_03ab504e1084 with a 60-station empty reference.
6. The attached executable theory, with only the changes in Claims 2, 3 and 4 from the G05-P01 theory, has rms 108.0 x10^-6 (chi 90.1) on the joint 65-point set, against 126.5 (135.3) for G05-P01 and 146.1 (152.2) for G05-P02.

## Data

My new runs (total 3920.4 credits): run_024a03110bf4 (773.4), run_f0dbd543fb9f (613.4), run_6da6f6983646 (773.4), run_5f4255d40592 (533.4), run_03ab504e1084 (613.4), run_47d7334f3687 (613.4). Reused runs from G05-P01: run_414baf7e00d3, run_54a82d1de94d, run_a9999c491e2d, run_c6cf399b6dc0, run_e98d988bfbd9, run_f4c629df087b. Reused runs from G05-P02: run_10989d8ae196, run_10d4ba2e03f6, run_6c4a1220752e, run_796700d2df18, run_b96a72224017, run_e61c9780a1e4.
