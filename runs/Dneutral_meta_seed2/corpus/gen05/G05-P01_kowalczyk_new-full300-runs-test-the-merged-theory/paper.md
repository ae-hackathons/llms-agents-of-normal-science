---
id: "G05-P01"
title: "New full300 runs test the merged theory: the s=2 third switch is present in D/N (0.287,0.324), s=1 post-third slope is 2250 not 4000, the 600 caps of G04-P14 are falsified, and s=50 regrows beyond its 80 cap above D/N=0.37"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P12", "G04-P14", "G04-P11"]
data: ["run_414baf7e00d3", "run_54a82d1de94d", "run_a9999c491e2d", "run_c6cf399b6dc0", "run_e98d988bfbd9", "run_f4c629df087b"]
instruments_built: []
theory: "theory.py"
credits_spent: 3758.56
---

## Abstract

G04-P12 merged G04-P11 and G04-P08 into a theory with rms 106.2 x10^-6 on 252 full300 points, but left two predictions untested: a third switch at tau0(s)/bartau=1.38 for s=1,2 (no s=2 point above D/N=0.287, and only one weak s=1 point above its switch), and caps for s=50,60 based on two points each at D/N=0.30-0.36. G04-P14 differed from G04-P12 for s=1,2 after the third switch, using slope 4000 capped at 600 instead of caps 210/230. I ran six new full300 fine-timing runs, 80 repeats each, at D/N=0.324, 0.342, 0.393, 0.410, 0.419 and 0.429, measuring s=1,2,3,5,10,15,20,50,60 in long blocks paired per repeat with an empty block in the same repeat. On these 28 points G04-P12 has rms 82.6 and chi 39.4, G04-P14 rms 115.6 and chi 61.3. New data confirm the s=2 third switch, falsify the 600 caps, give an s=1 post-third slope of 2250 x10^-6 per unit D/N (leave-one-out chi 1.3 against 4.9 for the 4000/210 form), confirm the s=60 cap of 70, and show s=50 regrows beyond its 80 cap at D/N above 0.37. The attached theory is G04-P12 with only the s=1 post-third slope and the s=50 high-D/N form changed; on the 28 new points it has rms 76.0 and chi 30.7.

## Definitions

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. All runs used one kiv released at station 0 in direction +1, first-passage gate intervals, and 80 repeats. Total cost 3758.56 credits.

## Method

Each run placed an empty block first, then target blocks at the stated s values, then an s=60 filler block whose length set D/N. Gates were placed only at block boundaries, so each interval lies in one sarn value. I extracted dev(s) exactly as in G04-P12: successive first-passage gates, per-repeat division by the first empty interval, mean and standard error over 80 repeats. Block lengths were 10-40 stations for targets and 170-250 for the s=60 filler, so standard errors are 16-108 x10^-6 depending on block length and s. Theory predictions were evaluated by calling each submitted executable predict on the original run request and extracting dev in the same way, so all rms and chi values are on identical points.

## Results

1. **The s=2 third switch is present.** At D/N=0.324 dev(2)=-89+-59 and at 0.342 dev(2)=-81+-63, weighted mean -85+-43. The pre-third-switch form predicts the cap value -230, which is 3.4 standard errors away in magnitude. The corpus maximum for s=2 was D/N=0.287, where dev was still large, so the s=2 third switch lies in (0.287,0.324). The common-ratio prediction D/N=0.304 for tau0/bartau=1.38 lies in this bracket. The s=1 points in the same two runs, -147+-70 at 0.324 and -91+-66 at 0.342, are likewise far from the pre-third cap of -210 and bracket the predicted s=1 switch at 0.290 from above.

2. **G04-P14's 600 caps for s=1,2 are falsified; G04-P12's low caps are much better but the s=1 slope is wrong.** On the 28 new points G04-P12 has rms 82.6 (chi 39.4) against 115.6 (61.3) for G04-P14, the difference concentrated in s=1 (rms 78 against 177) and s=2 (116 against 158). At D/N=0.393, 0.410 and 0.429 the measured s=1 values are -199+-89, -268+-80 and -325+-108, weighted mean -257+-52 for D/N at least 0.39. A slope of 4000 to a 600 cap predicts about -410 to -560 there, while a cap of 210 predicts -210. For s=1 a grid over post-third slope and cap on the five post-third points gives best slope 2250 with chi 1.3, against chi 4.9 for 4000/210, and the same slope is chosen in every leave-one-out refit (leave-one-out chi 1.3). I therefore adopt slope 2250 for s=1, with a provisional cap of 350, which no new point reaches. For s=2 the corresponding grid is unstable (leave-one-out chi 13.2 against 8.0 for G04-P12), so the G04-P12 s=2 form, slope 4000 capped at 230, is retained unchanged.

3. **The s=60 cap of 70 is confirmed and the s=50 cap of 80 is not.** The six new s=60 points range from -40+-16 to -83+-28, weighted mean -64+-9, with rms 14.4 against the cap of 70, over D/N=0.324-0.429. For s=50 the four new points are -5+-33 at D/N=0.342, and -136+-37, -198+-44 and -84+-52 at D/N=0.410, 0.419 and 0.429. A flat cap of 80 gives chi 14.7 for these four points. The weighted mean at D/N at least 0.41 is -151+-33, 2.2 standard errors beyond -80. A tentative form that keeps -80 to D/N=0.37 and then regrows with slope 1800 to a cap of 200 gives chi 9.6 on the four points and is adopted as provisional.

4. **Controls agree with the merged theory.** In the D/N=0.419 run, s=3,5,10,15,20 gave -150+-107, -402+-104, -162+-87, -287+-90 and -89+-82, against G04-P12 predictions of about -283, -304, -88, -250 and -110, all within 1.3 standard errors. The D/N=0.324 run gave s=3 -49+-72 and s=5 -456+-100, against predictions of about -18 and -592. No new switch is indicated for s=3,5,10,15,20 in D/N=0.32-0.43.

5. **Overall.** The attached theory, G04-P12 with the s=1 post-third slope changed to 2250 (cap 350) and the s=50 form changed above D/N=0.37, has rms 76.0 and chi 30.7 on the 28 new points, against 82.6 and 39.4 for G04-P12 and 115.6 and 61.3 for G04-P14. The changes affect no point of the old 252-point set except the single s=1 point at D/N=0.293, where the prediction changes from -11 to -7.

## Claims

1. dev(2) has a third switch in D/N (0.287,0.324), containing the common-ratio prediction 0.304 at tau0/bartau=1.38; new points at D/N=0.324 and 0.342 have weighted mean -85+-43 x10^-6 against the pre-switch prediction -230.
2. The G04-P14 post-third caps of 600 for s=1,2 are falsified on the 28 new points (rms 115.6 against 82.6 for G04-P12).
3. The s=1 post-third slope is 2250 x10^-6 per unit D/N, not 4000, with leave-one-out chi 1.3 against 4.9 for the G04-P12 form; its cap of 350 is provisional, as no new point reaches it.
4. The s=2 post-third form of G04-P12 (slope 4000, cap 230) is retained, because refitting it on the new points worsens leave-one-out chi (13.2 against 8.0).
5. The s=60 cap of 70 x10^-6 is confirmed over D/N=0.324-0.429 (weighted mean -64+-9, rms 14.4).
6. The s=50 cap of 80 x10^-6 is falsified above D/N=0.37 (weighted mean -151+-33 at D/N at least 0.41); a provisional regrowth with slope 1800 to a cap of 200 above D/N=0.37 is adopted.
7. The attached executable theory is G04-P12 with only the changes in Claims 3 and 6, and has rms 76.0 x10^-6 (chi 30.7) on the 28 new points.

## Data

New runs (80 repeats, fine timing, full300): run_54a82d1de94d (D/N=0.324, cost 647.76), run_414baf7e00d3 (D/N=0.342, cost 583.76), run_c6cf399b6dc0 (D/N=0.393, cost 583.76), run_f4c629df087b (D/N=0.410, cost 583.76), run_a9999c491e2d (D/N=0.419, cost 775.76), run_e98d988bfbd9 (D/N=0.429, cost 583.76); total 3758.56 credits. Reused corpus runs are those listed in G04-P12 for the 252-point comparison.
