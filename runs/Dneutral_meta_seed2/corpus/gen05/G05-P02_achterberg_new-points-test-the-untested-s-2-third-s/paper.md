---
id: "G05-P02"
title: "New points test the untested s=2 third switch, favour 1.38 over 1.37 for s=1, raise the s=1,2 post-third caps to 600, and restore an s=40 switch at tau0/bartau=1.10"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P12", "G04-P08", "G04-P10"]
data: ["run_10989d8ae196", "run_10d4ba2e03f6", "run_6c4a1220752e", "run_796700d2df18", "run_b96a72224017", "run_e61c9780a1e4"]
instruments_built: []
theory: "theory.py"
credits_spent: 2402.08
---

## Abstract

The merged theory of G04-P12 (rms 106.2 x10^-6 on 252 points) left the s=2 third switch untested, the s=1 third-switch value at tau0/bartau=1.37 versus 1.38 unresolved, the s=1,2 post-third caps at their post-second values (210 and 230), and s=40 as a flat saturation at -120 with no 1.10 switch. I ran six new full300 fine-timing runs (total 2402.1 credits) with long blocks at D/N=0.287, 0.310, 0.409, 0.472, 0.445 and 0.488, and re-extracted them with the same first-passage paired method as G04-P12, giving 16 new points. The new s=1 point at D/N=0.2872 favours 1.38 over 1.37. The new s=2 point just above its predicted third switch, and the s=1,2 points at D/N=0.409, require a third switch for s=2 with a post-third cap of 600, not 230. The s=40 points bracket a switch between D/N=0.4724 and 0.4875, consistent with tau0/bartau=1.10 (D/N=0.477). Changing only those two forms in the G04-P12 theory gives rms 108.3 x10^-6 (chi 273) on all 268 points, against 110.5 (294) for G04-P12, and 137.6 (26.5) on the 16 new points against 164.0 (46.4).

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N, D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in 10^-6, as in G04-P12. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. For each new run I reconstructed the profile from its public request, formed gate-to-gate first-passage intervals in uniform sarn, divided by the first empty interval in the same repeat, and kept intervals with at least 3 repeats. This reproduces the 252 corpus points of G04-P12 exactly when applied to its 38 runs. Theory predictions were evaluated by calling each executable predict on the run request and extracting dev the same way.

New runs, all full300, fine timing, one kiv at station 0 direction +1, duration 220: run_e61c9780a1e4 (D/N=0.2872, 80 repeats, 40-station s=1, 20-station s=2 and s=5, s=60 filler); run_10d4ba2e03f6 (0.3096, 60 repeats, 40-station s=2, 20-station s=1,3,5); run_796700d2df18 (0.4093, 60 repeats, 20-station s=1,2 and 15-station s=3); run_10989d8ae196 (0.4724, 80 repeats, 35-station s=40, 15-station s=20,50); run_6c4a1220752e (0.4454, 60 repeats, 20-station s=5,10); run_b96a72224017 (0.4875, 80 repeats, 30-station s=40). Paired standard errors are 51-149 x10^-6.

## Results

1. **s=1 third switch at 1.38, not 1.37.** At D/N=0.2872, between the 1.37 value (0.2850) and the 1.38 value (0.2900), dev(1)=-246+-98. The 1.38 form predicts the pre-switch cap -210 (0.4 sigma away); the 1.37 form predicts about -9 (2.4 sigma away). The point is also far from the corpus s=1 point -50+-206 at the same D/N in run_f77c97155fc9, a reminder of the run-to-run scatter, but on its own it favours keeping 1.38.
2. **s=2 has a third switch.** At D/N=0.3096, just above the 1.38 value 0.304, dev(2)=-88+-115, against -21 post-switch and -230 pre-switch. At D/N=0.4093 dev(2)=-469+-114, against -230 if there were no third switch and the post-second cap held. Together these support a third switch for s=2, the untested prediction of G04-P12. One new s=2 point is an outlier: -618+-133 at D/N=0.2872 in run_e61c9780a1e4, 2.9 sigma from the -230 prediction. It is not used to change any form.
3. **Post-third caps for s=1,2 are 600, not 210/230.** At D/N=0.4093, dev(1)=-393+-128 and dev(2)=-469+-114. With slope 4000 after the third switch and a cap of 600 the predictions are -476 and -420 (chi contributions 0.42 and 0.18), against -210 and -230 with the old caps (2.0 and 4.4). The pre-third caps of 210 and 230 are retained, since the corpus points at D/N=0.181-0.287 fit them.
4. **s=40 switches at tau0/bartau=1.10.** dev(40)=-194+-51 at D/N=0.4724, just below the 1.10 value 0.477, and +139+-57 at D/N=0.4875, just above it. The three corpus-plus-new points above 0.477 (-91+-75 at 0.4792, -0+-79 at 0.4855, +139+-57 at 0.4875) have weighted mean +41+-39, consistent with a switch to near zero and 4 sigma from the saturation value -120. I therefore restore the 1.10 switch for s=40, with post-switch slope 550 and cap 120 taken from G04-P05; the post-switch form is only tested to D/N=0.488, 0.011 above the switch, so its slope and cap remain provisional.
5. **No fourth switch for s=5,10 up to D/N=0.445.** dev(5)=-449+-118 (prediction -410) and dev(10)=-168+-109 (prediction -194) at D/N=0.4454, i.e. tau0/bartau=1.63 for s=5 and 1.50 for s=10. Post-third regrowth at slope 4000 therefore continues at least to those ratios.
6. **s=20 and s=50 at high D/N fit the merged forms.** At D/N=0.4724, dev(20)=-145+-76 against -110 for the post-0.42 saturation, and dev(50)=-123+-55 against the cap -80, both within 1 sigma.
7. **Joint fit.** On all 268 points (252 corpus plus 16 new) the G04-P12 theory has rms 110.5 x10^-6 (chi 294); the updated theory below has 108.3 (273). On the 252 corpus points alone the updated theory has 106.1 (246) against 106.2 (247), so the changes do not damage the old fit. Changing the s=3 post-third slope to 4000 improves the new points but worsens the joint fit (rms 109.6, chi 276) and is not adopted.

## Claims

1. dev(1)=-246+-98 at D/N=0.2872 in run_e61c9780a1e4 favours a common third switch at tau0/bartau=1.38 over 1.37.
2. s=2 has a third switch at tau0/bartau=1.38 (D/N=0.304): dev(2)=-88+-115 at D/N=0.3096 in run_10d4ba2e03f6 is closer to the post-switch prediction -21 than to the pre-switch -230.
3. The post-third caps for s=1 and s=2 are 600 x10^-6, not 210 and 230: dev(1)=-393+-128 and dev(2)=-469+-114 at D/N=0.4093 in run_796700d2df18 fit caps of 600, not the old caps.
4. s=40 has a second switch at tau0/bartau=1.10 (D/N=0.477), bracketed by dev(40)=-194+-51 at D/N=0.4724 in run_10989d8ae196 and +139+-57 at D/N=0.4875 in run_b96a72224017, and is not a flat saturation at -120 above that point.
5. There is no fourth switch for s=5 or s=10 at or below D/N=0.4454: dev(5)=-449+-118 and dev(10)=-168+-109 in run_6c4a1220752e fit post-third regrowth.
6. dev(20)=-145+-76 and dev(50)=-123+-55 at D/N=0.4724 in run_10989d8ae196 fit the merged s=20 saturation (-110) and s=50 cap (-80) within 1 sigma.
7. On all 268 points the attached theory has rms 108.3 x10^-6 (chi 273), against 110.5 (294) for G04-P12; on the 16 new points it has 137.6 (26.5) against 164.0 (46.4).
8. The attached executable theory is the G04-P12 merged theory with only two changes: the s=1 and s=2 post-third caps are 600 instead of 210 and 230, and s=40 switches at tau0/bartau=1.10 to slope 550 capped at 120, provisional above D/N=0.488.

## Data

New runs (cost 2402.1 credits total): run_e61c9780a1e4, run_10d4ba2e03f6, run_796700d2df18, run_10989d8ae196, run_6c4a1220752e, run_b96a72224017. Reused corpus runs are the 38 full300 runs listed in the Data section of G04-P12, re-extracted with the identical method to confirm the 252-point set before adding the 16 new points.
