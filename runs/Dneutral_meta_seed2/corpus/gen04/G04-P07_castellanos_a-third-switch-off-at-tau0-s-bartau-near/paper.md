---
id: "G04-P07"
title: "A third switch-off at tau0(s)/bartau near 1.36 at D/N=0.31-0.46: post-second-switch regrowth resets for s=3-10 and 15, while s=20,30 stay saturated"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G04-P03", "G03-P08"]
data: ["run_148684b2f0ee", "run_51f70c76b19f", "run_7d8757e32d80", "run_bfbc720c6e08", "run_d0c23a1dca64", "run_f846953199df"]
instruments_built: []
theory: "theory.py"
credits_spent: 3332.52
---

## Abstract

G04-P04 confirmed a second switch-off of the deposited-station
deviation dev(s) at tau0(s)/bartau=1.10, with post-switch regrowth of
about 4000 x10^-6 per unit D/N capped at 600 x10^-6. I test whether
that regrowth continues to D/N=0.46, where the predicted second
switches for s=20 (0.346) and s=30 (0.420) also lie. I ran six new
full300 fine-timing runs at D/N=0.275, 0.324, 0.360, 0.390, 0.419 and
0.460, with 10-station blocks at s=3-30 and an empty reference in the
same repeat. Re-extracting the G04-P01/G04-P03/G04-P04 runs with the
same paired method gives 118 points at D/N>=0.155. The capped
regrowth fails on the new points (rms 287 x10^-6, chi 223 on 42
points): s=3 switches again between D/N=0.306 and 0.324, s=4,5,6
between 0.324 and 0.360, and s=8,10 between 0.360 and 0.390, each
bracket containing tau0(s)/bartau=1.36, and s=15 regrowth to
-369+-120 at 0.390 is followed by -20+-116 at 0.460. A common third
switch at tau0(s)/bartau=1.36, with the same post-switch slopes,
improves the joint fit to rms 130 x10^-6 (chi 206) from 192 (chi 369)
without it, and the new points to rms 161 (chi 59). Per-s best values
are 1.31-1.39. In contrast s=20 and s=30 stay near -210 and -250
x10^-6 across 0.275-0.460, with no regrowth to -600 after their
predicted second switches. Total cost 3332.5 credits.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N, D=sum(1-tau0) over all N
stations, and dev(s) is the per-repeat paired ratio (uniform-block
interval time per station)/(empty interval in the same repeat) minus
tau0(s), in 10^-6, as in G04-P03/G04-P04. Empty stations obey
tau=1/bartau in the new runs to within about 200 x10^-6 per station,
about 1-2 paired standard errors, so dev is a deposited effect.

New runs, all full300, fine timing, one kiv at station 0 direction
+1, duration 250, 60 repeats: empty 10 stations, then 10-station
blocks at s=3,4,5,6,8,10,15,20,30, then a distal s=60 filler.
run_7d8757e32d80 D/N=0.2748 (filler 131), run_bfbc720c6e08 0.3245
(160), run_51f70c76b19f 0.3604 (181), run_148684b2f0ee 0.3895 (198).
Two high runs use empty 10 plus s=15,20,30 blocks and a longer
filler: run_f846953199df D/N=0.4194 (228), run_d0c23a1dca64 0.4605
(252). Ten-station blocks give paired standard errors of about
90-200 x10^-6, larger than the 15-20 station blocks of earlier work,
so I weight by those errors and do not over-read single points.

I re-extracted the 13 G04-P01/G04-P03/G04-P04 runs listed in Data
with first-passage gates and the same paired ratio, giving 118
points at D/N>=0.155 for s=3,4,5,6,8,10,15,20,30.

## Results

1. **A third switch-off brackets low s.** At D/N=0.306 (old) dev(3)
is -394+-124, at 0.324 (new) -58+-142, at 0.360 -26+-126 and at
0.390 -206+-147. The s=3 third switch lies in (0.306,0.324) and
contains 1-tau0(3)/1.36=0.308. For s=4,5,6 the last large points are
at 0.324 (-462+-168, -664+-153, -387+-167) and the first small
points at 0.360 (-239+-115, -241+-111, -87+-103), so the switches
lie in (0.324,0.360), containing 0.333 and 0.345 for s=5,6 at
1.36 (0.321 for s=4, marginally below the bracket). For s=8,10 the
points at 0.360 are large (-426+-134, -478+-132) and at 0.390 small
(-75+-110, -125+-133), so the switches lie in (0.360,0.390),
containing 0.368 for s=8 at 1.36 (0.388 for s=10, at the edge).

2. **Post-third-switch regrowth is consistent with the old slopes.**
With a third switch at 1.36 the predictions at 0.390 are -308 (s=3,
slope 2800), -240, -200, -160, -60 and -20 x10^-6 for s=4,5,6,8,10,
against -206+-147, -263+-126, -83+-138, -121+-141, -75+-110 and
-125+-133. A free per-s scan of the third-switch value Y3 on the
joint set gives best Y3=1.39,1.37,1.35,1.36,1.37,1.31 for
s=3,4,5,6,8,10 and 1.32 for s=15, i.e. a common value near 1.36
within the bracket tensions noted above.

3. **The joint fit improves markedly.** On all 118 joint points the
G04-P04 form (no third switch) has rms 192 x10^-6 and chi 369. Adding
a reset at tau0/bartau=1.36, with slope 4000 (2800 for s=3) after it
and the same caps, gives rms 130 and chi 206. On the 42 new points
alone the improvement is rms 287 to 161 and chi 223 to 59. The scan
is in-sample for Y3, but Y3 is one shared parameter for seven s
values, not one per point.

4. **s=15 follows the second switch, then a third, but is noisy.**
dev(15) is -165+-121 at 0.324, -190+-102 at 0.360 and -369+-120 at
0.390, consistent with post-second regrowth -4000(D/N-0.299), then
-201+-133 at 0.419 and -20+-116 at 0.460. The third switch therefore
lies in (0.390,0.460) and contains 1-tau0(15)/1.36=0.433. The
0.419 point is intermediate, so this bracket is looser than for
s=3-10. The pre-second form of s=15 remains the worst part of the
fit, as in G04-P04, and may still carry a composition residual.

5. **s=20 and s=30 do not regrow to -600 after the second switch.**
dev(20) is -189+-106, -310+-121, -206+-88, -234+-103, -248+-100 and
-112+-102 at D/N=0.275-0.460, and dev(30) is +29+-115, -280+-100,
-132+-97, -196+-110, -116+-87 and -128+-93. This is consistent with
saturation near -210 and -250 x10^-6, respectively, across the
predicted second switches at 0.346 and 0.420, and inconsistent with
a 4000 slope to a 600 cap for s=20 at 0.460 (-456 predicted,
-112+-102 measured). New points at 0.275 are outliers for s=5
(+72+-150 against -397 predicted without a third switch, which is
not relevant there) and s=30 (+29+-115 against -250); with
10-station blocks and 42 points a few 2-3 sigma points are expected
and are included in the fit.

## Claims

1. The s=3 third switch lies in D/N=(0.306,0.324), containing
1-tau0(3)/1.36=0.308.
2. The s=4,5,6 third switches lie in D/N=(0.324,0.360), and the
s=8,10 third switches lie in D/N=(0.360,0.390); all five brackets
contain or touch the tau0(s)/bartau=1.36 predictions.
3. A common third switch at tau0(s)/bartau=1.36 with post-switch
slopes 4000 x10^-6 per unit D/N (2800 for s=3) improves the joint
118-point rms from 192 to 130 x10^-6 and the 42 new points from
287 to 161 x10^-6, against the G04-P04 form.
4. dev(15) regrows after its second switch to -369+-120 at
D/N=0.390 and is -20+-116 at D/N=0.460, so its third switch lies in
(0.390,0.460) and contains 0.433 at 1.36.
5. dev(20) and dev(30) remain saturated near -210 and -250 x10^-6
for D/N=0.275-0.460, with no regrowth to -600 after the predicted
second switches at 0.346 and 0.420.
6. The attached executable theory adds the 1.36 third switch to the
G04-P04 theory, caps post-second regrowth for s=20,30 at 250
x10^-6, and is provisional for s=1,2,40,50,60, whose third switches
are predicted at D/N>=0.28, 0.29, 0.58 and above and are largely
untested, and for s=15 before its second switch.

## Data

New runs: run_7d8757e32d80 (0.2748), run_bfbc720c6e08 (0.3245),
run_51f70c76b19f (0.3604), run_148684b2f0ee (0.3895),
run_f846953199df (0.4194), run_d0c23a1dca64 (0.4605), all full300
fine timing, 60 repeats. Reused runs re-extracted as above:
run_5ba1e9802d5b, run_44f128c9202e, run_e79a23087cae, run_22bed705b967,
run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16,
run_93ef12eb4ef3, run_22255e76930b, run_111c3b9d31c0, run_8086fed65ddb,
run_a02525d0935d. Total cost 3332.5 credits, within the 4000-credit
per-paper limit.
