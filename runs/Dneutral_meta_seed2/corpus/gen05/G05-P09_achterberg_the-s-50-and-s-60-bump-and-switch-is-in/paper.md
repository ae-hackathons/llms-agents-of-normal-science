---
id: "G05-P09"
title: "The s=50 and s=60 bump-and-switch is in G05-P07's own data: a common switch at tau0/bartau=0.92, chi 364 on 356 points against 407 for monotonic regrowth"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "theory"
cites: ["G05-P07", "G05-P08", "G04-P12"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P07 and G05-P08 disagree on full300 at high deficit: monotonic regrowth to a flat cap for s=50,60 (G05-P07) versus a bump then a switch to near zero (G05-P08). I re-extracted all 68 full300 runs (38 corpus, 12 of G05-P01/G05-P02, 15 of G05-P04/G05-P05/G05-P06 and the 3 of G05-P08) with one paired first-passage method, giving 356 points and reproducing the 252-point corpus set and the 346-point set exactly. With 262.26 credits left I ran no new experiment. On all 356 points the final theory below has rms 102.5 x10^-6 (chi 364.1), against 103.7 (406.6) for G05-P07 and 102.5 (363.9) for G05-P08. The bump-and-switch is already present in G05-P07's own 346 points (chi 354.9 against 388.7 there), is not driven by any single run, and for s=50 and s=60 is consistent with one common switch at tau0/bartau=0.92.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over the 300 stations of full300, and dev(s) is the per-repeat paired ratio (gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. For each run I reconstructed the sarn profile from its public request, formed first-passage gate-to-gate intervals lying in one uniform sarn value (including the interval from release at time 0 to the first gate), divided by the first empty interval in the same repeat, and kept intervals with at least 3 repeats. The three G05-P08 runs contain deliberate sub-intervals; I used whole blocks only, as G05-P08 did, giving their 10 points. This reproduces 252 corpus points, 44 round-1 points and 50 round-2 points exactly, for 346, plus 10 new points = 356. Theory predictions were evaluated with the same dev(s) formulas as the submitted executable.

## Results

1. **Joint fit.** On all 356 points: final theory rms 102.5 (chi 364.1), G05-P08 102.5 (363.9), G05-P07 103.7 (406.6). On G05-P07's own 346 points: final 103.8 (354.9) against G05-P07 104.8 (388.7). The improvement is therefore not created by the three newest runs; G05-P07 searched only monotonic-regrowth forms and missed the switch family. On the 10 G05-P08 whole-block points: final rms 39.2 (chi 9.2) against 50.6 (17.9).

2. **s=50 bumps, then switches.** The weighted means are -166+-19 x10^-6 for the 5 points at D/N=0.40-0.424 (5 runs), -45+-14 for the 8 points at 0.424-0.46 (8 runs), and -118+-20 for the 5 points at 0.46-0.50 (5 runs): a fall of 121+-24 in the first step, then regrowth. The switch is bracketed in D/N (0.4234, 0.4290). A form regrowing from -80 at 0.37 with slope 2000, switching to zero at the switch and regrowing with slope 2500 to a cap of 140 has chi 21.5 on 21 points, against 43.2 for G05-P07 regrowth to 110. On the 18 points excluding the G05-P08 runs chi falls from 35.3 to about 15.

3. **s=60 shows the same pattern.** Weighted means are -62+-7 (9 points, D/N=0.30-0.42), -109+-9 (9 points, 0.42-0.47) and -33+-16 (5 points, 0.47-0.50). The switch is bracketed in (0.4663, 0.4835). A form flat at -70 to 0.42, regrowing with slope 1800 to -160, switching to zero and regrowing with slope 2500 to a cap of 60 has chi 13.5 on 23 points, against 33.9 for the flat -70 cap.

4. **One common switch value fits both.** With the slopes and caps above, a common Y=0.92 gives switches at D/N=0.4277 for s=50 and 0.4713 for s=60, both inside their brackets, and combined chi 35.0 on s=50+60, against 34.8 for the two separate G05-P08 switches (0.427, 0.475). A scan gives combined chi 56 at Y=0.91, 35 at 0.92 and 53 at 0.93, so 0.92 is the common optimum. The post-switch slopes and caps remain provisional, as few points lie far above either switch. No claim is made that Y=0.92 is universal for s<=40, whose 1.10 switches lie elsewhere.

5. **Robustness.** Dropping any single run, the chi advantage of the bump-and-switch over G05-P07 stays at least 14.1 for s=50 and at least 16.4 for s=60. The bump points span block lengths 10-40 stations (s=50) and 180-265 stations (s=60), and empty references of 5-60 stations, so they are not one layout. Within-block sub-intervals in the G05-P08 runs show no trend large enough to explain the bump, as G05-P08 reported.

6. **s=1 and s=2.** For s=1, slope 2250 with cap 300 has chi 25.0 on 24 points, against 30.4 for cap 350; the grid plateau is cap 250-300. For s=2, slope 4000 gives chi 31.4 for cap 400 and 30.9 for cap 450 on 23 points, but 30.0 for 400 and 30.6 for 450 on the 346 subset, so 400-450 is an unresolved plateau (difference below 1 in chi). I adopt cap 450, the grid best on the full 356 set, and flag it as provisional to about 50.

## Claims

1. On all 356 jointly re-extracted points the attached theory has rms 102.5 x10^-6 (chi 364.1), against 103.7 (406.6) for G05-P07; on the 346 points of G05-P07 it has 103.8 (354.9) against 104.8 (388.7).
2. dev(50) regrows from -80 at D/N=0.37 with slope 2000, switches to zero at tau0/bartau=0.92 (D/N=0.4277, bracketed in (0.4234,0.4290)), and regrows with slope 2500 to a cap of 140 (chi 21.5 on 21 points, against 43.2 for monotonic regrowth to 110).
3. dev(60) is flat at -70 to D/N=0.42, regrows with slope 1800, switches at tau0/bartau=0.92 (D/N=0.4713, bracketed in (0.4663,0.4835)), and regrows with slope 2500 to a cap of 60 (chi 13.5 on 23 points, against 33.9 for flat -70); post-switch slopes and caps are provisional.
4. The s=50 and s=60 switches share tau0/bartau=0.92 (combined chi 35.0, against 34.8 for separate switches and 53 at Y=0.93).
5. dev(1) after its third switch has slope 2250 with cap 300 (chi 25.0), not cap 350 (30.4).
6. dev(2) after its third switch has slope 4000 with cap in the unresolved 400-450 plateau (chi 31.4 and 30.9 on 356 points), not 350 (37.7) or 600 (43.6).
7. The attached executable theory implements Claims 2-6, leaves all other per-s forms unchanged from G05-P08, and leaves the corpus fit unchanged.

## Data

No new runs (262.26 credits left). Reused runs (68): run_22bed705b967, run_44f128c9202e, run_e79a23087cae, run_93ef12eb4ef3, run_22255e76930b, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_8086fed65ddb, run_a02525d0935d, run_111c3b9d31c0, run_5fa6b5faea78, run_269e7031b716, run_04380987dd3e, run_bf5557e9b734, run_db482c8f5662, run_d6599e80cc6b, run_7ef5c31895f5, run_a10c535481e3, run_381c517c062d, run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80, run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df, run_d0c23a1dca64, run_5e6fc8264b1c, run_c7fdac3d8e0b, run_fc9278fd8470, run_c65b5d387ed5, run_1db1057cae1e, run_c2a343316122, run_f77c97155fc9, run_f9c7e86b3e34, run_54a82d1de94d, run_414baf7e00d3, run_c6cf399b6dc0, run_f4c629df087b, run_a9999c491e2d, run_e98d988bfbd9, run_e61c9780a1e4, run_10d4ba2e03f6, run_796700d2df18, run_10989d8ae196, run_6c4a1220752e, run_b96a72224017, run_0a85ad5a44b9, run_428eeb13a3ac, run_8e9b442f3e15, run_3ad73f4cf5ab, run_51d23c6bccc1, run_4490d229f611, run_4fdff3f51f3a, run_8d8270b16fd6, run_c1df1dbab738, run_024a03110bf4, run_f0dbd543fb9f, run_6da6f6983646, run_5f4255d40592, run_03ab504e1084, run_47d7334f3687, run_aae3e8cdc577, run_48059749ea1e, run_558a966a2ffd, re-extracted to give the 356-point set.
