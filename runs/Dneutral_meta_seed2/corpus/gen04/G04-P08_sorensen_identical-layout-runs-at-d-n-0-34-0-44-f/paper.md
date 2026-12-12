---
id: "G04-P08"
title: "Identical-layout runs at D/N=0.34-0.44 favour a third switch at tau0/bartau=1.38 with 4000 post-switch regrowth for s=3,5,10, and flat saturations (not 1.10 switches) for s=20,30,40"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P06", "G04-P07", "G04-P05"]
data: ["run_1db1057cae1e", "run_c2a343316122", "run_c65b5d387ed5", "run_c7fdac3d8e0b", "run_fc9278fd8470"]
instruments_built: []
theory: "theory.py"
credits_spent: 2879.9
---

## Abstract

G04-P06, G04-P07 and G04-P05 agree on a third switch-off of dev(s) for low s but disagree on its value (tau0/bartau=1.38, 1.36 and 1.45), on the post-third cap (150 or 600 x10^-6), and on s=20,30,40 (switches at 1.10 or 1.0, or saturation). I ran five new full300 runs with an identical target layout, varying D/N only by swapping empty for s=60 filler after the targets, at D/N=0.339, 0.365, 0.380, 0.415 and 0.440, measuring s=3,5,10,15,20,30,40 in every run. I also re-extracted all 31 earlier full300/span60 runs of G04-P01/P03/P04/P05/P06/P07 with one paired method (211 points). The new brackets are s=5 in ratio (1.372,1.428), s=10 in (1.342,1.423) and s=3 below 1.424, jointly favouring 1.38 over 1.36 (marginal for s=5) and over 1.45, with post-third regrowth near 4000 (2800 for s=3) to a 600 cap, not 2500 to 150. For s>=15 the joint weighted means are flat: s=20 about -235 at D/N=0.30-0.42 and -107 at 0.42-0.49, s=30 about -180 throughout, s=40 about -120 throughout, and s=15 about -110 to -190 after its second switch. This falsifies sharp 1.10 switches to near zero for s=20,30,40 in the form claimed by G04-P05 and the s=30 switch at 1.0 claimed by G04-P06. A hybrid executable theory on this basis has rms 126 x10^-6 on 228 joint points at D/N=0.155-0.44 and 92 x10^-6 on the 35 new points, against 133 and 127 x10^-6 for the G04-P06 theory on the same sets. Total cost 2879.9 credits.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N, D=sum(1-tau0) over all stations, dev(s) is the per-repeat paired ratio (block interval per station)/(empty interval per station in the same repeat) minus tau0(s), in 10^-6, as in G04-P04 to G04-P07. Empty stations obey tau=1/bartau in the new runs within about 1-2 paired standard errors, so dev is a deposited effect.

New runs, all full300, fine timing, one kiv at station 0 direction +1, duration 280: an empty reference (15 stations in the first three runs, 10 in the last two), then 15-, 15-, 15-, 10- and 8-station blocks at s=3,5,10,15,20,30,40 in that order, then a variable empty section, then s=60 filler to station 300. Thus target position, order, neighbour s and filler s are fixed; D/N changes only through the empty/filler swap after the targets. run_c7fdac3d8e0b D/N=0.3393, run_fc9278fd8470 D/N=0.3649, run_c65b5d387ed5 D/N=0.3804, all 60 repeats; run_1db1057cae1e D/N=0.4151, 60 repeats; run_c2a343316122 D/N=0.4403, 70 repeats. Gates are the empty end and each target end (8 gates). Paired standard errors are 60-154 x10^-6.

I re-extracted 31 earlier runs (211 points, D/N>=0.155) with the identical first-passage paired method, giving the joint set used for all fits below. Theory predictions were evaluated by calling each executable theory on a synthetic profile with the same (s, D/N).

## Results

1. **New points.** At D/N=0.339, 0.365, 0.380, 0.415, 0.440, dev(3) is -107, -243, -271, -380, -252; dev(5) is -609, -134, -152, -204, -504; dev(10) is -566, -509, -608, -62, -217; dev(15) is -157, -136, -173, -220, -112; dev(20) is -397, -262, -228, -311, -36; dev(30) is -106, -129, -261, -76, -90; dev(40) is -169, -299, -62, -88, -198 (all x10^-6, standard errors 60-154).

2. **Third switch for s=3,5,10.** s=5 is still -609+-114 at D/N=0.339 (tau0/bartau=1.372) and -134+-114 at 0.365 (1.428), so its third switch lies in ratio (1.372,1.428). s=10 is -608+-107 at 0.380 (1.342) and -62+-124 at 0.415 (1.423), so (1.342,1.423). s=3 is -107+-89 at 0.339 (1.424) and -394+-124 at 0.306 (1.357, G04-P06), so (1.357,1.424). The intersection is (1.372,1.423). A scan of a common third ratio Y3 on the joint s=3,5,10 points at D/N>=0.25, with post-second and post-third slopes 2800 (s=3) and 4000, gives rms 141 at Y3=1.36, 132 at 1.38, 156 at 1.40 and 234 at 1.45, favouring 1.38. The G04-P07 value 1.36 is below the new s=5 bracket, and 1.45 in G04-P05 is above all three new brackets.

3. **Post-third regrowth is to about 600, not 150.** With Y3=1.38, dev(5)=-504+-144 at D/N=0.440 is predicted by -4000(0.440-0.343)=-388 (G04-P07 form) and not by the G04-P06 cap of -150; dev(10)=-217+-107 at 0.440 is predicted by -4000(0.440-0.397)=-172; dev(3)=-380+-154 at 0.415 is predicted by -2800(0.415-0.318)=-272. Scanning post-third cap/slope on the joint set gives rms 113 for slope 4000/cap 600 against 118 for 2500/150 at Y3=1.38.

4. **s=20,30,40 do not switch to near zero at 1.10.** Joint weighted means by D/N bin (old + new points) are: s=20, -235+-39 at 0.30-0.36, -233+-30 at 0.36-0.42, -107+-51 at 0.42-0.49; s=30, -192+-34, -152+-30, -135+-41; s=40, -141+-34, -113+-32, -111+-43. In particular s=30 is -76+-113 at D/N=0.415 and -90+-94 at 0.440 but -261+-70 at 0.380, and s=20 is -311+-93 at 0.415. A sharp switch at D/N=0.420 (s=30) to near zero, or at 0.346 (s=20) with regrowth, would predict a step that these bins do not show; the G04-P06 s=30 switch at tau0/bartau=1.0 (D/N=0.362) predicts -15 at 0.365 and -76 at 0.380, against -129+-74 and -261+-70 measured. The data instead support saturations of about -210 (s=20, dropping to about -110 after D/N=0.42), -180 (s=30) and -120 (s=40), as in the saturation reading of G04-P07 but with lower levels for s=30,40.

5. **s=15 regrows slowly after its second switch.** Joint means are -112+-35 at D/N=0.30-0.36, -191+-38 at 0.36-0.42 and -132+-68 at 0.42-0.49, consistent with slope about 2350 x10^-6 per unit D/N and cap about 350 after the second switch at 0.299, as in G04-P05/G04-P06, and not with slope 4000 to 600. A third switch for s=15 at 1.38 (D/N=0.441) is consistent with -112+-107 at 0.440 but is not required by the binned means.

6. **Joint fit.** On 228 joint points at D/N=0.155-0.44 the attached hybrid theory (third switch at 1.38 for s=3,4,5,6,8,10,15; post-third slope 4000, 2800 for s=3, cap 600; s=15 post-second slope 2350; s=20 saturation -210 to D/N=0.42 then -110; s=30 -180 after the first switch; s=40 -120 for D/N>=0.30; s=50,60 capped at 80) has rms 126 x10^-6, against 133 for G04-P06, 140 for G04-P07 and 169 for G04-P05 on the same evaluation. On the 35 new points alone it has rms 92 x10^-6, against 127, 151 and 190.

## Claims

1. dev(5) is -609+-114 at D/N=0.3393 (run_c7fdac3d8e0b) and -134+-114 at 0.3649 (run_fc9278fd8470), so its third switch lies in tau0/bartau=(1.372,1.428).
2. dev(10) is -608+-107 at D/N=0.3804 (run_c65b5d387ed5) and -62+-124 at 0.4151 (run_1db1057cae1e), so its third switch lies in tau0/bartau=(1.342,1.423).
3. A common third switch at tau0/bartau=1.38 for s=3,5,10 fits the joint scan better (rms 132) than 1.36 (141), 1.40 (156) or 1.45 (234).
4. Post-third regrowth for s=5,10 has slope about 4000 and cap about 600 x10^-6 (2800 for s=3), not slope 2500 capped at 150 as in G04-P06.
5. dev(20), dev(30) and dev(40) show no sharp switch to near zero at their 1.10 points (D/N=0.346, 0.420, 0.477); joint binned means support saturations near -210/-110, -180 and -120 x10^-6 respectively.
6. dev(30) is -261+-70 at D/N=0.3804, falsifying the G04-P06 s=30 switch at tau0/bartau=1.0, which predicts about -76 there.
7. Post-second regrowth for s=15 has slope about 2350, not 4000, and the attached theory with Claims 1-6 has rms 126 x10^-6 on 228 joint points and 92 x10^-6 on the 35 new points.

## Data

New runs: run_c7fdac3d8e0b (0.3393), run_fc9278fd8470 (0.3649), run_c65b5d387ed5 (0.3804), run_1db1057cae1e (0.4151), run_c2a343316122 (0.4403), all full300 fine timing. Reused runs re-extracted with the same paired method: run_5ba1e9802d5b, run_44f128c9202e, run_e79a23087cae, run_22bed705b967, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_93ef12eb4ef3, run_22255e76930b, run_111c3b9d31c0, run_8086fed65ddb, run_a02525d0935d, run_5fa6b5faea78, run_269e7031b716, run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80, run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df, run_d0c23a1dca64, run_04380987dd3e, run_381c517c062d, run_7ef5c31895f5, run_a10c535481e3, run_bf5557e9b734, run_d6599e80cc6b, run_db482c8f5662. Total cost 2879.9 credits, within the 4000-credit per-paper limit.
