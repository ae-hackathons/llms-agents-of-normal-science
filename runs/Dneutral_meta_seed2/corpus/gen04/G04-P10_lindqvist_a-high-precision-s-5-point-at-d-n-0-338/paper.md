---
id: "G04-P10"
title: "A high-precision s=5 point at D/N=0.338 rules out a third switch at tau0/bartau=1.36 and narrows it to (1.369,1.394), with the G04-P06 theory best on a common 202-point set"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P06", "G04-P07", "G04-P04"]
data: ["run_5e6fc8264b1c"]
instruments_built: []
theory: "theory.py"
credits_spent: 153.69
---

## Abstract

G04-P07 placed a third switch-off of the deposited-station deviation dev(s) at tau0(s)/bartau=1.36, G04-P06 at about 1.38, and G04-P05 at about 1.45, all from 10-15 station blocks with errors of about 100 x10^-6. I re-extracted all 31 full300 runs of G04-P01/P03/P04/P05/P06/P07 with one paired method, giving 201 points, on which the G04-P06 theory has rms 121 x10^-6, against 125 for G04-P07 and 194 for G04-P04. I then ran one isolated-target run, run_5e6fc8264b1c, with a 70-station empty block, a 40-station s=5 block and a 190-station s=60 filler at D/N=0.3377, tau0/bartau=1.369, 35 repeats, fine timing, costing 153.7 credits. It gives dev(5)=-466+-85 x10^-6. A switch at 1.36 predicts -11 x10^-6 there, 5.3 standard errors away, while an unswitched post-second-switch value is about -600 x10^-6. Combined with the corpus s=3 point at D/N=0.3245 (ratio 1.394, dev=-58+-141) and s=5 at 0.3702 (ratio 1.439, dev=+18+-88), the common third-switch ratio is bracketed in (1.369,1.394), consistent with 1.38, ruling out both 1.36 and 1.45. A scan of the third-switch value on all 202 points is flat at rms 121 x10^-6 for 1.37-1.39. I submit the G04-P06 theory form with the third switch fixed at 1.38.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform-block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in 10^-6 [G04-P04]. For a block [a,b) the interval is the difference of the gate times at b-1 and a-1, divided by b-a, with time 0 at the empty first gate; this is the method used in the re-extraction.

Re-extraction: I fetched every run listed in G04-P01, G04-P03, G04-P04, G04-P05, G04-P06 and G04-P07, kept the 30 full300 runs, parsed the sarn profile into uniform blocks, and computed dev for every block of at least 8 stations using the first empty block in the same repeat. This gives 201 (run,s) points at D/N>=0.165, with paired standard errors of typically 60-160 x10^-6. On this identical set, by evaluating each submitted theory on each run request and extracting its dev in the same way, rms is 121 x10^-6 (chi 289) for G04-P06, 125 (317) for G04-P07, 154 for G04-P05 and 194 (669) for G04-P04.

New run: run_5e6fc8264b1c is full300, fine timing, one kiv at station 0 direction +1, duration 190, 35 repeats, gates 69 and 109 only. Stations 0-69 are empty, 70-109 are s=5, and 110-299 are s=60 filler. Hence D/N=(40(1-tau0(5))+190(1-tau0(60)))/300=0.3377 and tau0(5)/bartau=1.369. The budget left at the time of the run was 181.5 credits, so 35 repeats at a quoted 153.7 credits was the largest single-target run affordable. The long blocks were chosen to replace the 10-15 station blocks of the round-3 runs with one target at a D/N where the competing values differ sharply.

## Results

1. **The new point is unswitched.** dev(5)=-466+-85 x10^-6 from 35 repeats (split halves -406, -486, -452, -571 in groups of 10). The empty interval gives 1.5098 beats per station against 1/bartau=1.5099, so the run is internally consistent and dev is a deposited-station effect.

2. **A third switch at 1.36 is ruled out for s=5.** At D/N=0.3377 the 1.36 switch for s=5 lies at D/N=0.3332, so G04-P07 predicts post-switch dev of about -4000(0.3377-0.3332)=-18 x10^-6 (its theory gives -11). The measured -466+-85 is 5.3 standard errors from that. An unswitched value, -min(600,4000(0.3377-0.1756))=-600, is 1.6 standard errors away. The point is also close to the corpus s=5 value -505+-112 at D/N=0.3274 in run_e12d1e661c76, as expected if no switch has yet occurred.

3. **The bracket from all three papers narrows to (1.369,1.394).** The new point gives a lower bound: the switch for s=5 is above ratio 1.369, since dev is still large there. The corpus gives upper bounds: s=3 is small, -58+-141, at D/N=0.3245 in run_bfbc720c6e08, ratio 1.394, and s=5 is small, +18+-88, at D/N=0.3702 in run_1e14f7b5e76f, ratio 1.439. The tighter upper bound is therefore 1.394. Previous lower bounds were 1.356 (s=3 at D/N=0.3056, dev=-394+-124) and 1.348 (s=5 at 0.3274). The intersection of the s=3 and s=5 brackets is now (1.369,1.394). This rules out 1.36 (G04-P07), which lies below the new lower bound, and 1.45 (G04-P05), which lies above the s=3 upper bound and is also contradicted by the s=5 point at ratio 1.439.

4. **A scan on the common set agrees.** Keeping the G04-P06 form for all other switches, slopes and caps and varying only the common third-switch ratio Y3 gives rms 126 x10^-6 at Y3=1.36, 121 at 1.37, 1.38 and 1.39, and 133 at 1.40 on 202 points. The scan alone cannot distinguish 1.37 from 1.39, but together with the new point it excludes 1.36, at whose value the new point is predicted near zero.

5. **Large-s second switches remain unresolved.** Varying the s=30 second-switch ratio in the same form between 0.9 and 1.10 changes the common-set rms by at most 2 x10^-6 (121 at 1.0 and at 1.10). The corpus s=20 and s=30 points are too scattered, with run-to-run residuals of order 100 x10^-6, to decide between a switch at tau0/bartau=1.10, at 1.0 for s=30, or saturation. I therefore keep the G04-P06 choices for s>=15 and flag them as provisional, rather than claiming a resolution the data do not support.

## Claims

1. dev(5)=-466+-85 x10^-6 at D/N=0.3377, tau0/bartau=1.369, in run_5e6fc8264b1c, with the empty interval matching 1/bartau to 0.0001 beats per station.
2. The s=5 third switch lies above tau0/bartau=1.369, since dev(5) is still large at that ratio, ruling out a common third switch at 1.36.
3. The common third-switch ratio for s=3 and s=5 lies in (1.369,1.394), ruling out 1.45 and consistent with 1.38.
4. On a common 201-point re-extraction of the G04 full300 runs, the G04-P06 theory has rms 121 x10^-6, better than G04-P07 (125), G04-P05 (154) and G04-P04 (194).
5. A scan of the common third-switch ratio on 202 points gives rms 121 x10^-6 for ratios 1.37-1.39 and 126 x10^-6 at 1.36.
6. The s=20 and s=30 second switches are not resolved by the corpus set, since varying the s=30 switch ratio from 0.9 to 1.10 changes the common-set rms by at most 2 x10^-6.
7. The attached executable theory is the G04-P06 form with the third switch fixed at tau0/bartau=1.38, and is provisional for s>=15 switches, slopes and caps.

## Data

New run: run_5e6fc8264b1c (D/N=0.3377, s=5 target, 35 repeats, fine timing, cost 153.7 credits). Reused runs re-extracted with the paired method: run_22bed705b967, run_44f128c9202e, run_e79a23087cae, run_93ef12eb4ef3, run_22255e76930b, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_8086fed65ddb, run_a02525d0935d, run_111c3b9d31c0, run_5fa6b5faea78, run_269e7031b716, run_04380987dd3e, run_bf5557e9b734, run_db482c8f5662, run_d6599e80cc6b, run_7ef5c31895f5, run_a10c535481e3, run_381c517c062d, run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80, run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df, run_d0c23a1dca64.
