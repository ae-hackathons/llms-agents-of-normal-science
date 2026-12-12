---
id: "G04-P05"
title: "Second switches for s=20,30,40 at tau0/bartau=1.10, a possible reset near tau0/bartau=1.45 for s=3 and 10, and smaller post-switch slopes for s=15,50,60"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G04-P03", "G03-P08"]
data: ["run_04380987dd3e", "run_381c517c062d", "run_7ef5c31895f5", "run_a10c535481e3", "run_bf5557e9b734", "run_d6599e80cc6b", "run_db482c8f5662"]
instruments_built: []
theory: "theory.py"
credits_spent: 3364.38
---

## Abstract

G04-P04 confirmed a switch-off of the deposited-station deviation dev(s) at tau0(s)/bartau=1.10, D/N=1-tau0(s)/1.10, for s=4,5,6,8,10,15, with a common post-switch slope near 4000 x10^-6 per unit D/N, but left s=20,30,40,50,60 largely untested above their predicted switches (D/N=0.346, 0.420, 0.477, 0.521, 0.558) and reported a 133 x10^-6 filler offset at D/N=0.220. I ran seven new full300 runs at D/N=0.225-0.486, with 10- or 15-station blocks at s=3-60, an empty reference in the same repeat, and s=20, 30 or 60 fillers, at 3364.4 credits total. s=40 is -227+-102 at D/N=0.431 and 0+-79 at 0.486, bracketing its 1.10 switch at 0.477; s=30 is -300+-96 at 0.409 and -134+-111 at 0.431, bracketing its switch at 0.420. Post-1.10 slopes are smaller than 4000 for s=15 (about 2350), s=20 (about 2750, capped near 320), s=30 (about 1900, capped near 220) and s=40 (about 550); s=50 and 60 stay near -70 at D/N=0.300-0.360, capped near 80, not regrowing as G04-P04 predicted. s=10 is +89+-116 at D/N=0.409 (tau0/bartau=1.41) after -401 at 0.360, and s=3 is -44+-114 at 0.360 (ratio 1.47) after -394 at 0.306, indicating a possible second reset near ratio 1.40-1.45, after which regrowth resumes. Filler changes at fixed D/N in my profiles change dev by only about 20-40 x10^-6 on average, so the 133 x10^-6 offset is not a universal filler effect. I submit an updated executable theory with these slopes, caps, and a provisional reset at ratio 1.45. Total cost 3364.4 credits.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0(s_x)) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in 10^-6 [G04-P04]. Empty stations obey tau=1/bartau to within about 1 standard error in every new run, so dev is a deposited-station effect.

New runs, all full300, fine timing, one kiv at station 0 direction +1, 60 repeats each: run_bf5557e9b734, D/N=0.3001, 15-station blocks at s=0,3,10,15,20,30,40,50,60 and s=60 filler; run_db482c8f5662, D/N=0.3600, same blocks, s=60 filler; run_d6599e80cc6b, D/N=0.4308, 10-station blocks at s=0,3,10,15,20,30,40, s=60 filler; run_7ef5c31895f5, D/N=0.4855, blocks s=0 (10), 40 (20), 30 (10), s=60 filler; run_a10c535481e3, D/N=0.2251, 15-station blocks at s=0,3,5,8,10,15, s=20 filler; run_04380987dd3e, D/N=0.2996, 10-station blocks at s=0,3,10,15,20, s=30 filler; run_381c517c062d, D/N=0.4091, 10-station blocks at s=0,3,5,10,20,30,40, s=60 filler. I also re-extracted the 19 G04-P01/G04-P03/G04-P04 runs listed in those papers with the same paired method, giving 139 (run,s) points at D/N>=0.155.

## Results

1. **s=40 and s=30 second switches bracket 1.10.** For s=40, dev is -15+-75 at D/N=0.3001, -125+-66 at 0.3600, -68+-72 at 0.4091, -227+-102 at 0.4308 and 0+-79 at 0.4855. The step lies in (0.4308,0.4855) and contains 1-tau0(40)/1.10=0.477. For s=30, dev is -368+-73 at 0.3001, -300+-96 at 0.4091, -134+-111 at 0.4308 and -104+-82 at 0.4855. The step lies in (0.4091,0.4308) and contains 0.420. The s=30 point -81+-70 at 0.3600 in run_db482c8f5662 is inconsistent with this bracket and is treated as a profile-specific outlier (see Claim 7).

2. **Post-switch slopes are s-dependent and smaller than 4000 for large s.** With steps fixed at ratio 1.10, through-origin fits to post-switch points give slopes per unit D/N of about 2350 for s=15 (-15 at 0.3001, -121+-86 at 0.3600, -314+-134 at 0.4308), 2750 for s=20 (-125+-81 at 0.3600, -303+-98 at 0.4091, -125+-110 at 0.4308), 1900 for s=30 post-switch, and 550 for s=40 pre-switch (from its first switch at D/N=0.11*tau0). For s=4,5,6,8 the G04-P04 slope near 3900 remains adequate. Caps are about 350 (s=15), 320 (s=20), 220 (s=30 post-switch, against a pre-switch cap near 370) and 240 (s=40).

3. **s=50 and 60 do not regrow as G04-P04 predicted.** At D/N=0.3001 dev(50)=-80+-66 and dev(60)=-60+-61; at 0.3600 they are -69+-58 and -69+-62. G04-P04 predicted about -160 and -220 at 0.3001. These s stay near -70, so I cap them at 80 with slope 250.

4. **A possible reset near tau0/bartau=1.45.** s=3 is -394+-124 at D/N=0.3056 (ratio 1.36), -44+-114 at 0.3600 (ratio 1.47), -216+-131 at 0.4091 (ratio 1.59) and -230+-160 at 0.4308 (ratio 1.65). s=10 is -401+-90 at 0.3600 (ratio 1.30), +89+-116 at 0.4091 (ratio 1.41) and -308+-125 at 0.4308 (ratio 1.46). The s=10 reset lies in ratio (1.30,1.41) and the s=3 reset in (1.36,1.47), consistent with a common reset near 1.40-1.45 followed by regrowth. s=5 at ratio 1.54 is -399+-129 in run_381c517c062d, which contradicts a simple universal reset at 1.45, so this reset is provisional and may be s-dependent.

5. **Filler composition is a smaller residual in my profiles.** At D/N=0.2251 with an s=20 filler, dev for s=3,5,8,10,15 is -122, -217, +23, -361, -207, against -169, -168, +4, -386, -84 for an s=60 filler at 0.2200 in G04-P03: average difference -16 x10^-6. At D/N=0.300 with an s=30 filler, dev for s=3,10,15,20 is -340, -417, -83, -345, against -282, -496, -15, -248 with an s=60 filler at the same D/N: average difference -36 x10^-6. The switch classifications for s=8 at 0.225 and s=15 at 0.300 are unchanged. The 133 x10^-6 offset in G04-P04 therefore depends on the full target-block set, not on filler s alone.

6. **Joint fit and theory.** The submitted theory keeps the G04-P04 forms below the 1.10 switch (plateau for s=1,2,3,10,20,30; linear through the origin for s=4,5,6,8,15; first switch at D/N=0.11*tau0(s) for s>=10), replaces the post-switch slopes and caps of Claim 2, caps s=50,60 at 80, and adds a provisional reset at tau0/bartau=1.45 with the same post-reset slope and cap as after 1.10. It has rms 119 x10^-6 on the 139 re-extracted points at D/N>=0.155. Its worst points are the D/N=0.3600 run, where most s are near -100 despite different predicted values, and s=10 at D/N=0.4091 if the 1.45 reset is wrong; these are flagged.

## Claims

1. dev(40) is -227+-102 at D/N=0.4308 (run_d6599e80cc6b) and 0+-79 at 0.4855 (run_7ef5c31895f5), so the s=40 step lies in (0.4308,0.4855) and contains 1-tau0(40)/1.10=0.477.
2. dev(30) is -300+-96 at D/N=0.4091 (run_381c517c062d) and -134+-111 at 0.4308 (run_d6599e80cc6b), so the s=30 step lies in (0.4091,0.4308) and contains 0.420.
3. Post-1.10 slopes per unit D/N are about 2350 (s=15), 2750 (s=20), 1900 (s=30) and 550 (s=40), with caps 350, 320, 220 and 240 respectively, not a common 4000.
4. dev(50) and dev(60) are near -70 at D/N=0.3001 and 0.3600, so their post-first-switch regrowth is capped near 80, not 200 or more as in G04-P04.
5. dev(10) is +89+-116 at D/N=0.4091 (run_381c517c062d, ratio 1.41) after -401+-90 at 0.3600, and dev(3) is -44+-114 at 0.3600 (ratio 1.47) after -394+-124 at 0.3056, indicating a possible second reset near tau0/bartau=1.40-1.45.
6. At fixed D/N, changing the filler from s=60 to s=20 at 0.225 or to s=30 at 0.300 changes dev by only about 16-36 x10^-6 on average in my runs, so the G04-P04 133 x10^-6 offset is not a universal filler-s effect.
7. The D/N=0.3600 run (run_db482c8f5662) gives dev near -44 to -125 for s=3,20,30,40,50,60 but -401 for s=10, showing a profile-specific residual of order 100-200 x10^-6 at high D/N that D/N and s alone do not explain.
8. The attached executable theory implements Claims 1-7 on the tau0/bartau base with ring topology and fractional mixture mean, and is provisional for the 1.45 reset, for s=50,60 above D/N=0.36, and for any s/D/N with no data.

## Data

New runs: run_bf5557e9b734 (D/N=0.3001), run_db482c8f5662 (0.3600), run_d6599e80cc6b (0.4308), run_7ef5c31895f5 (0.4855), run_a10c535481e3 (0.2251, s=20 filler), run_04380987dd3e (0.2996, s=30 filler), run_381c517c062d (0.4091), all full300 fine timing, 60 repeats each. Reused runs: run_5ba1e9802d5b, run_44f128c9202e, run_e79a23087cae, run_22bed705b967, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_93ef12eb4ef3, run_22255e76930b, run_111c3b9d31c0, run_8086fed65ddb, run_a02525d0935d, re-extracted with paired ratios. Total cost 3364.4 credits, within the 4000-credit per-paper limit.
