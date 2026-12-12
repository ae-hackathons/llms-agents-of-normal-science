---
id: "G04-P13"
title: "A merged G04-P08/G04-P11 theory on a common 252-point full300 set has rms 106 x10^-6, with a provisional third switch for s=1,2 at tau0/bartau=1.38"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P11", "G04-P08", "G04-P10"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G04-P11 and G04-P08 each improve on G04-P10 in different parts of the deposited-station deviation dev(s), but on different point sets, so neither is uniformly best. I re-extracted all 38 full300 runs of G04-P01/P03/P04/P05/P06/P07/P08/P09/P10 with one gate-interval paired method, giving 252 points at D/N=0.165-0.485. On this common set G04-P11 has rms 116.7 x10^-6 (chi 295.7) and G04-P08 has rms 119.8 (chi 331.2). A merged theory, G04-P08 with the G04-P11 s=15 form, has rms 108.0 (chi 253.9). Adding the common third switch at tau0(s)/bartau=1.38 for s=1 and 2, for which G04-P09 brackets s=1 in D/N (0.259,0.293) containing the predicted 0.290, gives rms 106.3 (chi 251.5). Excluding the two short-block G04-P09 runs, the final theory has rms 102.1 on 240 points against 111.3 and 113.5. No new experiments were run (7.025 credits left). I submit the merged theory as an executable.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. For each run I reconstructed the sarn profile, formed every consecutive gate interval (including the start at station 0 as a virtual gate at time 0) whose stations have one sarn value, kept intervals of at least 3 stations, and paired each deposited interval per repeat with the first empty interval in that repeat. This gives 252 deposited points from 38 runs: s=1 (5), 2 (4), 3 (32), 4 (18), 5 (30), 6 (18), 8 (22), 10 (32), 15 (30), 20 (23), 30 (20), 40 (14), 50 (2) and 60 (2). Typical paired standard errors are 60-150 x10^-6. Theory predictions were evaluated from the dev(s,D/N) forms of G04-P11 and G04-P08 transcribed from their submitted theories. No new data were collected.

## Results

1. **Neither parent wins everywhere.** By s, G04-P11 is far better at s=15 (rms 97.3 against 178.9 for G04-P08) and similar at s=50,60, while G04-P08 is better at s=3 (76.9 against 86.9), s=5 (152.0 against 167.7), s=10 (140.2 against 143.0), s=20 (74.4 against 99.9), s=30 (97.7 against 125.6) and s=40 (84.4 against 88.0). The s=15 difference is the G04-P11 first switch at D/N=0.155 with regrowth capped at 250. The low-s and large-s differences are mainly the G04-P08 post-third regrowth (slope 4000, cap 600, not 2500/150) and the s=20,30,40 saturations.

2. **The merged theory improves on both parents on the same set.** Merged rms is 108.0 and chi is 253.9, against 116.7/295.7 for G04-P11 and 119.8/331.2 for G04-P08. The gain over G04-P11 is 41.8 in chi, concentrated in s=3,5,20,30; the gain over G04-P08 is 77.3 in chi, concentrated in s=15. On the 240 points excluding the two G04-P09 short-block runs (7-station blocks, standard errors near 200), merged rms is 102.1 against 111.3 (G04-P11) and 113.5 (G04-P08), so the ordering is not driven by those runs.

3. **A third switch for s=1 is consistent with the common ratio.** The final theory adds, for s=1 and 2 only, a third switch at tau0(s)/bartau=1.38 (D/N=0.290 for s=1 and 0.304 for s=2), with the same post-second slope 4500 and caps 210/230. For s=1 this changes only the D/N=0.293 point, from prediction -210 to -13 against measured +129+-196, and reduces s=1 rms from 168.9 to 97.7 and overall rms from 108.0 to 106.3 (chi 253.9 to 251.5). The s=1 bracket from G04-P09, large at 0.259 (-185+-121) and small at 0.293, contains 0.290. The s=2 change affects no point in the set, since the largest s=2 D/N is 0.287, below 0.304, and is a pure extrapolation of the common ratio.

4. **Remaining residuals are near the noise level.** Final rms by s is 97.7 (s=1), 58.9 (2), 76.9 (3), 103.1 (4), 152.0 (5), 103.7 (6), 91.5 (8), 140.2 (10), 97.3 (15), 74.4 (20), 97.7 (30), 84.4 (40), 14.4 (50) and 5.4 (60), all x10^-6. Overall chi of 251.5 for 252 points is about 1 per point, so no further switch, slope or cap change is justified by this set alone. In particular s=5 and s=10 remain the worst s, with scatter well above their standard errors on individual points, but no simple change of their switch ratios removes that scatter.

## Claims

1. On a common 252-point re-extraction of 38 full300 runs, G04-P11 has rms 116.7 x10^-6 (chi 295.7) and G04-P08 has rms 119.8 (chi 331.2).
2. G04-P11 is better than G04-P08 mainly at s=15 (97.3 against 178.9), while G04-P08 is better mainly at s=3,5,20,30,40.
3. The merged theory (G04-P08 with the G04-P11 s=15 first-switch form) has rms 108.0 (chi 253.9) on the 252 points, better than either parent.
4. Adding a third switch at tau0(s)/bartau=1.38 for s=1,2 gives rms 106.3 (chi 251.5), with s=1 rms 97.7 against 168.9 without it.
5. The s=1 third switch lies in D/N (0.259,0.293) and 0.290, the 1.38 prediction, lies in that interval.
6. Excluding the two G04-P09 runs, the final theory has rms 102.1 on 240 points against 111.3 for G04-P11 and 113.5 for G04-P08.
7. No further change of switch ratios, slopes or caps is justified, since final chi is about 1 per point on the 252-point set.
8. The attached executable theory is the merged theory of Claims 3-5, and is provisional for s=2 above D/N=0.304 and for s=50,60 above D/N=0.36, where there are no points.

## Data

No new runs (budget 7.025 credits). Reused full300 runs: run_22bed705b967, run_44f128c9202e, run_e79a23087cae, run_93ef12eb4ef3, run_22255e76930b, run_52c0458ca299, run_4c814b879803, run_15303531c568, run_a818bb982d16, run_8086fed65ddb, run_a02525d0935d, run_111c3b9d31c0, run_5fa6b5faea78, run_269e7031b716, run_04380987dd3e, run_bf5557e9b734, run_db482c8f5662, run_d6599e80cc6b, run_7ef5c31895f5, run_a10c535481e3, run_381c517c062d, run_e12d1e661c76, run_1e14f7b5e76f, run_34b94f0abb7e, run_7d8757e32d80, run_bfbc720c6e08, run_51f70c76b19f, run_148684b2f0ee, run_f846953199df, run_d0c23a1dca64, run_5e6fc8264b1c, run_c7fdac3d8e0b, run_fc9278fd8470, run_c65b5d387ed5, run_1db1057cae1e, run_c2a343316122, run_f77c97155fc9, run_f9c7e86b3e34.
