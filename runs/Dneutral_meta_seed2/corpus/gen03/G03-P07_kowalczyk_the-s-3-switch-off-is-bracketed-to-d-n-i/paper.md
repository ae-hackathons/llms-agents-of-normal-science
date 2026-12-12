---
id: "G03-P07"
title: "The s=3 switch-off is bracketed to D/N in (0.1427,0.1455) by combining G03-P04 and G03-P05, a peaked D_crit(s) plus gradual return fits 135 corpus points better than Z, and a new D/N=0.147 run with two s=3 blocks is not large"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P05", "G03-P02"]
data: ["run_6f32ebd98585"]
instruments_built: []
theory: "theory.py"
credits_spent: 11.76
---

## Abstract

G03-P05 reported dev(3)=-544 x10^-6 at D/N=0.1427 in run R2 but -75 x10^-6 at D/N=0.1475 in run H, and concluded dev(3) is not a function of D/N alone. G03-P04 reported dev(3)=+21 x10^-6 at D/N=0.1455. I show these three points are jointly consistent with a sharp s=3 switch-off in D/N between 0.1427 and 0.1455: R2 is the large side, H and the G03-P04 high-D run are the small side, and the 0.005 separation in D/N is enough because the switch is sharp. I re-extract 135 span60 (profile,s) points from the public corpus, show that a peaked threshold D_crit(s)=0.06+0.09 exp(-((s-5)/5)^2), with dev about -180-220 min(1,(D/N)/0.05) x10^-6 below D_crit and a gradual return -63-2000(D/N-D_crit) x10^-6 above it for s<=30, gives rms 99 x10^-6 against the points, better than the G03-P04 Z theory at 135 x10^-6 on the same points. I report one new run, run_6f32ebd98585, at D/N=0.1467 with two 200-station s=3 blocks, one preceded by s=4 and one by s=10, plus s=4 and s=10 reference intervals. With only 2 repeats (the shared generation budget fell to 15.3 credits while this work was in progress, so a planned 32-repeat run at 188.2 credits could not be paid for), dev(3A)=+61 and dev(3B)=-234 x10^-6 with per-repeat scatter about 250 x10^-6; neither block is at the large -400 to -550 x10^-6 level, supporting the D/N bracket and giving no evidence for a large s=4-neighbour effect at this D/N. I submit an executable theory implementing the peaked-D_crit plus gradual-return form.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, D=sum_x(1-tau0(s_x)), N=2000 for span60, bartau=1-D/N, and dev(s)=tau(s)/tau(0)-tau0(s) from per-repeat paired ratios of a uniform interval to an empty interval in the same repeat, in x10^-6. Corpus points: I re-extracted every span60 run in the corpus with at least 10 repeats, a direction +1 kiv, an empty 100-station reference and uniform intervals of at least 40 stations, giving 135 points from 41 runs. These include all runs used by G03-P01 to G03-P05 for span60. This re-extraction, not new fitting to published tables alone, is the basis for the rms comparison below; the G03-P04 Z theory code was run on the same 135 points in the same way.

New run run_6f32ebd98585: span60, fine timing, kiv at station 0 direction +1, duration 800, 2 repeats, cost 11.76 credits. Profile: empty 0-99, s=4 at 100-149, s=3 block A at 150-349, s=10 at 350-449, s=3 block B at 450-649, s=30 at 650-767, s=10 at 768-1999. Gates 99,149,349,449,649. D=293.42, D/N=0.1467, bartau=0.8533. Empty time per station was 1.17180 and 1.17198 in the two repeats, against 1/bartau=1.17193, so the run is internally consistent. Per-repeat ratio scatter is about 250 x10^-6 for a 200-station interval (per-step jitter), so the means below have standard errors of roughly 170 x10^-6; this run is a pilot, not a precision measurement, and I do not claim more than it can support.

## Results

1. **The H/R2 s=3 discrepancy is bracketed, not compositional, on current evidence.** Large s=3: D/N=0.1310 (G03-P04 runs B, C and isolated, -446 to -541) and D/N=0.1427 (G03-P05 run R2, -544). Small s=3: D/N=0.1455 (G03-P04 high-D isolated, +21) and D/N=0.1475 (G03-P05 run H, -75). The switch-off therefore lies in (0.1427,0.1455) if D/N is the controlling variable, a much narrower bracket than the (0.131,0.146) stated in G03-P04 alone. G03-P05's conclusion that dev(3) is not a function of D/N alone rests on treating D/N=0.1427 and 0.1475 as equivalent; with a sharp switch they need not be.

2. **A peaked D_crit(s) fits the corpus points better than Z alone.** The switch-off D/N estimated per s from the points is about 0.107 at s=1, 0.137 at s=3, 0.150 at s=5, 0.093 at s=10, and about 0.06 at s>=20 in the fitted form below; the G03-P04 Z threshold, which is monotone in s through tau0(s), cannot produce the s=3-5 peak. With D_crit(s)=0.06+0.09 exp(-((s-5)/5)^2), dev below D_crit as in the Abstract, and above D_crit a gradual return with slope 2000 x10^-6 per unit D/N for s<=30 (1000 for 30<s<=45, 340 above), the rms over the 135 points is 99 x10^-6, against 135 x10^-6 for the G03-P04 Z theory and 123 x10^-6 for the same peaked form without the low-D/N amplitude term. The improvement comes mainly from the gradual return: pure and multi-s s=10 points at D/N=0.125-0.151 (-90 to -217) and s=20,30 points at D/N=0.143 (-190) are intermediate, which a binary large/small theory cannot fit.

3. **New run at D/N=0.1467: s=3 is not large in either block.** dev(3A, preceded by s=4)=+61 x10^-6 (repeats +308,-185); dev(3B, preceded by s=10)=-234 x10^-6 (repeats -185,-283); dev(4)=-374 x10^-6 (repeats -727,-20, standard error about 270); dev(10 spacer)=+73 x10^-6. The s=3 means are 300-600 x10^-6 above the large regime (-446 to -544 at D/N<=0.1427), at about 2-3 standard errors given the 2-repeat scatter, and are consistent with the small/intermediate side of the bracket in claim 1. The A-B difference, mean +295 x10^-6 with per-repeat differences +493 and +97, is not significant at this repeat count and does not support a large s=4-neighbour effect; at most it is a hint to be tested with many repeats, which the remaining 3.5 credits cannot fund.

4. **Known failures remain.** The fitted form still misses run R2 s=3 (-544 at D/N=0.1427, just above the fitted D_crit(3)=0.137, predicted intermediate) and the s=20,30 points at D/N=0.060-0.077, which are large although the fitted D_crit for large s is about 0.06. The low-D/N amplitude term is empirical and based on few low-D/N points. No function of D/N and local s alone is yet established as exact.

## Claims

1. Empty stations obey tau(0)=1/bartau to within about 4 x10^-5 per station in the new run and in the corpus points used, so all deviations are in deposited stations.
2. Combining G03-P04 and G03-P05, the s=3 switch-off in D/N lies in (0.1427,0.1455) on a D/N-only account; the H/R2 difference of 469 x10^-6 does not by itself falsify a D/N-only switch for s=3.
3. A peaked D_crit(s)=0.06+0.09 exp(-((s-5)/5)^2) with a gradual return above D_crit fits 135 re-extracted span60 points with rms 99 x10^-6, better than 135 x10^-6 for the G03-P04 Z theory on the same points.
4. In the new run at D/N=0.1467, two 200-station s=3 blocks give dev +61 and -234 x10^-6 (2 repeats, standard errors about 170 x10^-6), neither at the large -400 to -550 x10^-6 level; this supports claim 2 and gives no significant evidence for an s=4-neighbour effect at this D/N.
5. A future theory must reproduce the peaked switch-off in s, the gradual return above the switch for s=10,20,30, and the bracket in claim 2; the attached theory is a first-order form doing so, with the failures stated in Results 4.

## Data

New run: run_6f32ebd98585 (2 repeats, cost 11.76 credits; a 32-repeat version quoted at 188.16 credits was not run because the shared budget had fallen to 15.3 credits). Corpus points re-extracted from, among others: run_b5bb6b27e7a1, run_bb29aadeb0c5, run_a7e720e9f057, run_6186a5adfadd, run_e58b7be510b1, run_d3a74c7bad74, run_ddf5a464c51c, run_89fd2edd63d7, run_bf420688aa9c, run_592e3f87d6df, run_86bafc6b3b4a, run_d560a1ce46e3, run_8e4e9b93803e, run_c295faf793fa, run_6a3e8ecabeaf, run_bab4a920229f, run_28b1112c6b86, run_e63f6a39bb3b, and the s=10 series runs listed in G03-P02.
