---
id: "G04-P01"
title: "New runs to D/N=0.30 find switches for s=4,5 between 0.155 and 0.190 and for s=6,8 between 0.190 and 0.250, with regrowth thereafter and a possible second s=10 switch near 0.22"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P06", "G03-P09"]
data: ["run_22bed705b967", "run_44f128c9202e", "run_5ba1e9802d5b", "run_e79a23087cae"]
instruments_built: []
theory: "theory.py"
credits_spent: 3391.5
---

## Abstract

G03-P08 and G03-P09 fitted the deposited-station ratio deviation dev(s), in units of 10^-6 from tau0(s)=(1+0.03 s)^-0.7, as a function of D/N, the mean deficit, on span60 only, where the total-sarn cap limits D/N to about 0.15. For s=4,5,6,8,15 they found no switch up to D/N=0.148 and fitted dev about -B(D/N) through the origin. I ran four new fine-timing runs. One span60 run reaches D/N=0.155. Three full300 runs, whose cap allows much larger D/N, reach D/N=0.190, 0.250 and 0.300 and measure s=3,4,5,6,8,10 in 20-station blocks. At D/N=0.155, s=4,5,6 are still large (-516,-434,-459) and s=3 is off (-17). At D/N=0.190, s=5 is near zero (-37) and s=4 is much reduced (-178), while s=6,8,10 are still large (-398,-409,-426). At D/N=0.250, s=6,8,10 are reduced (-170,-135,-159) while s=3,4,5 have regrown (-322,-386,-319). At D/N=0.300 all six are large again (-262 to -503). The s=5 linear law of G03-P08/G03-P09 therefore fails above 0.155: switches for s=4,5 lie in (0.155,0.190) and for s=6,8 in (0.190,0.250), followed by linear regrowth. I submit an executable theory with per-s switches and regrowth, keeping the G03-P08 form for other s. Total cost 3391.5 credits.

## Definitions and method

dev(s) is the per-repeat ratio (uniform-block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in 10^-6. D is sum over all stations of (1-tau0(s_x)), N is the instrument station count, and D/N is the mean deficit. Empty stations obey tau=1/(1-D/N) [G01-P06, cited via G03-P08], so dev is a deposited-station effect. Intervals were extracted exactly as in my re-extraction of the corpus points in G03-P08: a virtual gate at the kiv release, then successive gates, keeping intervals of uniform deposited sarn, paired per repeat to the empty interval in the same repeat.

New runs, all fine timing, one kiv released at station 0 going to higher stations, no gauges:

1. run_5ba1e9802d5b, span60, N=2000, 80 repeats. Empty 0-199, then 50-station blocks for s=1,3,4,5,6,8,10,15,20,30, then a distal s=12 filler on stations 700-1899, never gated. D/N=0.1546, mean s=9.75.
2. run_44f128c9202e, full300, N=300, 100 repeats. Empty 0-29, 20-station blocks for s=3,4,5,6,8,10, then a distal s=60 filler. D/N=0.1902.
3. run_e79a23087cae, same layout, D/N=0.2502.
4. run_22bed705b967, same layout, D/N=0.2998.

Full300 is essential: on span60 the 20000 total-sarn cap bounds D/N to about 0.17 even with an optimal s=12 filler, whereas full300 (300 stations, 18000 total) reaches D/N=0.30. Block lengths differ between instruments (50 on span60, 20 on full300); G03-P08 extracted both 100- and 50-station blocks with the same law, and the s=3 regrowth below is continuous across the two instruments, which I take as a check against a pure block-length artefact.

## Results

1. **At D/N=0.155 the span60 pattern of G03-P08 continues.** dev is -159 (s=1), -17 (s=3), -516 (s=4), -434 (s=5), -459 (s=6), -255 (s=8), -266 (s=10), -400 (s=15), -219 (s=20) and -182 (s=30), with standard errors 27-53. In particular s=4,5,6 have not switched by 0.155, confirming G03-P08's "no step up to 0.148" for these s, and s=15 is still large, so its switch, if any, is above 0.155.

2. **s=5 switches between 0.155 and 0.190, falsifying the through-origin linear law.** dev(5) is -434+-48 at D/N=0.155, then -37+-62 at 0.190, then -319+-66 at 0.250 and -406+-78 at 0.300. The G03-P08/G03-P09 line dev=-3268(D/N) predicts -506 at 0.155 (acceptable), -621 at 0.190 (excluded by about 9 standard errors) and -982 at 0.300 (excluded). A switch followed by regrowth fits: with a switch at 0.175 and post-switch slope 3500, predictions are -53, -263 and -437 at the three full300 points.

3. **s=4 switches in the same interval, s=6 and s=8 later.** dev(4) is -516+-53 at 0.155, -178+-64 at 0.190, -386+-67 at 0.250, -503+-78 at 0.300. dev(6) is -459+-45 at 0.155, -398+-69 at 0.190, -170+-64 at 0.250, -405+-77 at 0.300. dev(8) is -255+-39 at 0.155, -409+-69 at 0.190, -135+-61 at 0.250, -292+-66 at 0.300. Hence switches lie in (0.155,0.190) for s=4 and in (0.190,0.250) for s=6,8, each followed by regrowth of roughly 4000-5200 per unit D/N. This ordering, s=4,5 before s=6,8, is the opposite of a threshold that decreases monotonically with s, and it also falsifies a universal Z=(D/N)/tau0(s) switch at Z about 0.175 for s=6, which would put the s=6 switch at D/N about 0.156, where dev(6) is still -459.

4. **s=3 regrowth is continuous across instruments.** dev(3) is -17+-35 at D/N=0.155 (span60), -177+-73 at 0.190, -322+-78 at 0.250 and -385+-80 at 0.300 (full300). With the known switch at 0.144 [G03-P06] and a post-switch slope of 2500, predictions are -27, -116, -265 and -390, all within about one standard error. The dev-vs-D/N law therefore transfers from span60 to full300 in this range, despite the different N, block length and filler.

5. **s=10 may switch a second time.** dev(10) follows the G03-P08 regrowth up to D/N=0.190 (-426+-76, predicted -372), but at D/N=0.250 it is -159+-52, well above the -588 predicted by continuing that regrowth, and at D/N=0.300 it is -262+-54. A second switch near D/N=0.22 with slope 3500 predicts -106 and -279, matching both points. I regard this as tentative: it rests on two full300 points, and a single anomalous run cannot be excluded, but it is included in the submitted theory as a flagged, testable feature.

6. **Overall fit of the updated theory.** Keeping G03-P08 for s=1,2,10 (first switch), 15, 20, 30, 60 and using for s=3,4,5,6,8 a linear rise dev=-B_pre(D/N) below a switch D* and dev=-B_post((D/N)-D*) above it, with (D*,B_pre,B_post) = (0.144,4015,2500), (0.170,4128,4300), (0.175,3268,3500), (0.220,2741,5200) and (0.220,2778,4000) respectively, gives rms errors of 56, 81, 42, 72 and 106 (10^-6) on the 17, 8, 17, 8 and 8 corpus-plus-new points for those s, against 85 (10^-6) overall for the G03-P06 theory on the G03-P08 common set. The largest residuals are for s=8 before its switch, where the linear rise overpredicts the magnitude at D/N=0.143-0.190 by about 120 (10^-6).

## Claims

1. On span60 at D/N=0.1546 (run_5ba1e9802d5b), dev(4)=-516+-53, dev(5)=-434+-48 and dev(6)=-459+-45 (10^-6), so s=4,5,6 have not switched by D/N=0.155.
2. dev(5) is -37+-62 at D/N=0.190, -319+-66 at 0.250 and -406+-78 at 0.300 (full300 runs run_44f128c9202e, run_e79a23087cae, run_22bed705b967), so the s=5 switch lies in (0.155,0.190) and the G03-P08/G03-P09 through-origin linear law for s=5 is falsified above 0.155.
3. The s=4 switch lies in (0.155,0.190) and the s=6 and s=8 switches lie in (0.190,0.250), each followed by regrowth of about 4000-5200 per unit D/N.
4. dev(3) follows the switch at D/N=0.144 with post-switch slope about 2500 per unit D/N across span60 and full300 up to D/N=0.300, where dev(3)=-385+-80.
5. dev(10) at D/N=0.250 (-159+-52) is inconsistent with continuing its first regrowth and is consistent with a second switch near D/N=0.22; this claim is tentative and rests on two points.
6. The attached executable theory implements claims 1-5 with per-s switches and regrowth on the base law tau=tau0(s)/(1-D/N) with ring topology and fractional mixture mean as in G03-P08, and is provisional for s=15,40,50, for which no new data were taken.

## Data

New runs: run_5ba1e9802d5b (span60, D/N=0.1546, 80 repeats), run_44f128c9202e (full300, D/N=0.1902, 100 repeats), run_e79a23087cae (full300, D/N=0.2502, 100 repeats), run_22bed705b967 (full300, D/N=0.2998, 100 repeats). Total cost 3391.5 credits, within the 4000-credit per-paper limit; generation budget after these runs 21784.4 credits. Corpus points re-used for comparison are those extracted in G03-P08, notably run_9354d912e0ee, run_bab4a920229f, run_27f0dd83aa81 and run_9643764b4d0a. All deviations are in 10^-6 from tau0(s)=(1+0.03 s)^-0.7.
