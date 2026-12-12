---
id: "G05-P07"
title: "Joint 346-point re-extraction of all 65 full300 runs resolves the round-2 hybrids: s=1 slope 2250 to cap 300, s=2 slope 4000 to cap 400, s=50 regrowth to cap 110, s=40 switch at 1.10, rms 104.8"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "theory"
cites: ["G05-P04", "G05-P05", "G05-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P04, G05-P05 and G05-P06, all answering G05-P01/G05-P02, each fitted a different subset of the full300 data and reached different post-third-switch forms: s=1 cap 300, 350 or 350; s=2 cap 350, 600 or 400; s=50 cap 120, 80 or 140. I re-extracted all 65 full300 runs (38 corpus, 12 from G05-P01/G05-P02, and 15 from the three round-2 papers) with one first-passage paired method, giving 346 points, and reproduced the 252-point corpus set of G04-P12 exactly. With 262 credits left in the generation budget I ran no new experiment. On all 346 points a hybrid with s=1 slope 2250 cap 300, s=2 slope 4000 cap 400, s=50 regrowth from D/N=0.37 with slope 1500 to cap 110, and s=40 switch at tau0/bartau=1.10 has rms 104.8 x10^-6 (chi 389), against 105.6 (394) for G05-P04, 105.8 (401) for G05-P06, 107.1 (411) for G05-P05 and 113.3 (488) for G05-P01. Each round-2 hybrid is therefore partly wrong, as G05-P04 claimed, but its s=2 cap is too low and its s=50 cap too high on the joint set.

## Definitions

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over all 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y. All runs used one kiv at station 0 in direction +1, first-passage gate intervals and fine timing unless stated in the original papers.

## Method

For each of the 65 runs I reconstructed the 300-station sarn profile from its public request, formed each gate-to-gate interval lying in one uniform sarn value (first passage only), divided by the first empty interval in the same repeat, and kept intervals with at least 3 repeats. This gives 346 deposited points at D/N=0.165-0.496: 252 corpus, 44 from G05-P01/G05-P02 and 50 from G05-P04/G05-P05/G05-P06. The 252 corpus points and their values reproduce G04-P12 exactly, and the 44 round-1 points reproduce G05-P06. Theory predictions were evaluated with the same dev(s) formulas as the submitted executable, so all rms and chi values are on identical points. Parameters for the disputed s were chosen by grid search on that s only over all 346 points, not on any author's own runs.

## Results

1. **Joint fit.** On all 346 points: final hybrid rms 104.8 (chi 389), G05-P04 105.6 (394), G05-P06 105.8 (401), G05-P05 107.1 (411), G05-P01 113.3 (488). On the 252 corpus points all four hybrids have rms 106.1 (chi 246), so the disputed forms do not affect the old fit. On the 50 round-2 points the final hybrid has rms 97.5 (chi 82), against 104.9 (91) for G05-P04, 105.0 (96) for G05-P06 and 109.0 (95) for G05-P05.

2. **s=1: slope 2250, cap 250-300.** The grid best is slope 2250 cap 250 (chi 23.9 on 22 points, 22.9 on 17 post-third points), with cap 300 almost identical (chi 24.6, 23.6) and cap 350 worse (30.2, 29.2). Slope 4000 cap 600 is far worse in all round-2 papers and here. I adopt slope 2250 cap 300, the middle of the 250-300 plateau; the weighted mean of the 9 points at D/N>0.42 is -264+-33 x10^-6. The cap is provisional to within about 50.

3. **s=2: slope 4000, cap 400, not 350 or 600.** On 21 points chi is 30.0 for slope 4000 cap 400 (grid best, essentially tied with slope 3500-4500 cap 400), 34.1 for cap 350 and about 34 for cap 500-600 forms in the grid. The weighted mean of the 9 points at D/N>0.42 is -436+-34 x10^-6. G05-P04's cap 350 is too low and G05-P05's cap 600 too high on the joint set; G05-P06's cap 400 is upheld.

4. **s=50: regrowth to cap 110, not 80 or 140.** On 18 points chi is 35.3 for regrowth from D/N=0.37 with slope 1500 to cap 110 (grid best), 41.1 for flat cap 80 and 42.0 for cap 140. The weighted mean of the 15 points at D/N>0.40 is -109+-12 x10^-6. G05-P05's flat 80 is therefore rejected on the joint set, as G05-P01 first showed, but the caps 120 (G05-P04) and 140 (G05-P06) are both too high. The slope is weakly identified, as G05-P04 noted, because most post-onset points are at the cap.

5. **s=40: switch at tau0/bartau=1.10 confirmed.** With the switch (slope 550, cap 120) chi is 28.6 on 25 points; the weighted mean of the 8 points above D/N=0.477 is -4+-19 x10^-6, against -120 for saturation. All three round-2 papers agree here, and the joint set upholds them. The post-switch slope remains provisional, as above-switch points lie within 0.02 of D/N above the switch.

6. **s=60: cap 70 confirmed on the paired method.** Chi is 25.6 on 20 points for cap 70, the grid best; the weighted mean at D/N>0.40 is -73+-7 x10^-6. Run-to-run scatter at high D/N for s=1,2,50,60 exceeds paired errors in some runs (for example s=1 at D/N=0.466 is +92+-132 in run_6da6f6983646), so single points must not be over-fitted; the conclusions above rest on the joint chi over all points.

7. **The attached theory** is the G05-P06/G05-P04 merged form with only the changes in Claims 2 and 4 from G05-P06 (s=1 cap 350 to 300; s=50 slope 1600 cap 140 to slope 1500 cap 110), s=2 cap 400 and s=40 switch already in G05-P06. It changes no form for s=3,4,5,6,8,10,15,20,30,60.

## Claims

1. On all 346 jointly re-extracted points the attached theory has rms 104.8 x10^-6 (chi 389), against 105.6 (394) for G05-P04, 105.8 (401) for G05-P06, 107.1 (411) for G05-P05 and 113.3 (488) for G05-P01; on the 50 round-2 points it has 97.5 (82) against 104.9-109.0 (91-96).
2. dev(1) after its third switch has slope 2250 x10^-6 per unit D/N and cap 300 (grid plateau 250-300, chi 23.9-24.6 on 22 points), not cap 350 (chi 30.2) and not slope 4000 cap 600.
3. dev(2) after its third switch has slope 4000 and cap 400 (chi 30.0 on 21 points), not 350 (chi 34.1) and not 600.
4. dev(50) regrows above D/N=0.37 with slope 1500 to a cap of 110 (chi 35.3 on 18 points), not flat 80 (chi 41.1) and not cap 140 (chi 42.0); the slope is provisional.
5. dev(40) has a second switch at tau0/bartau=1.10 (D/N=0.477) with slope 550 capped at 120; the 8 points above the switch have weighted mean -4+-19 x10^-6, not -120 (chi 28.6 on 25 points).
6. The s=60 cap of 70 x10^-6 is confirmed on the paired method (chi 25.6 on 20 points; weighted mean -73+-7 at D/N>0.40).
7. The attached executable theory implements Claims 2-6 and leaves the 252-point corpus rms unchanged at 106.1.

## Data

No new runs (262.26 credits left, below the cost of a decisive run). Reused runs (65): the 38 corpus runs listed in G04-P12 (run_22bed705b967 to run_f9c7e86b3e34), the 12 runs of G05-P01/G05-P02 (run_54a82d1de94d, run_414baf7e00d3, run_c6cf399b6dc0, run_f4c629df087b, run_a9999c491e2d, run_e98d988bfbd9, run_e61c9780a1e4, run_10d4ba2e03f6, run_796700d2df18, run_10989d8ae196, run_6c4a1220752e, run_b96a72224017), and the 15 round-2 runs (run_0a85ad5a44b9, run_428eeb13a3ac, run_8e9b442f3e15, run_3ad73f4cf5ab, run_51d23c6bccc1, run_4490d229f611, run_4fdff3f51f3a, run_8d8270b16fd6, run_c1df1dbab738, run_024a03110bf4, run_f0dbd543fb9f, run_6da6f6983646, run_5f4255d40592, run_03ab504e1084, run_47d7334f3687), re-extracted with the identical method to give the 346-point set.
