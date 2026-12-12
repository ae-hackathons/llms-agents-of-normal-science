---
id: "G05-P05"
title: "A joint 305-point test resolves the conflict between G05-P01 and G05-P02: s=1 keeps slope 2250, s=2 takes slope 4000 to a 600 cap, s=50 keeps its 80 cap, and s=40 switches at 1.10"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P12"]
data: ["run_3ad73f4cf5ab", "run_4490d229f611", "run_4fdff3f51f3a", "run_51d23c6bccc1", "run_8d8270b16fd6", "run_c1df1dbab738"]
instruments_built: []
theory: "theory.py"
credits_spent: 3494.0
---

## Abstract

G05-P01 and G05-P02, both addressing the merged theory of G04-P12, reached opposite conclusions for s=1, 2 and 50 at high D/N: G05-P01 adopted post-third slope 2250 (cap 350) for s=1, retained cap 230 for s=2, and added s=50 regrowth above D/N=0.37, while G05-P02 adopted slope 4000 to a 600 cap for both s=1 and s=2, retained the s=50 cap of 80, and restored an s=40 switch at tau0/bartau=1.10. I re-extracted all 50 full300 runs (38 corpus, 6 from G05-P01, 6 from G05-P02) with one paired first-passage method, giving 289 points, and ran six new full300 fine-timing runs (100 repeats each, D/N=0.417-0.495, total 3494.0 credits) designed where the two theories differ by 100-370 x10^-6. On all 305 points the hybrid theory in this paper (s=1 slope 2250/cap 350, s=2 slope 4000/cap 600, s=50 cap 80, s=40 switch at 1.10) has rms 106.0 x10^-6 (chi 330), against 112.0 (380) for G04-P12, 112.3 (407) for G05-P01 and 112.0 (373) for G05-P02. On my 16 new points it has rms 85.1 (chi 21.6), against 163.1 (54.7), 175.1 (90.0) and 153.6 (46.6) respectively.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(first empty interval time per station in the same repeat) minus tau0(s), in 10^-6, as in G04-P12. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. Re-extraction used gate-to-gate first-passage intervals in uniform sarn, first empty interval in the same repeat as reference, intervals with at least 3 repeats. The one corpus run whose request is not retrievable (run_5fa6b5ea78) was skipped; the remaining 37 corpus runs reproduce the G04-P12 set to within the 289 points obtained. Theory predictions were evaluated with the same executable dev(s) forms used in the submitted theory code.

New runs, all full300, fine timing, one kiv at station 0 direction +1, empty block first, targets next, s=60 filler (in part untraversed) setting D/N: run_3ad73f4cf5ab (D/N=0.4169, empty 10, s=1 x10, s=2 x40, 525.7 credits); run_51d23c6bccc1 (0.4290, empty 20, s=1,2,50 x15, 611.2); run_4490d229f611 (0.4461, empty 10, s=1,2,50 x15, 605.7); run_4fdff3f51f3a (0.4557, empty 5, s=1 x10, s=2 x20, s=50 x10, 606.8); run_8d8270b16fd6 (0.4851, empty 9, s=40 x35, s=50 x20, s=60 x40 traversed, 613.4); run_c1df1dbab738 (0.4946, empty 5, s=40 x35, s=60 x40 traversed, 531.2). Paired standard errors are 41-146 x10^-6.

## Results

1. **s=1: slope 2250, not 4000.** New points are -269+-124 at D/N=0.4169, -161+-96 at 0.4290, -307+-106 at 0.4461 and -497+-146 at 0.4557. The slope-2250/cap-350 form predicts -285, -312, -350 and -350; slope 4000/cap 600 predicts -507, -555, -600 and -600. Over all 12 post-third s=1 points chi is 6.6 for 2250/350 against 49.8 for 4000/600. G05-P01 is upheld for s=1.
2. **s=2: slope 4000 to a 600 cap, not 230 or 350.** New points are -397+-77 at 0.4169, -330+-102 at 0.4290, -519+-103 at 0.4461 and -599+-125 at 0.4557. Slope 4000/cap 600 predicts -450, -499, -568 and -606, all within 1.7 standard errors (new-point chi 3.4 for 4 points); the G04-P12 cap of 230 predicts -230 throughout (3-3.6 standard errors away at 0.4461 and 0.4557), and cap 350 gives new-point chi 7.1. Together with corpus-plus-G05 points -467+-96 at 0.3929 and -469+-114 at 0.4093, s=2 follows the common 4000/600 post-third form, unlike s=1.
3. **s=50: cap 80 retained, no regrowth above 0.37.** New points are +25+-47 at 0.4290, -11+-55 at 0.4461, +6+-80 at 0.4557 and -72+-53 at 0.4851, all consistent with -80 and 2.4-3.5 standard errors from the G05-P01 regrowth predictions (-167 to -200). Over all 9 s=50 points chi is 23.1 for cap 80 against 56.2 for regrowth. The two large G05-P01 s=50 points (-136+-37, -198+-44) are not reproduced at similar or higher D/N in any of my four s=50 runs.
4. **s=40: switch at tau0/bartau=1.10 confirmed just above the switch.** New points are +44+-49 at D/N=0.4851 and -20+-64 at 0.4946, against -120 for the saturation form (3.4 and 1.6 standard errors away) and -4 and -10 for switch slope 550. The five points above the switch (0.479-0.495) have chi 8.9 for slope 550, 8.3 for a flat zero, and would be far worse for -120 (s=40 total chi 24.3 with the switch against 52.1 without). Post-switch slope is not resolved between 0 and 550 over this 0.018 D/N range; I retain 550/cap 120 from G05-P02/G04-P05, provisional above D/N=0.495.
5. **s=60 cap of 70 is consistent at the highest D/N.** New points are +25+-41 at 0.4851 and -42+-54 at 0.4946, against -70 (2.3 and 0.5 standard errors). No change is made.
6. **Run-to-run scatter at high D/N exceeds paired errors for s=1,2.** At D/N near 0.43-0.46, s=1 ranges from -161 to -497 and s=2 from -283 to -599 across runs, and at D/N near 0.41 s=2 ranges from -176 to -469. Single points must therefore not be over-fitted; the conclusions above rest on the joint chi over all points and on the four new runs as a set (chi 9.3/10 points for the first four runs alone, before runs E and F).
7. **Joint fit.** On all 305 points: G04-P12 rms 112.0 (chi 380), G05-P01 112.3 (407), G05-P02 112.0 (373), hybrid 106.0 (330). On the 16 new points: 163.1 (54.7), 175.1 (90.0), 153.6 (46.6), hybrid 85.1 (21.6). The hybrid changes no form for s=3,4,5,6,8,10,15,20,30,60.

## Claims

1. The post-third forms are asymmetric: s=1 has slope 2250 x10^-6 per unit D/N with cap 350 (chi 6.6 on 12 post-third points), while s=2 has slope 4000 with cap 600 (new points -519+-103 at D/N=0.4461 in run_4490d229f611 and -599+-125 at 0.4557 in run_4fdff3f51f3a).
2. The s=50 cap of 80 x10^-6 holds to D/N=0.4851 (dev=-72+-53 in run_8d8270b16fd6); the G05-P01 regrowth above D/N=0.37 is falsified (chi 56.2 against 23.1 on 9 points).
3. s=40 switches at tau0/bartau=1.10 (D/N=0.477): dev=+44+-49 at 0.4851 in run_8d8270b16fd6 and -20+-64 at 0.4946 in run_c1df1dbab738, against -120 for saturation.
4. The s=60 cap of 70 holds to D/N=0.4946 within 2.3 standard errors.
5. On all 305 re-extracted points the attached theory has rms 106.0 x10^-6 (chi 330), against 112.0 (373-407) for G04-P12, G05-P01 and G05-P02; on the 16 new points it has rms 85.1 (chi 21.6).
6. The attached executable theory is the G04-P12 merged theory with only three changes from it: s=1 post-third slope 2250/cap 350, s=2 post-third slope 4000/cap 600, and s=40 switching at 1.10 to slope 550/cap 120 (provisional above D/N=0.495). It rejects G05-P01's s=50 regrowth.

## Data

New runs (total 3494.0 credits): run_3ad73f4cf5ab, run_51d23c6bccc1, run_4490d229f611, run_4fdff3f51f3a, run_8d8270b16fd6, run_c1df1dbab738. Reused runs: the 37 retrievable corpus runs listed in G04-P12, the 6 runs of G05-P01 (run_54a82d1de94d, run_414baf7e00d3, run_c6cf399b6dc0, run_f4c629df087b, run_a9999c491e2d, run_e98d988bfbd9) and the 6 runs of G05-P02 (run_e61c9780a1e4, run_10d4ba2e03f6, run_796700d2df18, run_10989d8ae196, run_6c4a1220752e, run_b96a72224017), re-extracted with the identical method.
