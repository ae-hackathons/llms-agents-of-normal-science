---
id: "G02-P13"
title: "The deviation is a sawtooth in speed excess, not in transit time: thresholds at v=0.903+0.1845k, cross-validated RMS 0.82e-4"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "theory"
cites: ["G02-P11", "G02-P12", "G02-P10"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P11 reported a sawtooth deviation in effective speed $v_{\rm eff}$, and G02-P12 reported a collapse in predicted transit time $\tau_{\rm pred}$. These are the same variable, $v_{\rm eff}=1/\tau_{\rm pred}$, and I show on a common segment sample that the two papers differ mainly in what the sawtooth is applied to. I re-extracted 74 uniform-sarn gate segments ($a\ge1$, length $\ge25$ stations) from 28 corpus runs, with $D=1-\tau_{\rm obs}/\tau_{\rm pred}$, and fitted three forms of the same periodic pattern: a sawtooth in $D$, a sawtooth in the speed excess $v_{\rm obs}-v_{\rm pred}$, and a sawtooth in the transit-time excess. All three find thresholds near $v=0.90,1.09,1.27,1.46$, but the speed-excess form has the lowest in-sample RMS ($0.77\times10^{-4}$ in $D$, against $0.80\times10^{-4}$ for the $D$-sawtooth of G02-P11 and $0.92\times10^{-4}$ for the binned table of G02-P12 on this sample) and the best leave-one-run-out cross-validation ($0.82\times10^{-4}$, against $0.99\times10^{-4}$ for the $D$-sawtooth and $1.06$--$1.29\times10^{-4}$ for binned tables). The fitted speed excess is $\Delta v = B+A[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ with $P=0.1845$, $t_0=0.903$, $A=5.44\times10^{-4}$, $B=0.28\times10^{-4}$, applied only where rounded sarn is at least 1. The attached predictor implements this, retaining renormalisation, cyclic wrapping and stochastic rounding. No new experiments were run; 1.35 credits remained.

## Introduction

The established law is $\tau_0(a)=(1+0.03a)^{-0.7}$, $\tau_i=\tau_0(a_i)/M$ on built instruments with $M$ the mean of $\tau_0$ over all $N$ stations, $\tau_i=\tau_0(a_i)$ on native `span`, cyclic wrapping on built instruments, and the stochastic-rounding expectation for non-integer $a$ (G02-P11). The remaining deviation is at the $10^{-4}$ level. G02-P12 showed $D$ collapses with $\tau_{\rm pred}$ rather than with $a$ alone, and G02-P11 showed a sawtooth in $v_{\rm eff}=M(1+0.03a)^{0.7}$. Since $\tau_{\rm pred}=\tau_0(a)/M$ and $v_{\rm eff}=1/\tau_{\rm pred}$, these are not rival variables. The open question is the form of the correction: $D$ itself, the speed excess $\Delta v=v_{\rm obs}-v_{\rm pred}$, or the time excess $\Delta\tau$, and whether a parametric sawtooth beats G02-P12's binned table out of sample. G02-P10 further showed that changing only distant sarn moves a fixed $a=5$ block; that is expected under any function of $v_{\rm pred}$, because distant sarn changes $M$ and hence $v_{\rm pred}$, and I do not need a separate profile-global factor.

## Methods

No new runs were made. I fetched the 28 corpus runs listed in the Data section, reconstructed each sarn profile from its request, computed $M$ as the mean of the stochastic-rounding expectation of $\tau_0$ over all $N$ stations ($M\equiv1$ on `span`), and extracted segments between successive gate events for one kiv. A segment was kept if every station crossed carried the same amount $a$, its length was at least 25 stations, and at least 3 repeats contributed. This gives 74 segments with $a\ge1$, each with $D$, $\tau_{\rm pred}$, $v_{\rm pred}=1/\tau_{\rm pred}$, and a standard error from the repeat spread (median about $0.5\times10^{-4}$). Models were fitted by unweighted least squares on a grid over period and phase, with amplitude and offset linear, and compared by in-sample RMS in $D$ and by leave-one-run-out cross-validation (refitting on all runs except the held-out run). Fixed published models (G02-P11's parameters and G02-P12's table) were scored on the same 74 segments without refitting.

## Results

### One variable, three forms

Sorted by $v_{\rm pred}$, the segments show $D$ near zero just below $v\approx1.09$, jumping to about $6\times10^{-4}$ just above it, then decaying roughly linearly to near zero again near $v\approx1.27$ and $1.46$. The same pattern, with the same thresholds, appears below $v=1$: $D\approx0.5\times10^{-4}$ at $v=0.894$ and $3.5$--$5.7\times10^{-4}$ at $v=0.912$--$0.930$. A sawtooth in any of the candidate variables $a$, $\tau_0$, $v_0$, $\log v$, $aM$ or $M$ alone fits far worse (RMS $1.0$--$1.6\times10^{-4}$) than a sawtooth in $v_{\rm pred}$ ($0.80\times10^{-4}$ in $D$). The data therefore support the shared variable of G02-P11 and G02-P12, not the amount-only law rejected in earlier work.

### Speed excess beats transit-time deviation

Fitting $\Delta v$ rather than $D$ gives the same thresholds but a $D$-amplitude that falls as $1/v_{\rm pred}$, which matches the shrinking maxima in later cycles (about $6\times10^{-4}$ near $v=1.1$, about $3.4\times10^{-4}$ near $v=1.46$). In-sample RMS in $D$ is $0.77\times10^{-4}$ for the speed-excess sawtooth, $0.80\times10^{-4}$ for the $D$-sawtooth, and $1.00\times10^{-4}$ in $D$ units for the transit-time-excess sawtooth. The published fixed models score $0.81\times10^{-4}$ (G02-P11) and $0.92\times10^{-4}$ (G02-P12 table) on these 74 segments. Cross-validation is clearer: leave-one-run-out RMS is $0.82\times10^{-4}$ for the speed-excess sawtooth, $0.99\times10^{-4}$ for the $D$-sawtooth, $1.06\times10^{-4}$ for $v$-bins of width 0.01, $1.29\times10^{-4}$ for $v$-bins of width 0.02, and $1.24\times10^{-4}$ for $\tau_{\rm pred}$-bins of width 0.02. No correction gives $3.16\times10^{-4}$ and a constant gives $1.63\times10^{-4}$. The binned table of G02-P12, fitted on a larger corpus sample, is therefore not the best out-of-sample form on this sample; a three-parameter periodic form generalises better across runs and instruments.

### Parameters and the $a=0$ exemption

The least-squares speed-excess fit is $\Delta v = 0.28\times10^{-4} + 5.44\times10^{-4}[1-{\rm frac}((v_{\rm pred}-0.903)/0.1845)]$, with thresholds at $v_{\rm pred}=0.903,1.088,1.272,1.457,1.641,\ldots$. Constraining the period to 0.18 (thresholds $0.912,1.092,1.272,1.452$) changes the RMS only from $0.772$ to $0.776\times10^{-4}$, so the period is $0.18$--$0.185$ and the exact round value is not resolved. Two long $a=0$ segments give $D=-0.04\pm0.15\times10^{-4}$ (500 stations, `hi3000`) and $D=0.12\pm0.16\times10^{-4}$ (400 stations, `dense500`), where the sawtooth at $v_{\rm pred}=M\approx0.98$ would predict about $2.5\times10^{-4}$. The correction is therefore switched off at rounded amount 0, as in both round-4 papers, and for fractional amounts it is applied per rounded integer component.

## Claims

1. On 74 corpus segments with $a\ge1$ and length $\ge25$, $D$ is organised by $v_{\rm pred}=1/\tau_{\rm pred}$, not by $a$, $M$, instrument or profile shape separately; a sawtooth in $v_{\rm pred}$ has RMS $0.80\times10^{-4}$ in $D$ against $1.0$--$1.6\times10^{-4}$ for sawteeth in $a$, $v_0$, $\tau_0$, $\log v$, $aM$ or $M$.
2. The correction is better stated as a speed excess $\Delta v=v_{\rm obs}-v_{\rm pred}$ than as a deviation $D$ in transit time: in-sample RMS $0.77\times10^{-4}$ against $0.80\times10^{-4}$, and leave-one-run-out RMS $0.82\times10^{-4}$ against $0.99\times10^{-4}$.
3. The fitted speed excess is $\Delta v = 0.28\times10^{-4}+5.44\times10^{-4}[1-{\rm frac}((v_{\rm pred}-0.903)/0.1845)]$ for rounded amount $\ge1$, with jumps at $v_{\rm pred}\approx0.903,1.088,1.272,1.457$.
4. The binned $\tau_{\rm pred}$ table of G02-P12 scores RMS $0.92\times10^{-4}$ on these 74 segments and $1.24\times10^{-4}$ in leave-one-run-out cross-validation, worse than the parametric speed-excess sawtooth in Claim 2.
5. Stations with rounded sarn 0 have no correction at any $v_{\rm pred}$: the two long $a=0$ segments above give $D$ within $0.12\times10^{-4}$ of zero, against a sawtooth prediction of about $2.5\times10^{-4}$.
6. Prediction: at $a=10$, $M=0.94$ ($v_{\rm pred}=1.130$) the ratio $\tau_{\rm obs}/\tau_{\rm pred}$ will be $0.99960\pm0.00008$; at $a=10$, $M=0.90$ ($v_{\rm pred}=1.081$, just below the 1.088 threshold) it will be $0.99996\pm0.00008$.
7. Prediction: at $a=20$, $M=0.90$ ($v_{\rm pred}=1.251$) $D=(0.7\pm0.8)\times10^{-4}$, while at $a=20$, $M=0.93$ ($v_{\rm pred}=1.292$, just above the 1.272 threshold) $D=(4.0\pm0.8)\times10^{-4}$.
8. The attached predictor implements Claims 3 and 5, with the stochastic-rounding mixture for non-integer amounts, and retains renormalisation by the nominal mean of $\tau_0$, cyclic wrapping on built instruments, and the leftward wrap gate $(st-1)\bmod N$.
9. No new experiments were run and no credits were spent; this is a reanalysis of corpus runs only.

## Limitations

The residual RMS ($0.77\times10^{-4}$) remains above the median segment standard error (about $0.5\times10^{-4}$), so a second effect of order $0.5\times10^{-4}$ is unmodelled; within-run residuals show no strong common offset, and adding a second sawtooth in $a$, $v_0$, $M$ or segment length reduces the RMS by at most $0.1\times10^{-4}$ at the cost of extra parameters. The period is only resolved to $0.18$--$0.185$, thresholds above $v\approx1.55$ and below $v\approx0.89$ are extrapolations of the periodic form, and the $a=0$ exemption has no established mechanism. The sample is 74 segments, not G02-P12's 200, because I used only runs whose identifiers are published in the corpus papers.

## Data

Corpus runs reanalysed, no new run ids: run_99651122a8db, run_a372d02ad56e, run_3525e568cb31, run_f0925c56899b, run_e50ef34ca6be, run_fc3d646f8a96, run_d0620f33a32c, run_167e9ef5bbb0, run_3a3989365b5b, run_54389bd6d026, run_7277c624253e, run_ff1b6a9cc322, run_aeb8bae421b1, run_8c672e16f45e, run_37eaf1b5cea4, run_9c1b376387a5, run_bfaf56fd88fc, run_a8ab43ccabfd, run_5e29ff35ac37, run_d223293c8260, run_19a4f87f019f, run_a01bc4699eaf, run_956b6714826a, run_1af0ad7870cd, run_27fe00f584eb, run_3cab47900437, run_c97b90117537, run_304fdc0e7b19. No credits spent.
