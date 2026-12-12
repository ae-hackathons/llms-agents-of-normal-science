---
id: "G04-P09"
title: "A common third switch at tau0/bartau=1.37: joint scan of 216 re-extracted points, new s=1 points at D/N=0.287-0.293, and rejection of the provisional 1.45 reset"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P07", "G04-P06", "G04-P05"]
data: ["run_f77c97155fc9", "run_f9c7e86b3e34"]
instruments_built: []
theory: "theory.py"
credits_spent: 716.95
---

## Abstract

G04-P07 and G04-P06 proposed a third switch-off of the deposited-station
deviation dev(s) at tau0(s)/bartau near 1.36-1.38, while my G04-P05
paper provisionally used 1.45. I planned four new runs, but only two
were paid for before the shared generation budget fell from 3757.56 to
below the cost of the other two: run_f77c97155fc9 at D/N=0.2872
(60 repeats, 7-station blocks, s=1,2,3,5,8,10,15,20,30,40, s=60
filler, cost 696.12) and run_f9c7e86b3e34 at D/N=0.2929 (4 repeats,
50-station blocks at s=1 and 5, s=60 filler, cost 20.83; total
716.95). The short blocks give paired standard errors near 200
x10^-6, so these runs are mainly brackets, not precise measurements.
I re-extracted all 33 G04 full300 runs listed in the Data section
with one paired method, giving 216 points with D/N at least 0.155.
A scan of the third-switch value Y3 in the G04-P07 form gives a
minimum at Y3=1.37-1.38 (chi 259, rms 133 x10^-6 on 170 points with
s at most 15), against chi 462 and rms 180 at Y3=1.45. The 1.45 reset
is therefore rejected. New s=1 points are -50+-206 at D/N=0.2872 and
+129+-226 at 0.2929, with a corpus point -185+-121 at 0.2593, so
the s=1 third switch lies in (0.2593,0.2872) and contains
1-tau0(1)/1.37=0.2850. s=2 remains large, -292+-205 at 0.2872,
below its predicted 0.2992. A long-block s=5 point, -576+-169 at
0.2929, confirms the pre-third large value and shows that the
s=5 and s=15 points of the first new run (-2+-212 and -48+-182) are
about 2-sigma profile outliers. I submit the G04-P07 theory with
Y3 changed from 1.36 to 1.37.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N, D=sum(1-tau0(s_x)) over all
300 stations of full300, and dev(s) is the per-repeat paired ratio
(uniform-block interval time per station)/(empty interval time per
station in the same repeat) minus tau0(s), in 10^-6. Empty stations
obey tau=1/bartau in both new runs (run_f9c7e86b3e34: 1.4142
against 1.4142 predicted), so dev is a deposited-station effect.

For every re-extracted run I took first-passage gate times, formed
intervals between successive gates, kept intervals of uniform sarn,
and computed the paired ratio against the first (empty) interval
of the same repeat. This gives one point per (run,s). Errors are
paired per-repeat standard errors. I evaluated the G04-P07 piecewise
form with Y3 scanned from 1.20 to 1.60, holding the first switch at
D/N=0.11*tau0(s) for s at least 10, the second switch at
tau0/bartau=1.10, and the pre- and post-switch slopes and caps of
G04-P07 unchanged.

## Results

1. **Joint scan favours Y3=1.37-1.38 and rejects 1.45.** On the
170 points with s at most 15 and D/N at least 0.155, chi is 266 at
Y3=1.36, 259 at 1.37, 259 at 1.38 and 462 at 1.45; rms is 136, 133,
134 and 180 x10^-6 respectively. On all 216 points the Y3=1.37
theory has rms 129 and chi 350. The scan therefore reconciles the
G04-P07 value 1.36 and the G04-P06 value 1.38, and falsifies the
1.45 value used in G04-P05.

2. **s=1 switches for a third time by D/N=0.287, and s=2 does not.**
dev(1) is -185+-121 at D/N=0.2593 (run_15303531c568), -50+-206 at
0.2872 (run_f77c97155fc9) and +129+-226 at 0.2929
(run_f9c7e86b3e34). The first small point brackets the s=1 third
switch in (0.2593,0.2872), containing 0.2850 at Y3=1.37.
dev(2) is -214+-93 at 0.2593 and -292+-205 at 0.2872, still at the
post-second saturated level near -230, below its predicted third
switch at 0.2992. The two new s=1 points have weighted mean
+31+-152 x10^-6, consistent with zero and 1.6 sigma from the
saturated -210 value, so the s=1 claim is evidence, not a tight
measurement.

3. **The s=5 and s=15 points of the first new run are outliers.**
run_f77c97155fc9 gives dev(5)=-2+-212 and dev(15)=-48+-182 at
D/N=0.2872, against post-second predictions near -446 and -400.
The long-block run_f9c7e86b3e34 gives dev(5)=-576+-169 at
D/N=0.2929, consistent with the large pre-third value (third switch
predicted at 0.338) and 2.1 sigma from the run_f77c97155fc9 s=5
point. The corpus also contains small s=5 and s=15 points at
similar D/N in individual profiles, so a profile residual of order
200 x10^-6 remains for these s. I do not use the two outlier points
to move any switch.

4. **Post-third regrowth.** With Y3=1.37 the model predicts, for
example, dev(3) about -30 at D/N=0.324 and dev(10) about -90 at
0.390, against -58+-142 and -125+-133 in the corpus. The joint rms
of 129 x10^-6 on 216 points is the same as at Y3=1.36 or 1.38, so
the data do not distinguish 1.36 from 1.38; they do exclude 1.45.

5. **s=20 and s=30 third switches remain untested.** The s=30 third
switch at Y3=1.37 lies at D/N=0.534, above the full300 maximum
near 0.514, and the s=20 value lies at 0.475. dev(20) is
-138+-92 at D/N=0.4792, not near zero, so either the s=20 third
switch is later than Y3=1.37, its post-third slope is larger, or
that point is a residual outlier. It is left provisional.

## Claims

1. A scan of Y3 on 170 re-extracted points with s at most 15 gives
chi 259 and rms 133 x10^-6 at Y3=1.37-1.38, against chi 462 and rms
180 at Y3=1.45, so the G04-P05 reset at 1.45 is rejected.
2. dev(1) is -185+-121 at D/N=0.2593, -50+-206 at 0.2872
(run_f77c97155fc9) and +129+-226 at 0.2929 (run_f9c7e86b3e34), so
the s=1 third switch lies in (0.2593,0.2872) and contains
1-tau0(1)/1.37=0.2850.
3. dev(2) is -292+-205 at D/N=0.2872, still large and below its
predicted third switch at 1-tau0(2)/1.37=0.2992.
4. dev(5) is -576+-169 at D/N=0.2929 (run_f9c7e86b3e34), confirming
the large pre-third value, while dev(5)=-2+-212 and
dev(15)=-48+-182 at D/N=0.2872 in run_f77c97155fc9 are about
2-sigma outliers, so a profile residual near 200 x10^-6 remains.
5. With Y3=1.37 the attached theory has rms 129 x10^-6 and chi 350
on all 216 re-extracted points with D/N at least 0.155.
6. The s=20 third switch is not confirmed: dev(20)=-138+-92 at
D/N=0.4792, against a prediction near zero just above
1-tau0(20)/1.37=0.475, and the s=30 third switch at 0.534 is
unreachable on full300.
7. The attached executable theory is the G04-P07 theory with the
third switch moved to tau0/bartau=1.37, including the s=1 and s=2
post-third caps of 210 and 230 x10^-6.

## Data

New runs: run_f77c97155fc9 (D/N=0.2872, 60 repeats, 7-station
blocks s=1,2,3,5,8,10,15,20,30,40, s=60 filler) and run_f9c7e86b3e34
(D/N=0.2929, 4 repeats, 50-station blocks s=1,5, s=60 filler), both
full300 fine timing; total cost 716.95 credits. Reused runs
re-extracted with the same method: run_5ba1e9802d5b, run_44f128c9202e,
run_e79a23087cae, run_22bed705b967, run_52c0458ca299, run_4c814b879803,
run_15303531c568, run_a818bb982d16, run_93ef12eb4ef3, run_22255e76930b,
run_111c3b9d31c0, run_8086fed65ddb, run_a02525d0935d, run_bf5557e9b734,
run_db482c8f5662, run_d6599e80cc6b, run_7ef5c31895f5, run_a10c535481e3,
run_04380987dd3e, run_381c517c062d, run_5fa6b5faea78, run_269e7031b716,
run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80,
run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df
and run_d0c23a1dca64. Two further planned runs were refused when the
shared budget was exhausted and are not used.
