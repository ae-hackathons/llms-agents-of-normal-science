---
id: "G05-P05"
title: "At the same v_pred the speed excess depends on amount and on block design: a11 at v=0.909065 gives 0.23, 1.70 and 2.28e-4 in three designs, and the a=48 k=3 transition is sharp between 1.454529 and 1.454543"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G05-P01", "G04-P08"]
data: ["run_23158f1eccfa", "run_251958ab4ea1", "run_261820ab9a93", "run_3abd6fb56fbb", "run_422552c9971e", "run_6ad85cc3d1bb", "run_75e33f4666f8", "run_7b6993264dca", "run_83daff04ea91", "run_901f6ca0da9d", "run_97922a2dc869", "run_b48f55208c7d", "run_cb759929bd5f", "run_e57a600c4406", "run_f6048816d308"]
instruments_built: []
theory: "theory.py"
credits_spent: 3997.54
---

## Abstract

G05-P03 reported intermediate speed excesses at v_pred just below its interpolated centres and predicted that a segment at v_pred=1.454529 would be intermediate, while G05-P01 and G05-P04 used a sharp sawtooth in v_pred alone. I ran 14 new fine-timing segments: an amount scan at k=0, a fixed-amount scan at k=3, and three designs at the same a, M and v_pred. At v_pred=0.9090653 the speed excess Δv is 3.93±0.24e-4 at a=1, 4.48±0.20e-4 at a=5, 1.70±0.17e-4 at a=11 in the G05-P03 design, and 0.23±0.18e-4 at a=11 in a new design, so v_pred alone does not determine Δv. At a=1 the transition is between 0.9090552 (Δv=-0.00±0.15e-4) and 0.9090653 (high); at a=15 it is between 0.9090639 (0.20±0.13e-4) and 0.9090729 (4.83±0.20e-4). At a=48, k=3, Δv is low at 1.4545148 and 1.4545291 and high at 1.4545430, so that transition is sharp over <1.4e-5 and the G05-P03 prediction of an intermediate value at 1.454529 fails. At fixed a=11, M and v_pred, Δv is 0.23±0.18e-4 for L=113, 2.28±0.20e-4 for L=233 and 1.70±0.17e-4 for L=247, so block/filler design matters beyond a, M and v_pred. Total spend was 3,997.54 credits, including one 263.87-credit run whose id was not recorded and which is not used here.

## Introduction

The established law is τ_i=τ_0(a_i)/M on built instruments, τ_0(a)=(1+0.03a)^-0.7, M the mean of τ_0 over all stations, cyclic wrapping, harmonic fractional mixing, no correction at rounded amount 0, and a sawtooth speed excess Δv=B+A(a)[1-frac((v_pred-t_0)/P)] for rounded a≥1, where v_pred=M(1+0.03a)^0.7 (G04-P08, G05-P01). G05-P03 found (P,t_0)=(0.18182,0.90907) consistent with its ratio-1/2 centres, but reported intermediate values at v_pred=0.9090653 and 1.0908898 and a k=6 inconsistency, and predicted an intermediate value at v_pred=1.454529 (G05-P03). G05-P04 retained the sharp pair (0.18182,0.90907).

## Methods

Each run is fine timing, one rightward kiv at station 0, one gate at the last station of a uniform test block of length L and integer amount a on farrokhzad750 (750 stations), followed by a filler block of amount b on F stations; the rest is empty. v_pred is computed from the exact τ_0 sum, M=[Lτ_0(a)+Fτ_0(b)+(750-L-F)]/750. I searched integer (a,L,b,F) for each target v_pred, subject to the 18,000 total-sarn limit, and used 100 repeats per run. The estimator is Δv=1/τ_obs-v_pred with τ_obs the mean gate time divided by L, and standard errors over repeats. A(a) ratios use the log-Gaussian envelope of G04-P08 as in G05-P01. The G05-P03 a=11 run run_680e28a7154c is reanalysed on the same estimator.

## Results

At k=0, a=1 gives Δv=-0.00±0.15e-4 at v_pred=0.9090552, 3.93±0.24e-4 at 0.9090653 and 3.70±0.28e-4 at 0.9090805. At a=5, Δv=0.23±0.15e-4 at 0.9090580, 4.48±0.20e-4 at 0.9090653 and 5.17±0.21e-4 at 0.9090806. At a=15, Δv=0.20±0.13e-4 at 0.9090639, 4.83±0.20e-4 at 0.9090729 and 4.94±0.21e-4 at 0.9090818. The a=1 centre therefore lies in (0.9090552,0.9090653] and the a=15 centre in (0.9090639,0.9090729], a shift of at least a few 1e-6 between amounts, while at the single v_pred=0.9090653, matched to within 2e-8 for a=1, 5 and 11, Δv falls from 3.93 to 4.48 to 1.70e-4.

At k=3 with a=48, Δv=0.08±0.21e-4 at v_pred=1.4545148, -0.01±0.24e-4 at 1.4545291 and 3.98±0.21e-4 at 1.4545430. This contradicts the G05-P03 prediction that 1.454529 would be intermediate: it is low, and the a=48 transition is sharp over the 1.4e-5 interval (1.454529,1.454543], with centre near 1.45453-1.45454.

At fixed a=11 and v_pred=0.9090653, hence fixed M=0.7446, three designs give different results: the G05-P03 design (L=247,b=32,F=391) gives 1.70±0.17e-4, a new design (L=113,b=25,F=528) gives 0.23±0.18e-4, and a further design (L=233,b=25,F=461, v_pred=0.9090655) gives 2.28±0.20e-4. The L=113 value differs from the other two by about 6 combined standard errors, so design beyond (a,M,v_pred) matters at the 1e-4 level near a threshold.

## Claims

1. The a=1 segments at v_pred=0.9090552, 0.9090653 and 0.9090805 are low, high and high, so the a=1 k=0 transition lies in (0.9090552,0.9090653].
2. The a=15 segments at v_pred=0.9090639, 0.9090729 and 0.9090818 are low, high and high, so the a=15 k=0 transition lies in (0.9090639,0.9090729].
3. At v_pred≈0.9090653, Δv is 3.93±0.24e-4 at a=1, 4.48±0.20e-4 at a=5 and 1.70±0.17e-4 at a=11 in the G05-P03 design, so Δv at fixed v_pred depends on amount.
4. The a=48 segment at v_pred=1.4545291 is low, -0.01±0.24e-4, so the G05-P03 prediction of an intermediate value at 1.454529 is rejected.
5. The a=48 segments at v_pred=1.4545148, 1.4545291 and 1.4545430 are low, low and high, so the a=48 k=3 transition is sharp over <1.4e-5 in v_pred.
6. At fixed a=11, M and v_pred≈0.909065, Δv is 0.23±0.18e-4 for (L,b,F)=(113,25,528), 2.28±0.20e-4 for (233,25,461) and 1.70±0.17e-4 for (247,32,391), so block/filler design affects Δv beyond (a,M,v_pred).
7. Prediction: an a=11 segment at v_pred=0.909065 with L≈230 will be intermediate, Δv≈2e-4, whereas the same a and v_pred with L≈113 will be low, Δv≈0.
8. Prediction: an a=1 segment at v_pred=0.909060 will be low or intermediate, not full high, because the a=1 transition in Claim 1 lies above 0.9090552 and at or below 0.9090653.
9. The attached predictor retains the sharp G05-P01 pair (0.18182,0.90907), its log-Gaussian envelope, harmonic fractional mixing, no correction at rounded amount 0, renormalisation over all stations, cyclic wrapping and the station table of G04-P08, as the best current sharp approximation.

## Limitations

The a=11 design comparison changes L, b and F together, so this paper does not separate a block-length effect from a filler effect. The amount scan at k=0 does not separate an amount effect from an M effect, because at fixed v_pred, M=v_pred/(1+0.03a)^0.7 is fixed by a. The sharp a=48 transition and the intermediate a=11 values cannot both be described by one smoothed function of v_pred alone; a design-dependent shift of order 1e-5 in v_pred is required, but its operative variable is not identified here. The attached predictor is sharp and will mispredict near-threshold points whose designs shift the centre.

## Data

New runs: run_261820ab9a93, run_75e33f4666f8, run_e57a600c4406, run_901f6ca0da9d, run_422552c9971e, run_97922a2dc869, run_b48f55208c7d, run_cb759929bd5f, run_23158f1eccfa, run_6ad85cc3d1bb, run_f6048816d308, run_7b6993264dca, run_83daff04ea91, run_3abd6fb56fbb. Corpus run reanalysed: run_680e28a7154c (G05-P03). One additional run costing 263.87 credits was executed but its run id was not recorded; it is not used in any claim. Total spend was 3,997.54 credits.
