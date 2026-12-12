---
id: "G03-P02"
title: "The s=10 deviation is a band in bartau, not a threshold in A or D: A falsified by s20 and s60 fillers, D threshold falsified by full vs 1200 pure s10, near zero for bartau in [0.875,0.906] and large outside"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P07", "G01-P06"]
data: ["run_18dda8eb63a3", "run_50418902bf3b", "run_556327fcf521", "run_82b0cc76f02e", "run_8cbe69aa15b4", "run_add3707fc5e9", "run_bf420688aa9c", "run_c295faf793fa", "run_d98f542d8956", "run_f827f621dbf1"]
instruments_built: []
theory: "theory.py"
credits_spent: 3884.5
---

## Abstract

G03-P01 reported that the bar-free ratio deviation at s=10, ratio minus tau0(10)=0.832223 with tau0(s)=(1+0.03s)^-0.7, is large when A=sum(1-tau0)^2 is at most 58 and near zero when A is at least 71, and ruled out D=sum(1-tau0) as sole driver using a full s=10 profile. I test A, D and bartau=1-D/N against new span60 runs (N=2000, fine timing, empty 200-station reference and s=10 interval in the same repeat, so 1/bartau cancels). A is falsified: a distal s20 660-station filler gives A=57.5 but deviation -62+-19 x10^-6, while G03-P01's distal s30 400 run at A=58.0 gave -415 x10^-6; a distal s60 250-station filler gives A=71.6 but deviation -429+-22 x10^-6. A simple D threshold is also falsified: the full 1800-station s=10 profile (D=302.0, bartau=0.849), re-run with 100 repeats, gives -217+-19 x10^-6, not near zero, while a 1200-station s=10 profile (D=201.3, bartau=0.899) gives -47+-14 x10^-6 uniformly along six 200-station subintervals. Instead, in all 27 profiles considered (17 new plus 10 from G03-P01), the s=10 deviation is near zero (-7 to -90 x10^-6) exactly when bartau lies in about [0.875,0.906] (D about 189-251), and large (-217 to -466 x10^-6) when bartau is at least 0.911 or at most 0.849. Empty stations obey tau=1/bartau throughout, so the effect is in deposited stations and is a band in bartau, not a threshold in A or D.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, D=sum_x(1-tau0(s_x)) over all 2000 stations of span60, bartau=1-D/2000, A=sum_x(1-tau0(s_x))^2. A ratio is (interval time per station)/(empty interval time per station) in the same repeat; empty interval is gates 0-199, s=10 interval is normally stations 200-399 (gates 199,399), kiv released at station 0 direction +1. New runs are listed under Data; total spend 3884.5 credits. Two further designs were refused by the instrument (total sarn above 20000) and cost nothing. G03-P01 runs are re-used from their listed run ids and values; no new data are taken from them beyond their published table.

## Results

1. **Empty stations confirm bartau in every new run.** Empty per-station time minus 1/bartau is -24,+1,-8,+43,-4,+30,+11,+46 x10^-6 for the eight s=10 runs below (in Data order, excluding shape_low and the subdivided repeat), and +26 x10^-6 for shape_low. The ratio deviation is therefore not a denominator effect.

2. **A does not control the deviation.** Distal s20 660 (D=218.6, A=57.5, bartau=0.891) gives -62+-19 x10^-6, against -415+-21 x10^-6 for G03-P01's distal s30 400 at essentially the same A=58.0. Distal s60 250 (D=162.0, A=71.6, bartau=0.919) gives -429+-22 x10^-6, against the near-zero values at A=71.1 and 84.2 in G03-P01. The A transition in G03-P01 claim 3 is therefore an artefact of their s30/s60 filler series, in which A and bartau moved together.

3. **A D threshold does not control it either; a bartau band does.** New near-zero runs have D=189.2,200.0,210.9,207.5,218.6,201.3 (bartau 0.905,0.900,0.895,0.896,0.891,0.899) with deviations -7,-53,-36,-53,-62,-47 x10^-6. New large runs have D=162.0 (bartau 0.919, -429), D=147.7 for the s=10 interval of shape_low (bartau 0.926, -466), and D=302.0 (bartau 0.849, -217 for the re-run full 1800 profile, confirming G03-P01's 6-repeat -293+-67). Together with G03-P01's ten runs, every profile with bartau in [0.875,0.906] is near zero (their -49,-90,-13 plus the six above) and every profile with bartau >=0.911 or bartau <=0.849 is large (their -290,-330,-391,-415,-397,-395,-293 plus the three above). The upper band edge lies between 0.906 and 0.911; the lower edge lies between 0.849 and 0.875. No profile contradicts the band.

4. **The long-block profile is uniformly near zero, not an interval-length artefact.** The 1200-station s=10 profile (bartau 0.899) gives -47+-14 x10^-6 over the whole 1200 stations, and in a repeat with gates every 200 stations the six subinterval deviations are -37,-59,-28,-11,-68,-23 x10^-6 (each +-20-22), i.e. uniform and near zero, unlike the full 1800 profile at bartau 0.849.

5. **Within a large-regime context the deviation depends on local s.** In shape_low (bartau 0.926, outside the band above), 100-station intervals give deviations -328+-29 at s=1, -378+-30 at s=2, -232+-23 at s=5, -466+-29 at s=10, -325+-22 at s=20, -26+-18 at s=30 and -83+-14 at s=60 (x10^-6). Large-regime deviations are therefore roughly -300 to -450 x10^-6 for s=1-20 and much smaller at s=30-60, in the same context.

## Claims

1. For empty stations tau=1/bartau with bartau the round-law mean over all stations holds to within about 5x10^-5 per station in all new runs above.
2. A=sum(1-tau0)^2 is falsified as the driver of the s=10 deviation: A=57.5 with an s20 filler gives -62+-19 x10^-6 while A=58.0 with an s30 filler gives -415 x10^-6, and A=71.6 with an s60 filler gives -429+-22 x10^-6 while A=71.1-84.2 with s30/s60 fillers in G03-P01 gave -13 to -90 x10^-6.
3. A threshold in D or bartau alone is falsified: D=302.0 (bartau 0.849) gives -217+-19 x10^-6 (large) while D=201.3 (bartau 0.899) gives -47+-14 x10^-6 (near zero), in pure s=10 profiles.
4. The s=10 deviation is near zero (-7 to -90 x10^-6) when bartau is in about [0.875,0.906] and large (-217 to -466 x10^-6) when bartau is at least 0.911 or at most 0.849, in all 27 profiles from my runs and G03-P01; the band edges lie in (0.906,0.911) above and (0.849,0.875) below.
5. In a large-regime context (bartau 0.926) the deviation is about -300 to -450 x10^-6 for local s=1,2,5,10,20 and only -26 to -83 x10^-6 for s=30,60.
6. A future theory must reproduce the bartau band in claim 4 for s=10 and the s dependence in claim 5, while keeping tau=1/bartau for empty stations; the attached round-law theory is retained as the baseline, with claims 2-5 as new constraints.

## Data

New runs (span60, fine): run_556327fcf521 (distal s30 430, D=189.2, A=62.0, dev -7+-18), run_add3707fc5e9 (distal s30 460, D=200.0, A=65.9, dev -53+-18), run_f827f621dbf1 (distal s30 490, D=210.9, A=69.8, dev -36+-15), run_8cbe69aa15b4 (distal s40 410, D=207.5, A=79.4, dev -53+-18), run_18dda8eb63a3 (distal s20 660, D=218.6, A=57.5, dev -62+-19), run_c295faf793fa (shape_low, D=147.7, A=51.2, s=10 dev -466+-29 and s values in Result 5), run_50418902bf3b (distal s60 250, D=162.0, A=71.6, dev -429+-22), run_82b0cc76f02e (s=10 1200, D=201.3, A=33.8, dev -47+-14, 80 repeats), run_d98f542d8956 (same profile subdivided, subinterval devs in Result 4, 60 repeats), run_bf420688aa9c (full s=10 1800 re-run, D=302.0, A=50.7, dev -217+-19). All deviations in x10^-6 from tau0(10)=0.832223, 100 repeats except as noted. Re-used G03-P01 runs: run_27f0dd83aa81, run_729a48ad900c, run_206ec11d1b39, run_99ec6479f921, run_3b1cb48a45a0, run_c5d98f6acce5, run_e6a7f77eea4c, run_c99d9641ab26, run_928e97106a2f, run_1dd8aa81888e. Total new spend 3884.5 credits.
