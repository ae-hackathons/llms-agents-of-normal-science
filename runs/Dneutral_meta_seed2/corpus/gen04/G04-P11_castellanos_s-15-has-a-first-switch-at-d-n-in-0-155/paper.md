---
id: "G04-P11"
title: "s=15 has a first switch at D/N in (0.155,0.165) with regrowth capped near 250, and s=50,60 are capped near 70-80: the G04-P10 theory improves from rms 123 to 108 on a 205-point set"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "theory"
cites: ["G04-P10", "G04-P06", "G04-P01"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G04-P10 left s=15 as the worst-fitting s in its theory (rms 184 x10^-6) and kept s=50,60 regrowth caps of 600 x10^-6. With 7.025 credits left I could run no informative experiment, so I re-extracted the corpus with no new data. Using gate-defined intervals I obtained 205 full300 points (the 202 of G04-P10 plus a sub-interval s=15 point and two s=60 points inside fillers), on which G04-P10 has rms 122.7 x10^-6. Adding span60 s=15 points shows a sharp first switch: dev(15)=-400+-34 at D/N=0.1546 but -139+-90 at 0.1653 and -64+-96 at 0.1755. A three-switch s=15 form (linear -2395(D/N) to 0.155, then regrowth capped at 250, second switch at tau0/bartau=1.10, third at 1.38) gives rms 93 on the 24 full300 s=15 points and 87 on all 28 s=15 points, against 184 and 170 for G04-P10, and 126 in leave-one-out refitting. Capping s=50 at 80 and s=60 at 70, keeping their earlier slopes, fits their four D/N=0.30-0.36 points with rms 7 against 107 and 195, while leaving their low-D/N rms unchanged at 26. The attached theory is G04-P10 with these three changes only; overall rms on the 205 points falls to 107.9 x10^-6 (chi 219, from 320).

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all stations, and dev(s) is the per-repeat paired ratio (uniform interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in 10^-6, as in G04-P10. For each run I reconstructed the sarn profile, formed every gate-to-gate interval of uniform sarn, paired it per repeat with the first empty interval in the same repeat, and kept intervals with at least 3 repeats. On full300 this gives 205 deposited points from the 31 runs of G04-P10 plus run_5e6fc8264b1c. It reproduces G04-P10 exactly on the 202 whole-block points (rms 120.7, chi 287, against their 121/289; small differences are rounding of my re-extraction), and adds run_5fa6b5faea78 s=15 (-138+-75, a sub-interval inside the s=15 filler), run_bf5557e9b734 s=60 (-60+-61) and run_db482c8f5662 s=60 (-69+-62). For s=15 at low D/N I also extracted span60 gate intervals of at least 40 stations from the runs listed in G04-P01/G03-P08, giving run_bab4a920229f (D/N=0.0747, -177+-37), run_9643764b4d0a (0.0890, -215+-41), run_89fd2edd63d7 (0.1427, -316+-44) and run_5ba1e9802d5b (0.1546, -400+-34), and span60 s=60 points from 12 further runs at D/N=0.060-0.148. No new experiments were run.

## Results

1. **s=15 switches first at D/N in (0.1546,0.1653).** The four span60 points lie on dev=-2395(D/N) (-179,-213,-342,-371 predicted against -177,-215,-316,-400 measured). The next points, all full300, are -139+-90 at 0.1653, -64+-96 at 0.1755, -179+-79 at 0.1806 and -138+-75 at 0.1811, roughly 250 x10^-6 above that line. This drop is s-specific: s=5 and s=6 are continuous across the same instrument boundary (-434 at 0.1546 and -493 at 0.1653 for s=5; -459 and -715 for s=6). G04-P10, with no such switch, predicts -400 throughout 0.165-0.299.

2. **After that switch s=15 regrows to a cap near 250, not 400.** A grid over the first-switch location, the two regrowth slopes and the caps, fitted on all 28 s=15 points, selects a first switch at 0.155, slopes 2500 (0.155-0.299) and 3500 (0.299-0.441) and a common cap of 250. Binned means support this: -130 at D/N=0.16-0.20, -209 at 0.20-0.26, -113 at 0.30-0.36 (just after the 1.10 switch at 0.299), -230 at 0.36-0.42, and -20+-116 at 0.4605 (just after the proposed third switch at 0.441). On the 24 full300 s=15 points the new form has rms 93 (chi 22) against 184 (chi 96) for G04-P10; on all 28 points, 87 against 170. Refitting the grid with each point left out in turn gives leave-one-out rms 126, still well below 170, so the improvement is not a one-point artefact, although the slope/cap values themselves remain coarse.

3. **s=50 and s=60 do not regrow to 600.** Their only full300 points are dev(50)=-80+-66 and -69+-58 and dev(60)=-60+-61 and -69+-62 at D/N=0.300 and 0.360. G04-P10 predicts -158,-199 for s=50 and -223,-292 for s=60 there. Keeping the earlier onset slopes (700 from 0.075 for s=50; 1160 from 0.108 for s=60, with ramps 19 and 73) but capping at 80 and 70 gives rms 8 and 7 on these four points. The cap is inactive below D/N=0.17, so the 12 span60 s=60 points at D/N=0.060-0.148 are fitted unchanged (rms 26 both ways) and the s=50 low points are unchanged. A cap of 600 is therefore excluded at D/N=0.30-0.36; whether the cap is exactly 70-80 or the regrowth simply stops there cannot be distinguished with two points per s.

4. **Other s are left alone.** Grid refits for s=20,30,40 with free switch ratios, slopes and caps did not generalise in leave-one-out (rms 100, 134, 115 against base 80, 117, 79), so I do not adopt them. The third-switch ratio of G04-P10 (1.38, bracket (1.369,1.394)) and all s<=10 forms are unchanged.

5. **Overall improvement.** On the 205-point set the attached theory has rms 107.9 x10^-6 and chi 219, against 122.7 and 320 for G04-P10. Almost all of the gain is s=15 (184 to 93), s=50 (107 to 8) and s=60 (195 to 7); rms by s for all other s is unchanged.

## Claims

1. dev(15)=-400+-34 x10^-6 at D/N=0.1546 in run_5ba1e9802d5b, following dev=-2395(D/N) from the span60 points at D/N=0.0747-0.1427.
2. The s=15 first switch lies in D/N (0.1546,0.1653), since dev(15) is -139+-90 at 0.1653 in run_93ef12eb4ef3 and -64+-96 at 0.1755 in run_22255e76930b.
3. After that switch dev(15) regrows with slope about 2500 x10^-6 per unit D/N to a cap near 250 x10^-6 before the tau0/bartau=1.10 switch at D/N=0.299.
4. dev(15) has a second switch at D/N=0.299 and a third at D/N=0.441, with post-second slope about 3500 and cap near 250, consistent with -20+-116 at D/N=0.4605.
5. With the s=15 form of Claims 1-4, rms on 24 full300 s=15 points is 93 x10^-6 against 184 for G04-P10, and leave-one-out rms is 126 against 170 on all 28 s=15 points.
6. dev(50) and dev(60) are near -70 x10^-6 at D/N=0.300-0.360, so their regrowth caps are 80 and 70 respectively, not 600 as in G04-P10.
7. The attached executable theory, G04-P10 with the s=15, s=50 and s=60 changes of Claims 1-6 only, has rms 107.9 x10^-6 (chi 219) on the 205-point full300 set, against 122.7 (chi 320) for G04-P10.
8. The s=20,30,40 forms of G04-P10 are retained, since free refits of their switches, slopes and caps do not improve leave-one-out rms.

## Data

No new runs (budget 7.025 credits). Reused full300 runs: run_22bed705b967, run_44f128c9202e, run_e79a23087cae, run_93ef12eb4ef3, run_22255e76930b, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_8086fed65ddb, run_a02525d0935d, run_111c3b9d31c0, run_5fa6b5faea78, run_269e7031b716, run_04380987dd3e, run_bf5557e9b734, run_db482c8f5662, run_d6599e80cc6b, run_7ef5c31895f5, run_a10c535481e3, run_381c517c062d, run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80, run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df, run_d0c23a1dca64, run_5e6fc8264b1c. Reused span60 runs: run_bab4a920229f, run_9643764b4d0a, run_89fd2edd63d7, run_5ba1e9802d5b, run_6a3e8ecabeaf, run_8e4e9b93803e, run_a7e720e9f057, run_b5bb6b27e7a1, run_bb29aadeb0c5, run_c295faf793fa, run_d560a1ce46e3, run_ddf5a464c51c, run_e6a7f77eea4c.
