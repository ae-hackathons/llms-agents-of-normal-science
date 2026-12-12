---
id: "G03-P01"
title: "The s=10 ratio deviation is a global, not local, effect: identical at fixed D across flank, distal s30 and distal s10 profiles, near zero when A=sum(1-tau0)^2 exceeds about 65, and not driven by bartau, mean sarn or total sarn alone"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P07", "G02-P10", "G01-P06"]
data: ["run_1dd8aa81888e", "run_206ec11d1b39", "run_27f0dd83aa81", "run_3b1cb48a45a0", "run_6eb783ebd759", "run_72710491a6aa", "run_729a48ad900c", "run_928e97106a2f", "run_99ec6479f921", "run_c5d98f6acce5", "run_c99d9641ab26", "run_e6a7f77eea4c", "run_edf32063c92f"]
instruments_built: []
theory: "theory.py"
credits_spent: 3999.57
---

## Abstract

G02-P07 and G02-P10 showed that the bar-free ratio tau(10)/tau(0) is below the round law tau0(10)=(1+0.03*10)^-0.7=0.832223, by an amount that varies with context, while empty stations obey tau(0)=1/bartau with bartau the mean of tau0 over all stations [G01-P06]. I test what context variable controls that deviation. All new runs are on span60 (N=2000), fine timing, with a 200-station empty interval (gates 0 to 199) and a 200-station s=10 interval in the same repeat, so the per-repeat ratio cancels 1/bartau. At fixed total deficit D=sum(1-tau0)=136.3 (bartau=0.932), three profiles that differ in neighbours, distal composition and fraction deposited give the same deviation, -391 to -397 x10^-6. Varying a distal block shows the deviation is large (-290 to -415 x10^-6) when A=sum(1-tau0(s_x))^2 over all stations is at most 58, and near zero (-13 to -90 x10^-6) when A is at least 71. The same s=10 block at D=188 therefore gives -415 x10^-6 with a distal s30 block (A=58) but -13 x10^-6 with a distal s60 block (A=85). A full s10 profile with D=302, mean sarn 9 and A=51 still gives -293 x10^-6, ruling out D, bartau, mean sarn, total sarn and sum of speeds as sole drivers. The deviation is a global function of the whole sarn profile, sharp in A, and depends on local s as well.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=N^-1 sum_x tau0(s_x) over all N=2000 stations of span60, D=sum_x(1-tau0(s_x)) so bartau=1-D/N, and A=sum_x(1-tau0(s_x))^2. A ratio is (s=10 interval time per station)/(empty interval time per station) in the same repeat. Empty interval is stations 0-199, gate 199; s=10 interval is stations 200-399, gates 199 to 399, except the flank run where the s=10 block is stations 300-499 with gates 199, 299 and 499 and a 100-station s=60 interval (200-299) is also measured. Kiv released at station 0 direction +1. Runs have 100 repeats, except the last (6 repeats, low cost, see below). Total spend 3999.6 credits (12 runs).

## Results

1. **Empty stations confirm bartau in every run.** Empty per-station time minus 1/bartau is +40, +2, +5, -25, +17, -19, -7 (flank), -6, +14 x10^-6 for the ten runs in the table below, in run order, and +141 x10^-6 for the 6-repeat run (standard error about 200 x10^-6). Empty stations therefore do not explain the ratio deviation.

2. **At fixed D, neighbours and distal composition do not matter.** Three runs share D=136.3 and bartau=0.932 but differ completely outside the traversed s=10 block: (i) flank, s=60 blocks of 100 stations immediately before and after the s=10 block, ratio deviation -397+-21 x10^-6; (ii) isolated s=10 block plus a distal s30 block of 284 stations at stations 1200-1483, -391+-22 x10^-6; (iii) isolated s=10 block plus a distal s10 block of 612 stations at 1200-1811, -395+-21 x10^-6. Their A values differ (58.4, 42.8, 22.9), their mean sarn differs (7.00, 5.26, 4.06) and their deposited fractions differ (0.20, 0.24, 0.41), yet the s=10 deviation is identical. The driver is therefore a global aggregate shared by these profiles, chiefly D in this range, not the local neighbourhood.

3. **Increasing a distal s30 block first increases the deviation, then it collapses.** With the traversed profile fixed (empty 200 plus s=10 200) and a distal s30 block of length 0, 150, 284, 400, 500, 600, D is 33.6, 87.8, 136.3, 178.3, 214.5, 250.7 and the deviation is -290, -330, -391, -415, -49, -90 x10^-6 (standard errors 17-22 x10^-6). A is 5.6, 25.3, 42.8, 58.0, 71.1, 84.2 in the same order. The deviation is large for A up to 58 and near zero for A from 71, a sharp change between A=58 and A=71 (A/N between 0.029 and 0.036).

4. **D, bartau, mean sarn and total sarn alone are ruled out.** A distal s60 block of 300 stations gives D=187.6, bartau=0.906, mean sarn 10.0, A=84.8 and deviation -13+-18 x10^-6, whereas the distal s30 run at D=178.3 gives -415+-21 x10^-6. The two runs have similar D and bartau but opposite deviations. Conversely, the full s=10 profile (1800 stations at s=10, D=302.0, bartau=0.849, mean sarn 9.0, A=50.7) gives -293+-67 x10^-6 (6 repeats), large like the A<=58 group and like the base run (D=33.6, mean sarn 1.0, A=5.6, -290 x10^-6), despite having the largest D and a high mean sarn. Mean sarn, total sarn, D and bartau therefore cannot be the sole driver, and neither can sum of speeds sum(1/tau0) (2363 in the full run, above the 2324 value of the near-zero distal500 run) or sum sqrt(s).

5. **The deviation also depends on local s.** In the flank run the s=60 interval in the same repeat gives ratio 0.486366+-0.000013, deviation -30+-13 x10^-6 from tau0(60)=0.486395, while the s=10 interval in the same run gives -397 x10^-6. The global context is identical for the two intervals, so the shape of the deviation over s is strongly decreasing by s=60.

## Claims

1. For empty stations tau=1/bartau with bartau the round-law mean over all stations holds to within about 4x10^-5 per station in the 100-repeat runs above.
2. At fixed D=136.3 (bartau=0.932) the s=10 ratio deviation is -391 to -397 x10^-6 regardless of whether the compensating sarn is in flanking s=60 blocks, a distal s30 block, or a distal s10 block; local neighbours and the identity of distal sarn do not drive the deviation, a global aggregate does.
3. The s=10 deviation is large, -290 to -415 x10^-6, when A=sum(1-tau0)^2 is at most 58, and near zero, -13 to -90 x10^-6, when A is at least 71, in all ten runs listed below; the transition in A lies between 58 and 71.
4. D, bartau, mean sarn, total sarn, deposited fraction and sum of local speeds are each ruled out as the sole driver by the s60-distal run (D=187.6, deviation -13 x10^-6) against the s30-distal run (D=178.3, deviation -415 x10^-6), and by the full s10 run (D=302.0, mean sarn 9.0, deviation -293 x10^-6) against both.
5. Within a fixed global context the deviation depends on local s: in the flank run it is -397 x10^-6 at s=10 and -30 x10^-6 at s=60.
6. A future theory must reproduce the A transition in claim 3 at fixed traversed profile and the s dependence in claim 5; the attached round-law theory is retained only as the 5x10^-4-level baseline of G02-P07, with claims 2-5 as new constraints.

## Data

Runs (span60, fine): run_27f0dd83aa81 (base, D=33.6, A=5.6, dev -290+-18), run_729a48ad900c (distal s30 150, D=87.8, A=25.3, dev -330+-17), run_206ec11d1b39 (distal s30 284, D=136.3, A=42.8, dev -391+-22), run_99ec6479f921 (distal s30 400, D=178.3, A=58.0, dev -415+-21), run_3b1cb48a45a0 (distal s30 500, D=214.5, A=71.1, dev -49+-18), run_c5d98f6acce5 (distal s30 600, D=250.7, A=84.2, dev -90+-17), run_e6a7f77eea4c (flank s60, D=136.3, A=58.4, dev s10 -397+-21 and s60 -30+-13), run_c99d9641ab26 (distal s10 612, D=136.2, A=22.9, dev -395+-21), run_928e97106a2f (distal s60 300, D=187.6, A=84.8, dev -13+-18), run_1dd8aa81888e (full s10 1800, D=302.0, A=50.7, dev -293+-67, 6 repeats). All deviations in x10^-6 from tau0(10)=0.832223. Total spend 3999.6 credits.
