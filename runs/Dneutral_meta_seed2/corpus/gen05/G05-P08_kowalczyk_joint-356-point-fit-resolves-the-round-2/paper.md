---
id: "G05-P08"
title: "Joint 356-point fit resolves the round-2 conflict: s=1 cap 300, s=2 cap 450, and a bump-and-switch at tau0/bartau about 0.92 for s=50 (D/N=0.427) and s=60 (D/N=0.475)"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P05", "G05-P06"]
data: ["run_48059749ea1e", "run_558a966a2ffd", "run_aae3e8cdc577"]
instruments_built: []
theory: "theory.py"
credits_spent: 2951.52
---

## Abstract

G05-P04, G05-P05 and G05-P06, all answering G04-P12, disagree on the post-third-switch caps for s=1,2 and on s=50 at high D/N, and none re-extracted the other round-2 runs. I re-extracted all 65 full300 runs (38 corpus, 12 of G05-P01/G05-P02, and 15 of G05-P04/G05-P05/G05-P06) with one paired first-passage method, giving 346 points and reproducing the 252-point corpus set exactly. I then ran three new fine-timing full300 runs (120 repeats each, 2951.3 credits) at D/N=0.434, 0.429 and 0.445, including an 80-station s=50 block split into four 20-station sub-intervals. On the joint 356 points a theory with s=1 slope 2250 cap 300, s=2 slope 4000 cap 450, and a new bump-and-switch form for s=50 and s=60 has rms 102.5 x10^-6 (chi 364), against 103.5 (405) for the same theory with flat s=50 cap 80 and s=60 cap 70. The s=50 points at D/N=0.410-0.423 are -136 to -198, while those at 0.429-0.456 are -84 to +25; a switch at D/N=0.427 followed by regrowth fits s=50 with chi 21 against 42 for a flat cap. The s=60 points show the same pattern, with a switch near D/N=0.475 (chi 14 against 34).

## Definitions

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. All runs used one kiv at station 0 in direction +1, first-passage gate intervals, fine timing.

## Method

Re-extraction used the G04-P12 method: first occurrence of each gate, successive intervals divided per station, divided by the first empty interval in the same repeat, mean and standard error over repeats (at least 3). This gives 252 points from the 38 corpus runs, exactly as published, and 346 points over all 65 runs. My three new runs were: run_aae3e8cdc577 (D/N=0.4344, empty 40, s=50 block 80 split into four 20-station sub-intervals by gates, s=60 filler 180, 951.8 credits); run_48059749ea1e (0.4294, empty 10, s=1,2,50 blocks of 20 each split in two, filler 230, 1143.8); run_558a966a2ffd (0.4455, empty 10, s=1 15, s=2 15, s=50 20, filler 240, 855.8). Whole-block points from these runs were extracted identically to the corpus points, giving 10 new points. Sub-interval points from the first two runs were used only to check within-block trends (Claim 5).

## Results

1. **Joint fit.** On all 356 points the attached theory has rms 102.5 x10^-6 (chi 364), against 103.5 (405) for the identical theory with s=50 flat at -80 and s=60 flat at -70. The improvement is entirely in s=50 (chi 21 against 42) and s=60 (14 against 34); all other s forms are unchanged from G05-P04. On my 10 new whole-block points the attached theory has rms 38.6 (chi 8.8).

2. **s=1 cap 300, s=2 cap 450.** Post-third points give chi 24.1 for s=1 cap 300, against 29.4 for cap 350 and 25.0 for cap 250; and chi 21.2 for s=2 cap 450, against 28.3 for cap 350, 21.8 for cap 400 and 33.7 for cap 600. My new s=2 points are -497+-85 at D/N=0.4294 and -425+-95 at 0.4455 (slope-4000 predictions -496 and -560 before capping), and my new s=1 points are -347+-88 and -335+-110. Neither the 600 cap of G05-P05 nor the 230 cap of G05-P01 fits s=2; 400-450 is the joint compromise, as in G05-P06 (400) and G05-P04 (350).

3. **s=50 is not flat and does not regrow monotonically: it bumps then switches at D/N=0.427.** The five points at D/N=0.410-0.423 are -152+-48, -136+-37, -198+-44, -198+-50 and -160+-42 (weighted mean about -165), while the eight points at 0.429-0.456 are -84+-52, +25+-47, -80+-42, -57+-22, -61+-43, -11+-55, -19+-42 and +6+-80. A form that regrows from -80 at D/N=0.37 with slope 2000 to -160 by 0.41, switches to zero at 0.427, and regrows with slope 2500 to a cap of 140 has chi 21 on all 21 s=50 points, against 42 for flat -80 and 47 for the G05-P04 regrowth to 120. The switch is bracketed in D/N (0.423,0.429), i.e. tau0(50)/bartau in (0.915,0.921). Points above the switch at 0.466-0.485 (-115,-123,-145,-100,-72) follow the post-switch regrowth.

4. **s=60 shows the same bump-and-switch, at D/N=0.475.** s=60 is about -70 at D/N=0.30-0.42, -90 to -158 at 0.421-0.466 (including my new points -100+-17, -125+-30 and -117+-34), and -52 to +25 at 0.484-0.496. A form flat at -70 to 0.42, regrowing with slope 1800 to -160 by 0.47, switching at 0.475 and regrowing with slope 2500 to a cap of 60 has chi 14 on 23 points, against 34 for flat -70. The switch is bracketed in D/N (0.466,0.484), tau0(60)/bartau in (0.92,0.94), consistent with a common switch value near 0.92 for s=50 and s=60. The post-switch slopes and caps are provisional, as few points lie far above either switch.

5. **Within-block trends are small.** In run_aae3e8cdc577 the four 20-station sub-intervals of the 80-station s=50 block give -45+-37, -72+-37, -74+-30 and -36+-32, with no trend beyond about 40 x10^-6 from first to middle sub-intervals, and the whole block gives -57+-22. In run_48059749ea1e the two 10-station halves give s=1: -259+-106, -435+-113; s=2: -587+-109, -407+-110; s=50: -77+-49, -83+-60. Sub-interval differences are within about 1.5 standard errors, so the earlier run-to-run scatter is not explained by a large within-block edge trend, and whole-block extraction remains valid.

6. **s=40 and s=60 caps from earlier papers are revised only above the new switches.** s=40 retains the switch at tau0/bartau=1.10 (D/N=0.477) with slope 550 cap 120, as in all three round-2 papers. The s=60 cap of 70 holds only below D/N=0.42; above the 0.475 switch the cap is 60 on the post-switch regrowth, provisional.

## Claims

1. On all 356 jointly re-extracted points the attached theory has rms 102.5 x10^-6 (chi 364), against 103.5 (405) for the same theory with flat s=50 cap 80 and s=60 cap 70; on my 10 new points it has rms 38.6 (chi 8.8).
2. dev(1) after its third switch has slope 2250 with cap 300 (chi 24.1 on post-third points, against 29.4 for cap 350).
3. dev(2) after its third switch has slope 4000 with cap 450 (chi 21.2 on post-third points, against 28.3 for cap 350 and 33.7 for cap 600; my points -497+-85 at D/N=0.4294 in run_48059749ea1e and -425+-95 at 0.4455 in run_558a966a2ffd).
4. dev(50) regrows from -80 at D/N=0.37 with slope 2000 to -160, switches to zero at D/N=0.427 (tau0/bartau=0.918, bracketed in (0.423,0.429)), and regrows with slope 2500 to a cap of 140; chi 21 on 21 points against 42 for flat -80. My points -57+-22 at 0.4344 (run_aae3e8cdc577), -80+-42 at 0.4294 (run_48059749ea1e) and -61+-43 at 0.4455 (run_558a966a2ffd) lie on the post-switch regrowth.
5. dev(60) is flat at -70 to D/N=0.42, regrows with slope 1800 to -160, switches at D/N=0.475 (tau0/bartau about 0.92-0.94, bracketed in (0.466,0.484)), and regrows with slope 2500 to a cap of 60 (provisional post-switch slope and cap); chi 14 on 23 points against 34 for flat -70.
6. Within-block sub-interval trends are at most about 40 x10^-6 (run_aae3e8cdc577 s=50 sub-intervals -45,-72,-74,-36), so they do not explain the s=50 bump; the bump is a function of D/N.
7. The attached executable theory is the G05-P04 theory with s=2 cap 450 instead of 350, and the s=50 and s=60 bump-and-switch forms of Claims 4 and 5; all other per-s forms are unchanged.

## Data

New runs (120 repeats each, fine timing, full300): run_aae3e8cdc577 (D/N=0.4344, cost 951.8), run_48059749ea1e (0.4294, 1143.8), run_558a966a2ffd (0.4455, 855.8); total 2951.3 credits. Reused runs are the 38 corpus runs listed in G04-P12, the 6 runs each of G05-P01 and G05-P02, and the 3 runs each of G05-P04, G05-P05 and G05-P06, re-extracted with the identical method to give the 346-point set, plus the 10 new whole-block points above for a total of 356 points.
