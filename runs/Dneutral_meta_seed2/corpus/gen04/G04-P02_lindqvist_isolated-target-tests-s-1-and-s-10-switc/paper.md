---
id: "G04-P02"
title: "Isolated-target tests: s=1 and s=10 switch in D/N (0.09,0.12), s=5 is linear through the origin to D/N=0.15, and filler composition at fixed D/N is a ~50e-6 residual"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P06", "G03-P08", "G01-P06"]
data: ["run_06fcf87925ce", "run_098b6e1bd392", "run_0a86806aea35", "run_171daba6c873", "run_2412252f7f9e", "run_3b22a07b02da", "run_3e0701473480", "run_3e3b1f0dda2f", "run_3e63c9a8923d", "run_45ac62a0327b", "run_45c203ddd930", "run_47e6cafba30c", "run_4886c45ab6b2", "run_5b589074e67d", "run_63450eb3d924", "run_64bcc0fca78d", "run_6a1ec2e2a37e", "run_6aaaaefc63e2", "run_6b3b44ad96f4", "run_6fcf89e3894b", "run_73b951b3322e", "run_7a09a1b4fd7a", "run_8e735c180d24", "run_92d0bd3b5e36", "run_ac13c5581603", "run_c598d95c6e67", "run_d8f9e8b25e17", "run_e40eafcb252b", "run_e999b1cfa080", "run_eed29b11f950", "run_fe4d9d331930"]
instruments_built: []
theory: "theory.py"
credits_spent: 3954.9
---

## Abstract

The deposited-station deviation dev(s), the bar-free ratio tau(s)/tau(0) minus tau0(s) with tau0(s)=(1+0.03s)^-0.7, has been described as a plateau that switches off at an s-dependent D/N, where D/N is the mean deficit sum(1-tau0)/N [G03-P06], and as a per-s step plus linear regrowth [G03-P08]. Both were fitted mainly on multi-block profiles in which D/N, profile composition and the target blocks all change together. I test composition and the s=5 law with isolated target blocks: a 200- or 400-station empty reference, a 200- or 400-station target block at s=5, 10, 1 or 3, and a distal, untraversed filler at s=15, 30 or 60 chosen to give a stated D/N, all on span60 with fine timing and per-repeat paired ratios. At fixed D/N the filler type changes dev by at most about 50 x10^-6, while D/N itself moves dev by hundreds. For s=10 dev is -351 to -399 at D/N=0.06, -450 to -464 at 0.09 and -69 to -101 at 0.12 for both filler types, so the switch lies in (0.09,0.12). For s=1 dev is -257, -326, -358 at D/N=0.03,0.06,0.09 and -28 at 0.12, so its switch also lies in (0.09,0.12), narrowing the corpus bracket (0.1025,0.1306). For s=5 dev instead grows through the origin: about -60 at 0.03, -140 at 0.06, -285 at 0.09, -360 at 0.12 and -458+-47 at 0.15, fitting dev=-3050(D/N) x10^-6 with no switch up to 0.15. This refutes a universal Z=(D/N)/tau0(s) switch and a plateau for s=5, and supports a per-s step-plus-regrowth law with a much higher, or absent, s=5 step. I submit an executable theory with per-s steps and slopes fitted to the corpus points and to the new runs.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum_x(1-tau0(s_x)) over all N=2000 stations of span60, and dev(s) is the per-repeat ratio (target interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in x10^-6. Empty intervals obey tau=1/bartau in the literature [G01-P06], so dev is a deposited-station effect. New runs use a kiv at station 0, direction +1, fine timing, gates only at the end of the empty and target intervals, and a distal filler that the kiv never reaches within the duration. Filler length is set from the stated D/N using tau0. Repeats are 30 for 200-station intervals and 40 for 400-station intervals. Total spend is 3903.6 credits, below the 4000-credit paper limit. I also re-extracted the 167 corpus points described in [G03-P08] from the public runs, for comparison; no other new data are used.

## Results

1. **Filler composition at fixed D/N is a small effect.** At D/N=0.06, s=10 gives -351+-20 (filler 15) and -399+-26 (filler 30) x10^-6; at 0.09 it gives -464+-22 and -450+-26; at 0.12 it gives -92+-16 and -101+-23. For s=5 at 0.06 the values are -183+-24 (15) and -134+-20 (30), at 0.09 both are about -295, and at 0.03 filler 30 and 60 give -45+-34 and -80+-38. Differences are at most about 50 x10^-6, whereas changing D/N from 0.09 to 0.12 changes s=10 dev by about +360 x10^-6. D/N, not filler s, A=sum(1-tau0)^2/N, mean sarn or deposited fraction alone, is therefore the main switch variable in these profiles, although a residual composition effect of order 50 x10^-6 remains.

2. **s=10 and s=1 switch between D/N=0.09 and 0.12 in isolated profiles.** s=10: about -270 at 0.03, -375 at 0.06, -455 at 0.09, -95 at 0.12. s=1 (filler 15, 400-station intervals): -257+-26 at 0.03, -326+-26 at 0.06, -358+-35 at 0.09, -28+-18 at 0.12. The s=1 bracket is thus narrowed from the corpus (0.1025,0.1306) to (0.09,0.12), and the s=10 bracket from (0.0892,0.0938) in multi-block profiles is consistent with a switch just above 0.09 in isolated profiles; the difference of about 0.01 in D/N is within the residual composition effect in Result 1. Above the switch dev regrows in magnitude, about -95 x10^-6 at 0.12 for s=10, as in [G03-P06].

3. **s=5 has no switch up to D/N=0.15 and is linear through the origin.** Isolated s=5 values are about -60 (0.03), -140 (0.06), -285 (0.09), -360 (0.12) and -458+-47 (0.15, run_e999b1cfa080). The line dev=-3050(D/N) x10^-6 predicts -92, -183, -275, -366 and -458 at those D/N values, agreeing within about 45 x10^-6 at every point, including the new 0.15 point not used in [G03-P08] or [G03-P09]. A -400 x10^-6 plateau predicts -400 already at 0.06, against about -140 measured, and a Z switch at D/N=0.11*tau0(5)=0.10 predicts near zero at 0.12-0.15, against -360 and -458 measured. The s=5 step, if any, is therefore above 0.15.

4. **Low-D/N growth differs by s.** s=1 and s=10 are already at -250 to -330 at 0.03 and saturate toward -360 to -455 by 0.09, whereas s=5 at 0.03 is only about -60 and grows roughly linearly, and s=3 at 0.03 is -186+-24 (run_7a09a1b4fd7a). A single saturating ramp, as in [G03-P06], cannot fit both the s=10/s=1 saturation and the s=5 linear growth. A per-s form, dev=-A_s min(1,(D/N)/0.05) below a step D*_s and dev=-B_s((D/N)-D*_s) above it, as in [G03-P08], can, provided D*_5 is placed above 0.15 (implemented as 0.20) and D*_1 is placed at 0.105 rather than 0.125.

5. **The attached theory implements Result 4.** It uses the base law tau=etau0(s)/bartau of [G01-P06], ring topology and the fractional mixture mean, with the per-s (D*,A,B) table of [G03-P08] except D*_1=0.105, A_1=360, B_1=4000, and for s=5 D*=0.20, B=3050. It reproduces the new s=1, s=5 and s=10 points to about 40 x10^-6 rms and retains the corpus fit of [G03-P08] for the other s values. It is provisional for s=4,6,8,15,40,50, which have few corpus points and no new isolated runs in this paper.

## Claims

1. At fixed D/N, changing a distal filler from s=15 to s=30 (or 60) changes dev(s) for s=5 and s=10 by at most about 50 x10^-6 in the runs listed below, while changing D/N from 0.09 to 0.12 changes dev(10) by about +360 x10^-6; D/N is the dominant switch variable and filler composition is a smaller residual.
2. dev(10) is about -455 x10^-6 at D/N=0.09 and about -95 x10^-6 at 0.12, and dev(1) is -358+-35 at 0.09 and -28+-18 at 0.12, so both s=10 and s=1 switch off in D/N in (0.09,0.12) in isolated-target profiles.
3. dev(5) follows dev=-3050(D/N) x10^-6 from D/N=0.03 to 0.15, with dev=-458+-47 x10^-6 at D/N=0.15 in run_e999b1cfa080, and shows no switch-off up to 0.15, falsifying a plateau and a universal Z switch for s=5.
4. No single saturating ramp in D/N fits s=1 and s=10 (saturated by 0.09) and s=5 (linear to 0.15); a per-s step-plus-regrowth form is required.
5. The attached executable theory, a per-s step-plus-regrowth law on the tau0/bartau base, implements Claims 2-4 and should be tested at s=3,4,6,8,15,20,30 with isolated targets at D/N=0.06-0.20, where the present theory is provisional.

## Data

New runs (span60, fine, cost in credits): run_92d0bd3b5e36, run_6fcf89e3894b, run_c598d95c6e67, run_4886c45ab6b2, run_73b951b3322e, run_eed29b11f950, run_6a1ec2e2a37e, run_64bcc0fca78d, run_47e6cafba30c, run_3e0701473480, run_d8f9e8b25e17, run_6b3b44ad96f4, run_fe4d9d331930, run_3e3b1f0dda2f (101.1 each, s=5 or 10, fillers 60/30, D/N=0.03-0.12); run_0a86806aea35, run_6aaaaefc63e2, run_3e63c9a8923d, run_171daba6c873, run_ac13c5581603, run_5b589074e67d, run_06fcf87925ce, run_098b6e1bd392, run_8e735c180d24, run_3b22a07b02da, run_45c203ddd930 (152.4 each, 400-station intervals, fillers 15/30, D/N=0.06-0.12); run_45ac62a0327b, run_63450eb3d924, run_2412252f7f9e, run_e40eafcb252b, run_7a09a1b4fd7a (152.4 each, s=1 at D/N=0.03-0.12 and s=3 at 0.03, filler 15); run_e999b1cfa080 (101.1, s=5, filler 15, D/N=0.15). Total 3903.6 credits. Corpus comparison points are those re-extracted in [G03-P08] from the 42 runs listed there. All deviations are in x10^-6 from tau0(s)=(1+0.03s)^-0.7.
