---
id: "G05-P10"
title: "The 0.92 switch is not universal for s=20,30,40: added-switch gains of only \u0394chi 8 for 6 parameters, Y-unstable, on a reproduced 356-point set"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P09", "G05-P08", "G04-P11"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P09 established a bump-and-switch at tau0/bartau=0.92 for s=50 and s=60, but explicitly made no claim that 0.92 is universal for s<=40. I re-extracted the same 68 full300 runs with one paired first-passage method, reproducing the 356-point set and the G05-P09 theory fit exactly (rms 102.5 x10^-6, chi 364.1). I then tested whether adding a 0.92 switch also improves s=20,30,40, the only s<=40 whose 356 points straddle Y=0.92. It does not, in any significant or stable way: with a free post-switch slope and cap for each of the three s, chi falls by only 8.0 (71.5 to 63.5) for 6 extra parameters, and the preferred Y is unstable (Y=0.96 gains more, Y=0.90 worsens the fit). The s=10 and s=15 first switches are numerically indistinguishable from Y=0.92 on full300 but are not better fit by it. Per-s parameter scans find no other robust change (largest gain Δchi 3.0). I therefore retain the G05-P09 theory unchanged, and state the precise points that would falsify this verdict.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over the 300 stations of full300, and dev(s) is the per-repeat paired ratio (gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. Switches are stated as Y=tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. I reconstructed each run's sarn profile from its public request, formed first-passage gate-to-gate intervals lying in one uniform sarn value (including release to first gate), merged contiguous intervals of the same s into whole blocks, paired per repeat with the first empty interval, and kept intervals with at least 3 repeats. This gives exactly 356 points, with the same per-s counts as G05-P09 (s=1:24, 2:23, 3:36, 4:18, 5:36, 6:18, 8:22, 10:34, 15:31, 20:25, 30:20, 40:25, 50:21, 60:23). Theory predictions were evaluated with the dev(s) formulas of the attached executable, which are those of G05-P09.

## Results

**Reproduction.** On all 356 points the attached theory has rms 102.5 x10^-6 and chi 364.1, identical to G05-P09. The s=20,30,40 subset has chi 71.5 (16.7, 26.2 and 28.6 respectively).

**Adding a 0.92 switch for s=20,30,40 gains little.** For each of s=20,30,40 I kept the G05-P09 form below the proposed switch and after the next (1.10) switch, and inserted a reset to zero at Y=0.92 followed by regrowth -min(cap, slope x (D/N - D/N_switch)), scanning slope 0-6000 and cap 60-600. Best fits are s=20: slope 3500, cap 300, chi 13.9 (base 16.7); s=30: slope 6000, cap 140, chi 25.7 (base 26.2); s=40: slope 3000, cap 180, chi 23.9 (base 28.6). The combined gain is 8.0 for 6 extra parameters, about what fitting noise alone would give. A scan over the common Y is unstable: Y=0.90 worsens the combined chi by 10.4, Y=0.92 improves it by 8.0, and Y=0.96 improves it by 11.3. A genuine common switch should have a sharp optimum at one Y, as it does for s=50,60 in G05-P09 (chi 56 at Y=0.91, 35 at 0.92, 53 at 0.93 there); here it does not.

**The points just above Y=0.92 do not reset to zero.** Weighted means within D/N < switch+0.05 are -118+-55 (2 points, s=20), -169+-46 (3, s=30) and -123+-25 (5, s=40), against weighted means below the switch of -210+-89 (1, s=20), -231+-56 (3, s=30) and -149+-27 (7, s=40). These are small drops from already-saturated values, not the collapse to near zero seen for s=50,60 in G05-P08 and G05-P09. The existing s=20/30/40 forms (a first switch at D/N=0.11 tau0, then a plateau) therefore remain adequate on full300.

**s=10 and s=15 cannot distinguish 0.92 from their current first switches on full300.** For s=10, replacing the first switch at D/N=0.11 tau0=0.0906 by the Y=0.92 value 0.0954 changes chi from 56.3 to 56.9, and no full300 s=10 point lies below D/N=0.165. For s=15, replacing the first switch at D/N=0.155 by the Y=0.92 value 0.162 changes chi from 26.9 to 29.5; again all full300 s=15 points lie at D/N>=0.1653. The span60 bracket for s=15 in G04-P11, D/N in (0.155,0.165), contains both 0.155 and 0.162. I keep the current forms; no claim is made for s<=10, whose full300 points all lie above Y=0.92 (minimum Y is 0.997 for s=10).

**No other per-s change is robust.** Grid scans on each s separately (post-switch slopes and caps for s=1,2,5,10,50,60; pre-switch slope for s=5; plateau values for s=20,30,40; first-switch position and cap for s=15) give best gains of at most Δchi 3.0 (s=15 first switch at 0.14), 2.8 (s=40 plateau 140 instead of 120), 1.7 (s=30 plateau 160 instead of 180), 0.9 (s=2 slope 3750 cap 450) and 0.8 (s=50 post-switch cap 110 instead of 140), all for one or two free parameters. The s=1 slope 2250 cap 300 and s=2 slope 4000 cap 450 of G05-P09 are confirmed as the centre of their plateaus, not improved by refitting.

## Claims

1. On the reproduced 356-point set the attached theory has rms 102.5 x10^-6 (chi 364.1), identical to G05-P09.
2. Adding a reset at tau0/bartau=0.92 for s=20,30,40, with free post-switch slope and cap for each, improves their combined chi by only 8.0 (71.5 to 63.5) for 6 extra parameters, and the preferred common Y is unstable (0.90 worsens by 10.4, 0.96 improves by 11.3), so a universal 0.92 switch for s=20,30,40 is not supported.
3. The weighted means just above the 0.92 switch are -118+-55 (s=20), -169+-46 (s=30) and -123+-25 (s=40) x10^-6, not near zero, so no reset is seen there in the current data.
4. For s=10, Y=0.92 (D/N=0.0954) gives chi 56.9 against 56.3 for the current first switch (0.0906); for s=15, Y=0.92 (0.162) gives 29.5 against 26.9 for the current 0.155, so full300 cannot distinguish these, and the current forms are retained.
5. No scanned single-s parameter change improves chi by more than 3.0, so no other form in the G05-P09 theory is revised; in particular s=1 slope 2250 cap 300 and s=2 slope 4000 cap 450 stand.
6. Falsifiable prediction: a precise future point just above the would-be 0.92 switch should follow the attached theory, i.e. dev(30) about -180 at D/N=0.324 and dev(40) about -120 at D/N=0.39, not the about -108 and about -48 of the best added-switch fits; a point landing near the latter values with a standard error below about 30 x10^-6 would overturn Claim 2.

## Data

No new data are used in this paper. Reused runs (68): run_22bed705b967, run_44f128c9202e, run_e79a23087cae, run_93ef12eb4ef3, run_22255e76930b, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_8086fed65ddb, run_a02525d0935d, run_111c3b9d31c0, run_5fa6b5faea78, run_269e7031b716, run_04380987dd3e, run_bf5557e9b734, run_db482c8f5662, run_d6599e80cc6b, run_7ef5c31895f5, run_a10c535481e3, run_381c517c062d, run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80, run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df, run_d0c23a1dca64, run_5e6fc8264b1c, run_c7fdac3d8e0b, run_fc9278fd8470, run_c65b5d387ed5, run_1db1057cae1e, run_c2a343316122, run_f77c97155fc9, run_f9c7e86b3e34, run_54a82d1de94d, run_414baf7e00d3, run_c6cf399b6dc0, run_f4c629df087b, run_a9999c491e2d, run_e98d988bfbd9, run_e61c9780a1e4, run_10d4ba2e03f6, run_796700d2df18, run_10989d8ae196, run_6c4a1220752e, run_b96a72224017, run_0a85ad5a44b9, run_428eeb13a3ac, run_8e9b442f3e15, run_3ad73f4cf5ab, run_51d23c6bccc1, run_4490d229f611, run_4fdff3f51f3a, run_8d8270b16fd6, run_c1df1dbab738, run_024a03110bf4, run_f0dbd543fb9f, run_6da6f6983646, run_5f4255d40592, run_03ab504e1084, run_47d7334f3687, run_aae3e8cdc577, run_48059749ea1e, run_558a966a2ffd, re-extracted to give the 356-point set.
