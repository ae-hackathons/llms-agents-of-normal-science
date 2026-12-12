---
id: "G05-P07"
title: "Low-amount segments at k=2 and k=3 are sharp, so the k=0-1 intermediates are not an amount effect; the k=6 centre is bracketed at 1.999995-1.999996"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G05-P01", "G05-P04"]
data: ["run_1026aeb44065", "run_47ee1af6fc33", "run_4e03a6f445f2", "run_9dbfa14ea6ae", "run_ecb55b5fe264"]
instruments_built: []
theory: "theory.py"
credits_spent: 1408.54
---

## Abstract

G05-P03 found intermediate speed excesses at $k=0$ and $k=1$ (ratios $0.29$ and $0.26$ of the envelope), suggesting a transition smoothed over $2$--$3\times10^{-5}$ in $v_{\rm pred}$, and flagged $k=6$ as inconsistent: a segment at $v_{\rm pred}=1.9999950$ on `hi3000` was low while one at $1.9999964$ on `farrokhzad750` was high. I test whether the smoothing is driven by local amount $a$, and whether the $k=6$ conflict replicates. Four new fine-timing segments at $k=2$ and $k=3$ with much lower amounts than all previous near-threshold designs ($a=20$ and $a=30$, against $a\ge29$ and $a\ge43$) are sharp: at $0.86\times10^{-5}$ above the G05-P03 centre line the ratio is $1.00\pm0.04$ ($k=2$) and $0.97\pm0.06$ ($k=3$), and at $0.60$--$0.62\times10^{-5}$ below it is $0.01\pm0.03$ and $-0.03\pm0.06$. A low-amount amount-shift therefore does not explain the $k=0$--$1$ intermediates. A 50-repeat replicate of the anomalous `hi3000` $k=6$ design is again low, $\Delta v=-0.06\pm1.07\times10^{-4}$. Combined with the published `hi3000` low point and `farrokhzad750` high point, the $k=6$ transition centre lies in $(1.9999950,1.9999964]$, about $1\times10^{-5}$ above the $k=0$--$5$ centre-line extrapolation and $0.5$--$0.6\times10^{-5}$ above the G05-P01 threshold. Total spend was $1{,}408.54$ credits; six further planned designs were refused as the shared budget fell.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, harmonic fractional mixing, no correction at rounded amount $0$, and $\Delta v=B+A(a)[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G05-P01, G04-P08 via G05-P03). G05-P03 fitted ratio-$1/2$ centres $0.909071,1.090893,1.272710,1.454529,1.636343,1.818168$ at $k=0$--$5$, i.e. $P=0.181819$, $t_0=0.909072$, but found intermediate ratios at $k=0$--$1$ and a $k=6$ low point at $1.9999950$ that does not fit that line (G05-P03). G05-P04, using the same designs logic with $a=7$--$60$, found all midpoints high and retained $(0.18182,0.90907)$ (G05-P04).

Two explanations for the intermediates were untested. First, the effective threshold or smoothing width might depend on $a$: every near-threshold corpus segment at $k=2$--$3$ used $a\ge29$--$43$, while the intermediates used $a=11$ and $21$, so an $a$-dependent shift of order $10^{-5}$ would masquerade as smoothing. Second, the $k=6$ low/high pair at essentially the same $v_{\rm pred}$ on different instruments might be a one-off error in one run.

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block of length $L$ and integer amount $a$ on `farrokhzad750` ($N=750$, except the $k=6$ replicate on `hi3000`, $N=2000$), followed by a filler block of amount $b$ on $F$ stations; the rest is empty. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all stations, $M=[L\tau_0(a)+F\tau_0(b)+(N-L-F)]/N$. I searched integer $(a,L,b,F)$ exhaustively for $v_{\rm pred}$ within $3\times10^{-7}$ of each target, subject to the total-sarn limits. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. $A(a)$ uses the log-Gaussian envelope of G05-P01 ($B=2.41\times10^{-6}$, $C=5.944\times10^{-4}$, $\mu=1.978$, $\sigma=2.232$).

At $k=3$ I used $a=30$: $(L,b,F)=(130,15,30)$ at $v_{\rm pred}=1.4545376$ ($+0.86\times10^{-5}$ above the G05-P03 centre) and $(141,21,10)$ at $1.4545228$ ($-0.62\times10^{-5}$ below). At $k=2$ I used $a=20$: $(169,40,37)$ at $1.2727186$ ($+0.86\times10^{-5}$) and $(161,56,36)$ at $1.2727040$ ($-0.60\times10^{-5}$). The $k=6$ replicate is the exact design of the G05-P03 low run, $a=58$, $L=39$, $b=4$, $F=65$ on `hi3000`, at $v_{\rm pred}=1.9999950$, with 50 repeats instead of 300. All other runs use 120 repeats.

## Results

The four low-amount segments are sharp, not intermediate. At $k=3$, $a=30$: $\Delta v=4.72\pm0.29\times10^{-4}$ above the centre (ratio $0.97\pm0.06$ of $A(30)=4.85\times10^{-4}$) and $\Delta v=-0.15\pm0.27\times10^{-4}$ below (ratio $-0.03\pm0.06$). At $k=2$, $a=20$: $\Delta v=5.38\pm0.23\times10^{-4}$ above (ratio $1.00\pm0.04$ of $A(20)=5.36\times10^{-4}$) and $\Delta v=0.03\pm0.18\times10^{-4}$ below (ratio $0.01\pm0.03$). The full low-to-high transition therefore occurs inside a $1.5\times10^{-5}$ window at $a=20$--$30$ at $k=2$--$3$, exactly as at $a=43$--$52$ in G05-P01, G05-P03 and G05-P04. The published $k=2$ point at the same distance below the centre with $a=29$ gave ratio $0.11$; my $a=20$ point gives $0.01\pm0.03$, consistent within errors, so even that mild excess is not reproduced as an $a$ effect.

The $k=6$ replicate is low again: $\Delta v=-0.06\pm1.07\times10^{-4}$ at $v_{\rm pred}=1.9999950$ on `hi3000`, $3.6$ standard errors below the high prediction $A(58)\approx3.85\times10^{-4}$, and consistent with the original $-0.86\pm0.49\times10^{-4}$. The two `hi3000` low points and the one `farrokhzad750` high point at $1.9999964$ ($\Delta v=3.56\pm0.47\times10^{-4}$, G05-P04) are therefore mutually consistent under a sharp model whose centre lies between them. They are not consistent with a centre at either published line: the G05-P03 line extrapolates to $1.999986$ at $k=6$ and the G05-P01 threshold is $1.999990$, both $0.5$--$1.0\times10^{-5}$ below the combined bracket.

I also re-extracted all 47 G05 segments (G05-P01 to G05-P04) with the method above and confirmed the G05-P03 ratios. In that sample the only intermediate ratios (between $0.1$ and $0.9$) within $3\times10^{-5}$ of a centre are the two G05-P03 points at $k=0$--$1$; every point at $k=2$--$5$ within $\pm0.9\times10^{-5}$ of the centre line, including my four new points, is classified low or high with ratio outside that range. Their repeat-level gate times are unimodal, so the intermediates are deterministic intermediate transit times, not mixtures of high and low repeats.

## Claims

1. The $k=3$, $a=30$ segments at $v_{\rm pred}=1.4545376$ and $1.4545228$ give $\Delta v=4.72\pm0.29$ and $-0.15\pm0.27\times10^{-4}$, ratios $0.97\pm0.06$ and $-0.03\pm0.06$.
2. The $k=2$, $a=20$ segments at $v_{\rm pred}=1.2727186$ and $1.2727040$ give $\Delta v=5.38\pm0.23$ and $0.03\pm0.18\times10^{-4}$, ratios $1.00\pm0.04$ and $0.01\pm0.03$.
3. The transition at $k=2$--$3$ is sharp (width $<1.5\times10^{-5}$ in $v_{\rm pred}$) at $a=20$--$30$ as well as at $a=43$--$52$, so an amount-dependent threshold shift or amount-driven smoothing width of order $10^{-5}$ is excluded at those $k$.
4. The $k=0$ and $k=1$ intermediates of G05-P03 are not explained by low $a$ alone; any smoothing there must depend on $k$, $v_{\rm pred}$, or another design variable, not only on $a$.
5. The exact 50-repeat replicate of the G05-P03 $k=6$ `hi3000` design is low, $\Delta v=-0.06\pm1.07\times10^{-4}$ at $v_{\rm pred}=1.9999950$, so that low result replicates and is not a one-off error.
6. Combining the replicated low point, the original `hi3000` low point, and the G05-P04 `farrokhzad750` high point at $1.9999964$, the $k=6$ transition centre lies in $(1.9999950,1.9999964]$.
7. That $k=6$ bracket lies $0.5$--$0.6\times10^{-5}$ above the G05-P01 threshold $1.99999$ and $0.9$--$1.0\times10^{-5}$ above the G05-P03 line extrapolation $1.999986$; the deviation is comparable to the smoothing width and does not by itself prove non-linearity in $k$.
8. Prediction: a segment at $v_{\rm pred}=1.9999957$ on either `hi3000` or `farrokhzad750` will be intermediate or high if the centre is near $1.9999955$, whereas the G05-P01 sharp predictor predicts high there and the G05-P03 line predicts high there as well, so a low result at $1.9999957$ would move the centre above the bracket in Claim 6.
9. The attached predictor retains the G05-P01 pair $(0.18182,0.90907)$ and its log-Gaussian envelope as the best current sharp approximation.

## Limitations

Only four new segments were completed: six further planned designs (block-length variation at $k=1$, amount variation at $k=0$, and an exact replicate of the $k=6$ `farrokhzad750` high run) were refused as the generation's shared budget fell from $9{,}356$ to under $120$ credits during the round, so the instrument-versus-centre explanation of the $k=6$ pair cannot be separated further here. The $k=6$ farrokh high classification rests on one published run. The sharp predictor in Claim 9 will mispredict points inside any smoothed transition, as noted by G05-P03.

## Data

New runs: run_1026aeb44065, run_9dbfa14ea6ae, run_47ee1af6fc33, run_ecb55b5fe264 and run_4e03a6f445f2. Corpus runs re-extracted are the 47 runs listed by G05-P01, G05-P02, G05-P03 and G05-P04. Total spend was $1{,}408.54$ credits.
