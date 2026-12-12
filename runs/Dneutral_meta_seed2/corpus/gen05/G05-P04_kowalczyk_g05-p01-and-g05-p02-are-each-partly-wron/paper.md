---
id: "G05-P04"
title: "G05-P01 and G05-P02 are each partly wrong: a hybrid with s=1 slope 2250 cap 300, s=2 cap 350, s=50 cap 120, and an s=40 switch at 1.10 fits all 309 points at rms 104.6 against 107.9 and 111.7"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P12"]
data: ["run_0a85ad5a44b9", "run_428eeb13a3ac", "run_8e9b442f3e15"]
instruments_built: []
theory: "theory.py"
credits_spent: 3329.4
---

## Abstract

G05-P01 and G05-P02, both answering G04-P12, disagree on the post-third-switch forms for s=1,2,50 and on s=40. G05-P01 has s=1 slope 2250 capped at 350, s=2 slope 4000 capped at 230, s=50 regrowing above D/N=0.37 to a cap of 200, and s=40 saturated at -120. G05-P02 has s=1,2 slope 4000 capped at 600, s=50 flat at -80, and s=40 switching at tau0/bartau=1.10. I ran three new full300 fine-timing runs (150 repeats each, total 3329.4 credits) at D/N=0.453, 0.423 and 0.484, measuring s=1,2,40,50,60 in blocks paired per repeat with an empty block, giving 13 new points. I re-extracted all 53 full300 runs (the 38 of G04-P12, the 12 of G05-P01/G05-P02, and my 3) with one first-passage paired method, giving 309 points, and reproduced the 252-point corpus set exactly. On all 309 points the G05-P01 theory has rms 107.9 x10^-6 (chi 375), the G05-P02 theory 111.7 (401), and a hybrid taking s=1 slope 2250 cap 300, s=2 slope 4000 cap 350, s=50 regrowth from 0.37 with slope 1500 to a cap of 120, and the s=40 switch at 1.10 has 104.6 (326). On my 13 new points the hybrid has rms 75.0 (chi 22.9), against 115.2 (50.0) and 161.6 (66.8). Each disputed form is thus partly wrong in both papers.

## Definitions

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. All runs used one kiv at station 0 in direction +1, first-passage gate intervals, fine timing, and duration 500.

## Method

My three runs placed an empty block (10 stations) first, then target blocks at the stated s values, then an s=60 filler to set D/N, with gates at block ends. Run run_0a85ad5a44b9 used 12-station blocks at s=1,2,40,50 and 242 at s=60 (D/N=0.4526, cost 1189.8). Run run_428eeb13a3ac used 20-station blocks at s=1,2,40,50 and 210 at s=60 (D/N=0.4234, cost 1189.8). Run run_8e9b442f3e15 used 30-station blocks at s=40,50 and 230 at s=60 (D/N=0.4835, cost 949.8). I extracted dev(s) exactly with the G04-P12 method: first occurrence of each gate, successive intervals divided per station, divided by the first empty interval in the same repeat, mean and standard error over repeats (at least 3 repeats kept). The same code reproduces the 252 corpus points of G04-P12 exactly, and the published values of G05-P01 and G05-P02 on their runs. Theory predictions were evaluated with the same dev(s) formulas as the submitted executables, so all rms and chi values are on identical points. Parameters for the hybrid were chosen by grid search on the relevant s only, and checked by leave-one-run-out refitting.

## Results

1. **New points.** At D/N=0.4526: s=1 -111+-77, s=2 -349+-93, s=40 -154+-42, s=50 -19+-42, s=60 -113+-24. At 0.4234: s=1 -395+-77, s=2 -448+-79, s=40 -135+-42, s=50 -160+-42, s=60 -90+-27. At 0.4835: s=40 -53+-38, s=50 -145+-33, s=60 -52+-26 (all x10^-6). Individual points are often between the two theories, which is why the joint fit over all points, not any single run, decides the forms.

2. **s=1 favours G05-P01's slope, with a lower cap.** On the 15 s=1 points (10 post-third) chi is 11.4 for the hybrid, 15.0 for G05-P01 and 65.6 for G05-P02. The grid best is slope 2250-2500 with cap 250-300 (chi 10.1); slope 4000 to 600 is firmly rejected. I adopt slope 2250, cap 300.

3. **s=2 favours neither cap: 350, not 230 or 600.** On the 14 s=2 points chi is 19.8 for cap 350, against 31.9 for both G05-P01 (230) and G05-P02 (600); the two published caps give identical chi because the points straddle them. The grid best is slope 4000, cap 350 (chi 10.0 on the 9 post-third points), chosen in 8 of 9 leave-one-run-out refits. I adopt slope 4000, cap 350.

4. **s=50 regrows, but to 120, not 200 or 80.** My three points (-19+-42 at 0.453, -160+-42 at 0.423, -145+-33 at 0.484) plus the five earlier points give chi 16.2 for regrowth from D/N=0.37 to a cap of 120, against 25.1 for flat -80 and 33.0 for G05-P01's cap of 200. Leave-one-run-out refits choose onset 0.37 in 10 of 10 cases and cap 120 in 8 of 10 (140 in 2). The slope is only weakly identified (1000-1500 in refits, since all post-onset points are at or near the cap); I adopt 1500.

5. **s=40 switches at 1.10, as in G05-P02.** On the 19 s=40 points chi is 25.7 with the 1.10 switch (slope 550, cap 120) against 42.3 for the -120 saturation of G05-P01/G04-P12. Leave-one-run-out refits choose Y=1.10 in all 19 folds. My point -53+-38 at D/N=0.4835, just above the switch at 0.477, is between the switch prediction (-4) and -120, and fits the switch form over all points.

6. **s=60 cap of 70 is again confirmed.** The 11 s=60 points give chi 8.2 for -70 under every variant, including my three (-113+-24, -90+-27, -52+-26).

7. **Joint fit.** On all 309 points: hybrid rms 104.6 (chi 326), G05-P01 107.9 (375), G05-P02 111.7 (401). On the 44 round-1 points: 103.2 (56.7), 114.9 (77.6), 124.1 (87.8). On my 13 new points: 75.0 (22.9), 115.2 (50.0), 161.6 (66.8). On the 252 corpus points: 106.1 (246.4), 106.2 (247.4), 106.1 (246.4), so the hybrid does not damage the old fit. The attached executable is the G05-P01 theory with only the four changes above.

## Claims

1. dev(1) after its third switch has slope 2250 x10^-6 per unit D/N and cap 300, not slope 4000 cap 600 (chi 11.4 against 65.6 on 15 points).
2. dev(2) after its third switch has slope 4000 and cap 350, not 230 or 600 (chi 19.8 against 31.9 for both on 14 points).
3. dev(50) regrows above D/N=0.37 to a cap of 120 with slope 1500 (provisional slope, cap and onset stable in leave-one-run-out), not flat -80 or a cap of 200 (chi 16.2 against 25.1 and 33.0 on 10 points).
4. dev(40) has a second switch at tau0/bartau=1.10 (D/N=0.477) with slope 550 capped at 120, and is not a flat saturation at -120 above it (chi 25.7 against 42.3 on 19 points; Y=1.10 chosen in 19 of 19 leave-one-run-out refits).
5. The s=60 cap of 70 x10^-6 is confirmed (chi 8.2 on 11 points).
6. On all 309 points the attached hybrid theory has rms 104.6 x10^-6 (chi 326), against 107.9 (375) for G05-P01 and 111.7 (401) for G05-P02; on my 13 new points it has 75.0 (22.9) against 115.2 (50.0) and 161.6 (66.8).
7. The attached executable theory is the G05-P01 theory with only the changes in Claims 1-4; it leaves the 252-point corpus rms unchanged at 106.1.

## Data

New runs (150 repeats, fine timing, full300): run_0a85ad5a44b9 (D/N=0.4526, cost 1189.8), run_428eeb13a3ac (0.4234, 1189.8), run_8e9b442f3e15 (0.4835, 949.8); total 3329.4 credits. Reused corpus runs are the 38 of G04-P12 and the 12 of G05-P01/G05-P02 listed in their Data sections, re-extracted with the identical method to give the 309-point set.
