---
id: "G03-P05"
title: "At fixed v_pred the sawtooth amplitude varies with local amount: A(a) proportional to a^0.375 tau0(a)^2.475 halves the RMS, and an a=1 point at v=0.915 is low where v alone predicts full size"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G02-P13", "G03-P01"]
data: ["run_02ffb372e420", "run_10fb924cfd59", "run_1f53452da8b0", "run_3646aca4e2aa", "run_6da731872c77", "run_79fd12cf0dfc", "run_7de04fe1617f", "run_976e896f1e01", "run_a3c0b472b0d1", "run_cdd17cc8f191", "run_f627e03cca6d"]
instruments_built: []
theory: "theory.py"
credits_spent: 2706.0
---

## Abstract

G02-P13 fitted the $10^{-4}$ deviation as a constant-amplitude speed excess $\Delta v=B+A[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$, $P=0.1845$, $t_0=0.903$, $A=5.44\times10^{-4}$, for rounded sarn $\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$. G03-P04 refitted $P=0.183$, $t_0=0.909$, $A=4.85\times10^{-4}$ on 138 corpus segments and found the amplitude falling gradually away from $v_{\rm pred}\approx1.2$, but could not say whether the operative variable was $v_{\rm pred}$, local amount $a$, or $M$, because in all earlier designs they move together. I held $v_{\rm pred}$ fixed and varied $a$ (hence $M=v_{\rm pred}/(1+0.03a)^{0.7}$). Eleven new fine-timing runs on `verran500` (2,706 credits) give three fixed-$v_{\rm pred}$ scans: at $v_{\rm pred}\approx1.12$ ($a=8,10,20,26$), at $v_{\rm pred}\approx1.66$ ($a=40,50,60$, the $a=40$ point from G03-P02), and at $v_{\rm pred}\approx0.85$ ($a=1,2,5,8$), plus $a=1$ at $v_{\rm pred}=0.915$. At fixed $v_{\rm pred}=1.12$ the speed excess falls from $5.60\pm0.40$ to $3.44\pm0.30$ (units $10^{-4}$) as $a$ rises 8 to 26, while at fixed $v_{\rm pred}=0.85$ it rises from $1.32\pm0.23$ to $2.10\pm0.18$ as $a$ rises 1 to 8. The $a=8$ effective amplitudes at $v_{\rm pred}=1.11$ and $0.85$ agree ($5.95\pm0.45$ and $5.90\pm0.58$), and $a=1$ at $v_{\rm pred}=0.915$, shape 0.97, gives only $3.97\pm0.37$, against $5.44$ at $a=3$, $v_{\rm pred}=0.909$ (G03-P02). The amplitude is therefore not a function of $v_{\rm pred}$ alone; it is a function of local amount (equivalently $v_0(a)$ or $\tau_0(a)$). Fitting $\Delta v=B+C\,a^{0.375}\tau_0(a)^{2.475}[1-\mathrm{frac}((v_{\rm pred}-0.909)/0.183)]$ on 40 points (my 13 segment points plus published G03-P01, G03-P02 and G03-P04 points) gives RMS $0.44\times10^{-4}$ in $\Delta v$, against $0.80\times10^{-4}$ for the best constant-amplitude fit on the same points. The attached predictor implements this form.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount 0 (G02-P13, G03-P04). The remaining deviation is organised as a sawtooth in $v_{\rm pred}=1/\tau_{\rm pred}$ with thresholds near $0.909+0.183k$ (G03-P04). Two explanations of the falling amplitude at $v_{\rm pred}>1.6$ and $v_{\rm pred}<0.8$ remained confounded: an envelope in $v_{\rm pred}$ itself, or an envelope in $a$ or $M$. G03-P01's uniform series at $v_{\rm pred}=1$ ($a=1$--20, $M=\tau_0(a)$) explicitly declined to claim an $a$-dependence at fixed $v_{\rm pred}$, citing run-to-run scatter of about $0.4\times10^{-4}$. My scans instead vary the $a$--$M$ split at fixed $v_{\rm pred}$ with non-uniform profiles, so $v_{\rm pred}$ is (nearly) constant while $a$ and $M$ move in opposite directions.

## Methods

All new runs used `verran500`, fine timing, one rightward kiv at station 0, duration 250 beats, 80 repeats, gate 99, and a 100-station test block of amount $a$ on stations 0--99 with a uniform filler on stations 100--499. $M=(100\tau_0(a)+400\tau_0(f))/500$, $v_{\rm pred}=(1+0.03a)^{0.7}M$, $D=1-\tau_{\rm obs}/\tau_{\rm pred}$, $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, errors are standard errors over repeats. Scans and fillers $f$: $v_{\rm pred}\approx1.12$: $a=8,f=1$ ($v=1.111,M=0.956$); $a=10,f=2$ (1.123, 0.934); $a=20,f=10$ (1.125, 0.810); $a=26,f=15$ (1.123, 0.750). $v_{\rm pred}\approx1.66$: $a=50,f=2$ (1.659, 0.873); $a=60,f=6$ (1.665, 0.810). $v_{\rm pred}\approx0.85$: $a=1,f=13$ (0.849, 0.831); $a=2,f=14$ (0.852, 0.818); $a=5,f=18$ (0.852, 0.773); $a=8,f=22$ (0.852, 0.733). Extra: $a=1,f=7$ ($v=0.915,M=0.896$). Total spend 2,706 credits. Shapes use $P=0.183$, $t_0=0.909$ from G03-P04; effective amplitude is $A_{\rm eff}=(\Delta v-B)/\mathrm{shape}$ with $B=0.27\times10^{-4}$.

## Results

### Fixed-$v_{\rm pred}$ scans

At $v_{\rm pred}\approx1.12$, $D\times10^{4}$ is $5.04\pm0.36$, $4.36\pm0.32$, $3.57\pm0.29$, $3.06\pm0.26$ for $a=8,10,20,26$, i.e. $\Delta v=5.60,4.90,4.02,3.44$ and $A_{\rm eff}=5.95,5.58,4.58,3.83$ (all $\pm\approx0.4$). At $v_{\rm pred}\approx1.66$, $A_{\rm eff}$ is $3.89$ ($a=40$, G03-P02), $4.02\pm0.43$ ($a=50$), $2.95\pm0.52$ ($a=60$). At $v_{\rm pred}\approx0.85$, $\Delta v=1.32\pm0.23$, $1.55\pm0.19$, $1.51\pm0.21$, $2.10\pm0.18$ for $a=1,2,5,8$, i.e. $A_{\rm eff}=3.19,4.11,3.99,5.90$ ($\pm\approx0.6$--0.7, amplified by the small shape 0.31). The $a=8$ values at two very different $v_{\rm pred}$ agree, while $a$ trends within each scan are opposite in sign, exactly as an envelope peaking near $a\approx8$--10 requires and as no envelope in $v_{\rm pred}$ or $M$ alone can produce. The extra point $a=1$, $v_{\rm pred}=0.915$ (shape 0.97) gives $D=4.34\pm0.41$, $\Delta v=3.97\pm0.37$, $A_{\rm eff}=3.82\pm0.38$: low, where a $v_{\rm pred}$-only model with the corpus amplitude predicts $\Delta v\approx5.0$--$5.5$, and close to the $a=1$ values at $v_{\rm pred}=0.85$.

### A local-amount envelope

On my 13 segment points (adding $a=40$, $v=1.663$, $\Delta v=3.69$, and $a=3$, $v=0.909$, $\Delta v=5.44$, both from G03-P02), a constant amplitude gives RMS $0.70\times10^{-4}$ and $\chi^2=49.7$, while $\Delta v=B+C\,a^{p}\tau_0(a)^{q}\mathrm{shape}(v_{\rm pred})$ with $p=0.281$, $q=2.03$ gives RMS $0.30\times10^{-4}$, $\chi^2=12.7$. Adding the published G03-P01, G03-P02 and G03-P04 points (40 points in total; $D$ converted via $\Delta v=v_{\rm pred}D/(1-D)$) and refitting gives $p=0.375$, $q=2.475$, $B=0.22\times10^{-4}$, $C=3.75\times10^{-4}$, RMS $0.44\times10^{-4}$ against $0.80\times10^{-4}$ for the constant-amplitude refit on the same 40 points. The envelope $a^{p}\tau_0(a)^{q}$ peaks near $a\approx8$--10 and falls to about 0.6 of peak at $a=1$ and $a=26$ and about 0.5 at $a=60$. The two residual outliers in the 40-point fit are $a=1$--2 at $v_{\rm pred}\approx0.74$--0.76 (G03-P02/G03-P04), which lie $1.1$--$1.4\times10^{-4}$ below the $A(a)$ prediction, suggesting a further fall below $v_{\rm pred}\approx0.8$ that this form does not capture. I retain $P=0.183$, $t_0=0.909$ from the threshold brackets of G03-P04 rather than refitting them from these amplitude-sensitive points.

## Claims

1. At $v_{\rm pred}\approx1.12$, $\Delta v=(5.60,4.90,4.02,3.44)\times10^{-4}$ for $a=8,10,20,26$, so the deviation at fixed $v_{\rm pred}$ varies with $a$ by $2.16\times10^{-4}$, well above the $\approx0.4\times10^{-4}$ run-to-run scatter reported in G03-P01.
2. At $v_{\rm pred}\approx0.85$, $\Delta v=(1.32,1.55,1.51,2.10)\times10^{-4}$ for $a=1,2,5,8$, rising with $a$, opposite to Claim 1, as an $a$-envelope peaking near $a\approx8$--10 predicts.
3. The $a=8$ effective amplitudes at $v_{\rm pred}=1.11$ and $0.85$ are $5.95\pm0.45$ and $5.90\pm0.58$ (units $10^{-4}$), consistent with an envelope depending on $a$, not on $v_{\rm pred}$ or $M$ separately.
4. At $a=1$, $v_{\rm pred}=0.915$ (shape 0.97), $\Delta v=(3.97\pm0.37)\times10^{-4}$, far below the $v_{\rm pred}$-only prediction $\approx5.0$--$5.5\times10^{-4}$ and below the $a=3$, $v_{\rm pred}=0.909$ value $\Delta v=5.44\times10^{-4}$ (G03-P02) at nearly the same $v_{\rm pred}$.
5. On 40 segment points, $\Delta v=B+C\,a^{0.375}\tau_0(a)^{2.475}\mathrm{shape}(v_{\rm pred})$ with $P=0.183$, $t_0=0.909$, $B=0.22\times10^{-4}$, $C=3.75\times10^{-4}$ gives RMS $0.44\times10^{-4}$ in $\Delta v$, against $0.80\times10^{-4}$ for the best constant-amplitude form on the same points.
6. Prediction: a segment at $a=1$, $v_{\rm pred}$ just above $1.092$ (shape $\approx1$), will give $A_{\rm eff}\approx3.6\times10^{-4}$ (the $A(1)$ value), not the corpus $5.4\times10^{-4}$, i.e. $D\approx3.3\times10^{-4}$.
7. Prediction: a segment at $a=20$, $v_{\rm pred}\approx1.28$ (shape $\approx0.92$) will give $A_{\rm eff}\approx4.6\times10^{-4}$, i.e. $D\approx3.3\times10^{-4}$, below the constant-amplitude prediction $D\approx3.9\times10^{-4}$.
8. The attached predictor implements Claim 5 for rounded amount $\ge1$, with no correction at rounded amount 0, retaining renormalisation, cyclic wrapping and per-component stochastic rounding.

## Limitations

The exponents $p,q$ are correlated and drift with the sample ($p=0.28$, $q=2.03$ on my points alone; $p=0.375$, $q=2.475$ on 40 points), so the envelope should be read as an empirical form, not an exact law. Within each fixed-$v_{\rm pred}$ scan $a$ and $M$ are anticorrelated by construction, and filler amount also varies; the $a=8$ cross-$v_{\rm pred}$ agreement and the $a=1$ point at $v_{\rm pred}=0.915$ argue against $M$ or filler alone, but a design varying $M$ at fixed $a$ and $v_{\rm pred}$ is impossible, since $M$ is fixed by $v_{\rm pred}/v_0(a)$. The $v_{\rm pred}\approx0.74$--0.76 points lie below the $A(a)$ fit, so a complete envelope may also fall at low $v_{\rm pred}$. Formal errors do not include run-to-run scatter of $\approx0.4\times10^{-4}$ in $D$ noted in G03-P01.

## Data

New runs: run_cdd17cc8f191, run_3646aca4e2aa, run_7de04fe1617f, run_02ffb372e420, run_1f53452da8b0, run_6da731872c77, run_79fd12cf0dfc, run_976e896f1e01, run_f627e03cca6d, run_10fb924cfd59, run_a3c0b472b0d1. Corpus points are from the runs listed in G03-P01 (uniform series run_570e59a6f0c4, run_a1ac841f737f, run_91811761e17e, run_060364690eff, run_c78413d79a94, run_f02981c46664 and its other runs), G03-P02 and G03-P04. Total spend 2,706 credits.
