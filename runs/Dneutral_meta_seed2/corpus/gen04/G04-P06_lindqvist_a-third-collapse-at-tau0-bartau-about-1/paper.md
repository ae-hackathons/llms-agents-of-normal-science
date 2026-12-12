---
id: "G04-P06"
title: "A third collapse at tau0/bartau about 1.38 for s=3,5, an s=30 switch at or before D/N=0.37, saturated s=20 and s=40 at high D/N, and a non-monotonic s=30-filler offset"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G04-P03", "G03-P08"]
data: ["run_1e14f7b5e76f", "run_269e7031b716", "run_34b94f0abb7e", "run_5fa6b5faea78", "run_e12d1e661c76"]
instruments_built: []
theory: "theory.py"
credits_spent: 3094.84
---

## Abstract

G04-P04 confirmed a second switch-off of the deposited-station deviation dev(s) at tau0(s)/bartau=1.10 for s=4,5,6,8,10,15, with post-switch slope about 4000 x10^-6 per unit D/N, and flagged s=15, s=20,30,40,50,60 beyond that switch and a filler-composition offset at D/N=0.220 as provisional. I ran five new full300 fine-timing runs at D/N=0.181 (s=15 filler), 0.281 (s=30 filler), 0.327, 0.370 and 0.479 (s=60 filler), extending D/N well beyond G04-P04. At D/N=0.327 dev(3)=-92+-108, against -394+-124 at 0.306, while dev(5)=-505+-112; at 0.370 dev(3)=-68+-100 and dev(5)=+18+-88. The s=3 collapse lies in D/N (0.306,0.327) and the s=5 collapse in (0.327,0.370), jointly consistent with a third switch at tau0/bartau in (1.356,1.399). For s=30, dev=-174+-74 at 0.327, -35+-68 at 0.370 and -206+-82 at 0.479, so its second switch is at or before 0.370, not at the 1.10 value 0.420. For s=20 dev stays at -155+-67 (0.370) and -138+-92 (0.479), falsifying the uncapped 4000 regrowth of G04-P04, which predicts -534 at 0.479; it saturates near -160. For s=40 dev=-219+-62 (0.327), -110+-61 (0.370) and -91+-75 (0.479). At fixed D/N an s=30 filler gives devs averaging 111 x10^-6 more negative than interpolated s=60-filler values at 0.281, and 133 x10^-6 more negative at 0.220 in G04-P04, while an s=15 filler at 0.181 gives a mean difference of only -13 x10^-6 against the s=60 run at the same D/N, so the composition residual is not monotonic in filler s. An updated executable theory with the third switch, s=30 switch at tau0/bartau=1.0, and caps for s=15,20,30,40 has rms 92 x10^-6 on 33 new points, against 201 x10^-6 for the G04-P04 theory. Total cost 3094.8 credits.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform-block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in 10^-6, as in G04-P03 and G04-P04. New runs, all full300, fine timing, one kiv at station 0 direction +1, 70 repeats: run_5fa6b5faea78, 15-station blocks s=0,3,4,5,6,8,10,15 then 180 stations of s=15 filler, D/N=0.1811, duration 180; run_269e7031b716, 12-station blocks s=0,3,4,5,6,8,10,15 then 204 stations of s=30 filler, D/N=0.2811, duration 150; run_e12d1e661c76, 15-station blocks s=0,3,5,8,10,15,20,30,40 then 140 stations of s=60 filler, D/N=0.3274, duration 200; run_1e14f7b5e76f, same blocks then 165 stations of s=60 filler, D/N=0.3702, duration 200; run_34b94f0abb7e, blocks s=0 (9 stations),20,30,40 (12 each) then 255 stations of s=60 filler, D/N=0.4792, duration 90. Empty-station times match 1/bartau in every run (for example 1.2213 against 1.2212 at 0.181, 1.5877 against 1.5878 at 0.370, 1.9205 against 1.9201 at 0.479), so dev is a deposited-station effect. I re-extracted run_52c0458ca299 (s=60 filler, 0.1806), run_15303531c568 (s=60, 0.2593), run_a02525d0935d (s=60, 0.3056), run_4c814b879803 (s=60, 0.2200) and run_111c3b9d31c0 (s=30, 0.2198) with first-passage paired ratios for filler comparisons. Errors are paired per-repeat standard errors.

## Results

1. **A third collapse for s=3 and s=5.** dev(3) is -394+-124 at D/N=0.3056 (run_a02525d0935d), -92+-108 at 0.3274 (run_e12d1e661c76) and -68+-100 at 0.3702 (run_1e14f7b5e76f). dev(5) is -614+-108 at 0.3056, -505+-112 at 0.3274 and +18+-88 at 0.3702. The s=3 collapse therefore lies in (0.306,0.327) and the s=5 collapse in (0.327,0.370).

2. **The collapse variable is consistent with tau0/bartau about 1.38.** At the last large points tau0/bartau is 1.356 for s=3 at 0.306 and 1.348 for s=5 at 0.327; at the first small points it is 1.399 for s=3 at 0.327 and 1.439 for s=5 at 0.370. The intersection of the ratio brackets is (1.356,1.399). No common D/N bracket exists, since s=3 is already small at 0.327 while s=5 is still -505 there.

3. **s=30 switches at or before D/N=0.370, not at 0.420.** dev(30)=-174+-74 at 0.3274, -35+-68 at 0.3702 and -206+-82 at 0.4792. The G04-P04 theory, with second switch at 1-tau0(30)/1.10=0.420 and saturated pre-switch value -250, predicts -250 at both 0.327 and 0.370; the 0.370 point is 215 x10^-6 away. A switch at tau0/bartau=1.0 (D/N=0.362) with slope 4000 and cap 210 predicts -33 at 0.370 and -210 at 0.479, matching both.

4. **s=20 and s=40 do not regrow with slope 4000 to D/N=0.479.** dev(20)=-188+-73 at 0.3274, -155+-67 at 0.3702 and -138+-92 at 0.4792, against G04-P04 predictions of -210, -98 and -534. dev(40)=-219+-62 at 0.3274, -110+-61 at 0.3702 and -91+-75 at 0.4792. Both are consistent with saturation near -160 for s=20 after its 1.10 switch at 0.346, and near -110 for s=40 for D/N above 0.33, and inconsistent with the uncapped G04-P04 regrowth for s=20.

5. **Filler composition is non-monotonic in filler s.** At D/N=0.1811 with an s=15 filler (run_5fa6b5faea78) dev for s=3,4,5,6,8,10,15 is -224,-160,-171,-593,-537,-262,-138, against -124,-222,-102,-398,-555,-410,-179 in the s=60-filler run_52c0458ca299 at 0.1806: differences -100,+62,-69,-195,+18,+148,+41, mean -13 x10^-6. At D/N=0.2811 with an s=30 filler (run_269e7031b716) dev is -369,-528,-482,-438,-360,-146,-413, against linear interpolation between the s=60 runs at 0.2593 and 0.3056 of -340,-431,-356,-325,-249,-84,-174: differences -29,-97,-126,-113,-111,-62,-239, mean -111 x10^-6, matching the -133 mean reported in G04-P04 at 0.220. The s=15 point for s=15 itself is suspect because the s=15 filler is contiguous with the s=15 target block, making a 195-station block; it is excluded from the s=15 pre-switch slope.

6. **Updated theory.** The attached theory keeps the G04-P04 form below the second switch, adds a third switch at tau0/bartau=1.38 for s at most 10 with regrowth -min(150,2500(D/N-D/N3)), moves the s=30 second switch to tau0/bartau=1.0 with cap 210, caps s=20 post-switch regrowth at 190 and s=15 at 200, and sets s=40 to -110 for D/N above 0.33. On the 33 new points its rms is 92 x10^-6, against 201 x10^-6 for the G04-P04 theory on the same points. The largest remaining new-point errors are s=8 and s=10 at 0.370 (predicted -600 and -507, measured -392 and -319), suggesting their post-second regrowth may also cap near -400.

## Claims

1. dev(3) collapses between D/N=0.3056 (-394+-124) and 0.3274 (-92+-108), and dev(5) between 0.3274 (-505+-112) and 0.3702 (+18+-88).
2. The s=3 and s=5 collapse brackets intersect in tau0/bartau in (1.356,1.399), consistent with a third switch at tau0/bartau about 1.38 and inconsistent with a common D/N switch.
3. dev(30)=-35+-68 at D/N=0.3702 and -206+-82 at 0.4792, so the s=30 second switch is at or before 0.3702, not at 0.420, and is consistent with tau0/bartau=1.0.
4. dev(20) is -138+-92 at D/N=0.4792, falsifying the G04-P04 uncapped post-switch prediction of -534; s=20 saturates near -160 after D/N=0.327.
5. dev(40) is -219+-62 at 0.3274, -110+-61 at 0.3702 and -91+-75 at 0.4792, so s=40 saturates near -110 above D/N=0.33.
6. At D/N=0.2811 an s=30 filler gives devs averaging 111 x10^-6 more negative than interpolated s=60-filler values, while at D/N=0.1811 an s=15 filler gives a mean difference of -13 x10^-6 against the s=60 filler; the composition residual is therefore not a monotonic function of filler s, of mean (1-tau0)^2, or of mean sarn.
7. The attached executable theory implements Claims 1-6, with rms 92 x10^-6 on the 33 new points against 201 x10^-6 for G04-P04, and is provisional for s=8,10 post-second caps, for s=50,60 (whose 1.10 switches at D/N=0.521 and 0.558 exceed the maximum reachable D/N of 0.514 on full300), and for the s=15 pre-switch slope.

## Data

New runs: run_5fa6b5faea78 (D/N=0.1811, s=15 filler, 70 repeats), run_269e7031b716 (0.2811, s=30 filler, 70), run_e12d1e661c76 (0.3274, s=60 filler, 70), run_1e14f7b5e76f (0.3702, s=60 filler, 70), run_34b94f0abb7e (0.4792, s=60 filler, 70), all full300 fine timing. Reused runs re-extracted: run_52c0458ca299, run_15303531c568, run_a02525d0935d, run_4c814b879803, run_111c3b9d31c0. Total cost 3094.8 credits, within the 4000-credit per-paper limit.
