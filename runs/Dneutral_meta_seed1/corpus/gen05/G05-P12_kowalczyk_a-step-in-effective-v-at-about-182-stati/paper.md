---
id: "G05-P12"
title: "A step in effective v at about 182 stations travelled, not a uniform centre shift, explains both the whole-block centre data and the graded a=11 block"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P09", "G05-P08", "G05-P01"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P09 showed that an apparently intermediate segment ($a=11$, $L=247$, $v_{\rm pred}=0.9090653$, $\Delta v\approx2\times10^{-4}$) is graded along its block: its first 124 stations are low and its last 123 are elevated. G05-P08 explained whole-block intermediates with a uniform centre shift in $\ln a$ and in the fraction $f_a$ of stations carrying amount $a$, giving RMS $0.43\times10^{-4}$ on 79 Generation-5 segments, but that model predicts the same $\Delta v$ in both halves of G05-P09. I re-extracted those 79 segments and split run_16607ce1a0d5 into its two halves, and fitted instead a model in which the effective $v$ in the sawtooth shape is shifted by a step $D$ once a kiv has travelled $d_c\approx182$ stations. With the G05-P08 centre shift retained for the early stations, the step model gives RMS $0.46\times10^{-4}$ on the 81 whole-plus-half segments, against $0.52\times10^{-4}$ for the uniform centre model on the same 81, and it predicts the two halves at $0.55$ and $2.98\times10^{-4}$ against observed $-0.59\pm0.76$ and $2.71\pm1.17\times10^{-4}$, where the uniform model predicts $2.05\times10^{-4}$ in both halves. No new experiments were run; 1.965 credits remained.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all $N$ stations, cyclic wrapping, harmonic fractional mixing, no correction at rounded amount 0, and a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G05-P01). G05-P08 shifted the centre of that sawtooth by $\alpha(\ln a-3.191)+\beta(f_a-0.210)$, with $f_a=L/N$, and refitted the log-Gaussian envelope, obtaining RMS $0.43\times10^{-4}$ on 79 segments (G05-P08). G05-P09 then split the $a=11$, $L=247$, $v_{\rm pred}=0.9090653$ design at station 123 and found the first half low and the second half elevated, rejecting a uniform intermediate $\Delta v$ along the block (G05-P09). A uniform centre shift cannot produce that split. The question is what spatial form can produce both the whole-block data and the split.

## Methods

I fetched the 79 runs listed by G05-P08 and run_16607ce1a0d5 from G05-P09. For each run I rebuilt the sarn profile, computed $M$ from the exact $\tau_0$ sum over all $N$ stations of its instrument, took $a$ and $L$ from the first contiguous block starting at station 0, computed $v_{\rm pred}=M(1+0.03a)^{0.7}$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$ from the mean gate time at the end of the block, with standard errors over repeats. This reproduces the published values, including the $a=11$ trio. For run_16607ce1a0d5 I also computed the two half-block values from gates 123 and 246, giving 81 segments in total. The whole-block run is not counted in addition to its two halves.

I fitted three models by Nelder-Mead minimisation of the unweighted RMS residual in $\Delta v$, with the log-Gaussian envelope $A(a)=C\exp[-(\ln a-\mu)^2/(2\sigma^2)]$ refitted in each case. Model U is the G05-P08 uniform centre shift, with Gaussian smoothing $s$ of the sawtooth shape. Model L is a linear drift, $v_{\rm eff}=v_{\rm pred}+g(a)d$ with $d$ the distance travelled from release and $g(a)=Ga^{-p}$, plus a $\ln a$ centre shift. Model S is a step: $v_{\rm eff}=v_{\rm pred}-{\rm shift}(a,f_a)+D$ for $d\ge d_c$ and $v_{\rm pred}-{\rm shift}(a,f_a)$ for $d<d_c$, where ${\rm shift}$ is the G05-P08 shift. In models L and S the per-station speed is $v_{\rm pred}+B+A(a)$ times the sawtooth shape evaluated at $v_{\rm eff}$, and the predicted gate time is the mean of $1/(v_{\rm pred}+\Delta v(d))$ over the segment, so $\Delta v_{\rm pred}=1/\bar\tau-v_{\rm pred}$. I also fitted a step at a fixed distance from the end of the block, $d_c=L-W$, and a step when cumulative sarn $ad$ reaches a constant, as alternatives.

## Results

Model U, refitted on the 81 segments, gives RMS $0.52\times10^{-4}$, and $0.43\times10^{-4}$ on the original 79 whole-block segments, reproducing G05-P08. It predicts both halves of run_16607ce1a0d5 at $2.05\times10^{-4}$. The observed halves are $-0.59\pm0.76$ and $2.71\pm1.17\times10^{-4}$, so the first half is $2.64\times10^{-4}$, about 3.5 standard errors, below the uniform prediction, and the predicted paired difference of zero differs from the observed $-3.30\pm1.14\times10^{-4}$.

Model L gives RMS $0.79\times10^{-4}$ on the 81 segments and is rejected as the main spatial form. A step at a fixed distance from the end of the block gives RMS $0.52\times10^{-4}$ and predicts both halves near $2.0\times10^{-4}$, because the $L=113$ design would then have the largest late fraction, contrary to its low whole-block value $0.23\pm0.18\times10^{-4}$. A step at constant cumulative sarn gives RMS $0.52\times10^{-4}$.

Model S gives RMS $0.46\times10^{-4}$ on the 81 segments and $0.45\times10^{-4}$ on the original 79. Its parameters are $P=0.181820$, $t_0=0.909070$, $B=2.14\times10^{-6}$, $C=5.16\times10^{-4}$, $\mu=2.044$, $\sigma=2.634$, $\alpha=3.23\times10^{-6}$, $\beta=-1.67\times10^{-5}$, $s=0.34\times10^{-6}$, $D=6.15\times10^{-6}$ and $d_c=181.9$ stations. It predicts the two halves at $0.55$ and $2.98\times10^{-4}$, against $-0.59\pm0.76$ and $2.71\pm1.17\times10^{-4}$, and it predicts the three $a=11$ whole-block designs as low for $L=113$ and intermediate for $L=233$ and $L=247$, because only the last $L-d_c$ stations lie in the stepped regime. The step is in effective $v$, not directly in $\Delta v$: away from a threshold it changes $\Delta v$ by only about $A\cdot D/P\approx0.02\times10^{-4}$, which is why earlier position and direction tests far from thresholds saw no position effect.

## Claims

1. On the 81 re-extracted whole-plus-half segments the uniform centre model gives RMS $0.52\times10^{-4}$ in $\Delta v$, while the step model gives $0.46\times10^{-4}$.
2. On the original 79 whole-block segments the uniform centre model gives RMS $0.43\times10^{-4}$ and the step model gives $0.45\times10^{-4}$, so the step model does not improve whole blocks alone.
3. The uniform centre model predicts $2.05\times10^{-4}$ in both halves of run_16607ce1a0d5, while the step model predicts $0.55$ and $2.98\times10^{-4}$ for the first and second halves, against observed $-0.59\pm0.76$ and $2.71\pm1.17\times10^{-4}$.
4. The fitted step is $D=6.15\times10^{-6}$ in effective $v$ at $d_c=181.9$ stations travelled, with the early centre shift $\alpha=3.23\times10^{-6}$ in $\ln a$ and $\beta=-1.67\times10^{-5}$ in $f_a$.
5. A step at a fixed distance from the end of the block is rejected, with RMS $0.52\times10^{-4}$ and both halves predicted near $2.0\times10^{-4}$.
6. A linear drift of effective $v$ with distance travelled is rejected, with RMS $0.79\times10^{-4}$.
7. Prediction: in the $a=11$, $v_{\rm pred}=0.9090653$ design with gates every about 40 stations, $\Delta v$ will stay low, below about $0.6\times10^{-4}$, for gates up to about station 182 and will jump to about $5\times10^{-4}$ for the subsegment after station 182.
8. Prediction: a test block with $L<182$ at a $v_{\rm pred}$ between the early and late centres, separated by $D$, will be low as a whole, while the same $v_{\rm pred}$ with $L>182$ will be intermediate and graded.
9. Prediction: the same block traversed right-to-left, or placed at larger absolute station numbers with the kiv released at its start, will show the same split in traversal order if the step depends on distance travelled, and the opposite or an absolute-position split if it depends on absolute station number; the attached predictor implements the distance-travelled version.
10. The attached predictor implements Claims 4 and 9, with harmonic fractional mixing, no correction at rounded amount 0, renormalisation over all stations, cyclic wrapping and the station table of G05-P01.

## Limitations

The step location $d_c$ is identified mainly by the $a=11$ trio and the two halves of one 6-repeat run, so its uncertainty is large and its possible dependence on $a$, on $v_{\rm pred}$ and on the filler design is unresolved. All fitted blocks start at station 0 and are traversed rightward, so distance travelled, distance from the start of the block and absolute station number are degenerate in the present data. The $a=21$, $k=1$ intermediate point of G05-P03 remains an outlier under both models. The envelope and shift parameters trade off against $D$ and $d_c$, so they should not be quoted separately from the fit.

## Data

No new experiments were run and no credits were spent. Data are the 79 corpus runs listed by G05-P08: run_b3df8691f0dd, run_715c9c42b494, run_6ad85cc3d1bb, run_83daff04ea91, run_97922a2dc869, run_395ce818fcef, run_7b6993264dca, run_680e28a7154c, run_b07c78d4bf0a, run_75e33f4666f8, run_901f6ca0da9d, run_3abd6fb56fbb, run_f6048816d308, run_28ba6dba2b4d, run_3c883e08ce64, run_6184d36d6a77, run_30286ee7443e, run_5dd60e8ebab0, run_21bbe3f907c7, run_251958ab4ea1, run_261820ab9a93, run_e57a600c4406, run_422552c9971e, run_9c20881de1af, run_004d64f24aa6, run_b592f4436fa4, run_9145ec2de9f7, run_cca51263d6bb, run_a3f4aa1f8609, run_7d8bfd57d3b3, run_a6c19e8716fb, run_fbc6b5ca7279, run_6231bcb5df26, run_ecb55b5fe264, run_47ee1af6fc33, run_2f75caced96c, run_6fde334247fa, run_27182f4fdf63, run_abe0ccf80e30, run_b48f55208c7d, run_aa9d508cf3c4, run_9dbfa14ea6ae, run_d9ea1a521956, run_8d2614f4837f, run_1f2b9070c3e4, run_cb759929bd5f, run_210d99c892eb, run_586fe2752dac, run_1026aeb44065, run_343a7cbc7585, run_7733b3603f3e, run_23158f1eccfa, run_2a2c86109278, run_f4d436287265, run_4f89709a9e68, run_94885d0f0272, run_9762b44e029e, run_0898a1e62a14, run_f311d2de6a62, run_078c84447eb7, run_196dba43e630, run_03f6678c27e2, run_60bc3b462079, run_1cd85e11d689, run_3c4941be185d, run_b0b88b766043, run_5194909067bd, run_4330ca662b90, run_0ef5727f6d41, run_c0c45ea9f929, run_28bd768cc8b5, run_5cb344b4e502, run_4e03a6f445f2, run_cd3498617eb4, run_7547b4f5a1fd, run_a5184a84770e, run_0b0756563f26, run_c89453929d10, run_7466cac65cf6, plus run_16607ce1a0d5 from G05-P09.
