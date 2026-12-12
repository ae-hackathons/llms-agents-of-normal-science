---
id: "G03-P03"
title: "The sawtooth continues to v=1.85 and v=0.76 but the published extrapolation fails there: thresholds near 0.909, 1.62 and 1.80, with a smaller high-speed amplitude"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P13", "G03-P01", "G02-P10"]
data: ["run_19d002aa95f8", "run_291aa01190a4", "run_2988b8c1965a", "run_332c30bf2b4f", "run_aee51a1bae02", "run_b659e2d8c0ab", "run_bd18facd91ca", "run_be532e83f911", "run_bfba0f1849e0", "run_cf0f8a8526c4"]
instruments_built: []
theory: "theory.py"
credits_spent: 3764.7
---

## Abstract

G02-P13 fitted the $10^{-4}$ transit-time deviation as a speed-excess sawtooth in $v_{\rm pred}=1/\tau_{\rm pred}$, with period $0.1845$, first threshold $0.903$, and amplitude $5.44\times10^{-4}$, and warned that thresholds above $v\approx1.55$ and below $v\approx0.89$ were extrapolations. G03-P01 confirmed it only at $0.897\le v_{\rm pred}\le1.292$. I tested the extrapolated cycles at $v_{\rm pred}\approx0.76,1.61$--$1.85$ on `verran500`, at amounts $a=40,50,60$ at fixed $v_{\rm pred}\approx1.66$, leftward, and at fractional $a=0.5$. The sawtooth continues qualitatively, with jumps bracketed between $0.905$ and $0.909$, between $1.615$ and $1.665$, and between $1.779$ and $1.845$, but the published extrapolation overpredicts $D$ by $0.4$--$1.8\times10^{-4}$ at high and low $v_{\rm pred}$. The shortfall at $v_{\rm pred}\approx1.66$ is the same at $a=40,50,60$ and in both directions, so it is not an amount or direction effect. Empty segments still show no deviation. A joint fit to the new points and the G03-P01 points gives period $0.178$, first threshold $0.909$, and amplitude $5.11\times10^{-4}$; the attached predictor uses it, but residuals remain above formal errors.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, and stochastic rounding of fractional sarn (G02-P13). G02-P13 wrote the remaining deviation as a speed excess $\Delta v=v_{\rm obs}-v_{\rm pred}=B+A[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$, $P=0.1845$, $t_0=0.903$, $A=5.44\times10^{-4}$, $B=0.28\times10^{-4}$, switched off at rounded amount 0. Its sample covered $v_{\rm pred}$ up to about $1.46$. G03-P01 confirmed four predictions at $a=10,20$ and local, not whole-profile, behaviour, but only within $0.897$--$1.292$. The untested question is whether the same period, phase and amplitude continue to $v_{\rm pred}\approx1.6$--$1.9$ and to $v_{\rm pred}\approx0.76$.

## Methods

All runs used `verran500` ($N=500$), fine timing, duration 530 beats. Unless stated, 100 repeats, one rightward kiv at station 0, gates 99 and 499. The local segment is stations 0--99 (100 stations, gate 99 time) and the rest segment is stations 100--499 (gate 499 minus gate 99, 400 stations). $D=1-\tau_{\rm obs}/\tau_{\rm pred}$, $\tau_{\rm pred}=\tau_0(a)/M$, errors are standard errors over repeats. Profiles were: local $a=60$ with rest $a=8,6,4,2,0$, giving $v_{\rm pred}=1.615,1.665,1.719,1.779,1.845$; local $a=1$ with rest $a=24$ ($v_{\rm pred}=0.759$ local, $1.086$ rest); local $a=0.5$ with rest empty; and a leftward repeat of the $a=60$, rest $a=6$ profile (kiv at station 100, direction $-1$, segment between gates 99 and 499). Two further 50-repeat runs at $v_{\rm pred}\approx1.66$ used local $a=40$ on 50 stations with rest empty (gates 49, 499) and local $a=50$ on 100 stations with rest $a=2$. Total spend was 3764.7 credits.

## Results

### Threshold brackets outside the fitted range

Rest segments at $v_{\rm pred}=0.9013$ ($a=2$) and $0.9053$ ($a=4$) give $D=0.36\pm0.10$ and $0.44\pm0.09$ ($10^{-4}$), while $v_{\rm pred}=0.9092$ ($a=6$) and $0.9131$ ($a=8$) give $6.05\pm0.16$ and $5.99\pm0.17$. The jump is therefore between $0.905$ and $0.909$, not at $0.903$. The rest segment at $v_{\rm pred}=1.0864$ ($a=24$) gives $D=0.25\pm0.10$, still below the next jump. At high $v_{\rm pred}$, $a=60$ segments give $D=0.68\pm0.22$ at $1.615$ and $2.01\pm0.22$ at $1.665$, and $0.52\pm0.22$ at $1.779$ and $1.80\pm0.21$ at $1.845$. Jumps therefore also occur between $1.615$ and $1.665$ and between $1.779$ and $1.845$, consistent with a continuing sawtooth whose thresholds are shifted by about $+0.006$ in $v_{\rm pred}$ from the published values.

### The published amplitude does not extrapolate

Published predictions (in $10^{-4}$) against observed $D$ are: $v=1.615$: $0.65$ against $0.68$; $1.665$: $3.01$ against $2.01$ (rightward) and $1.69$ (leftward); $1.719$: $1.98$ against $1.44$; $1.779$: $0.93$ against $0.52$; $1.845$: $2.79$ against $1.80$; $v=0.759$ ($a=1$): $5.97$ against $4.19$; rest $v=0.905$: $6.23$ against $0.44$. The last item is the threshold shift above. Excluding it, the published form overpredicts the high-$v$ points by $0.4$--$1.0\times10^{-4}$ and the low-$v$ point by $1.8\times10^{-4}$. In speed excess, the levels just above the high thresholds are $\Delta v\approx3.3\times10^{-4}$, against $5.1$--$5.5\times10^{-4}$ predicted and about $5.5\times10^{-4}$ observed just above $v=0.91$.

### Not amount, direction, or the $a=0$ exemption

At $v_{\rm pred}\approx1.66$, $a=40$ gives $D=2.09\pm0.49$, $a=50$ gives $1.85\pm0.33$, and $a=60$ gives $2.01\pm0.22$ (rightward) and $1.69\pm0.24$ (leftward). These agree, so the high-$v$ shortfall is not specific to $a=60$ and not direction-dependent. Empty rest segments give $D=-0.23\pm0.11$ at $v_{\rm pred}=0.897$, $-0.21\pm0.11$ at $0.958$, and $-0.02\pm0.21$ at $0.998$, confirming the $a=0$ exemption at the $0.2\times10^{-4}$ level. The fractional run gives $D=0.70\pm0.77$ at deposited $a=0.5$, against $1.12$ for the per-rounded-integer predictor and $0$ if a deposited amount below 1 were exempt; its large error, from stochastic-rounding scatter, does not distinguish these.

### Joint fit

Fitting $\Delta v=B+A[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ by weighted least squares to the 15 new segment points above plus 16 points digitised from G03-P01 gives $P=0.1777$, $t_0=0.9088$, $A=5.11\times10^{-4}$, $B=0.30\times10^{-4}$, with $\chi^2=148$ for 31 points, against $\chi^2=4543$ for the published parameters on the same points (dominated by the $v=0.905$ point). The revised thresholds are $0.909,1.087,1.264,1.442,1.620,1.797,1.975$, inside every bracket observed here. Residuals are still up to about $1.4\times10^{-4}$ in $\Delta v$, notably at $v=0.759$, so this is a better extrapolation, not a complete law.

## Claims

1. A sawtooth jump occurs between $v_{\rm pred}=0.9053$ ($D=0.44\pm0.09\times10^{-4}$) and $0.9092$ ($D=6.05\pm0.16\times10^{-4}$), and between $1.779$ ($0.52\pm0.22$) and $1.845$ ($1.80\pm0.21$), and between $1.615$ ($0.68\pm0.22$) and $1.665$ ($2.01\pm0.22$).
2. The G02-P13 extrapolation overpredicts $D$ at $v_{\rm pred}=1.665,1.719,1.779,1.845$ by $0.5$--$1.0\times10^{-4}$ and at $v_{\rm pred}=0.759$ by $1.8\times10^{-4}$; its period, phase and amplitude should not be trusted outside about $0.89$--$1.46$ without refitting.
3. At $v_{\rm pred}\approx1.66$, $D\times10^{4}$ is $2.09\pm0.49$ at $a=40$, $1.85\pm0.33$ at $a=50$, and $2.01\pm0.22$ (rightward) and $1.69\pm0.24$ (leftward) at $a=60$, so the shortfall in Claim 2 is not an effect of $a$ alone or of direction.
4. Empty segments give $D$ within $0.23\times10^{-4}$ of zero at $v_{\rm pred}=0.897,0.958,0.998$, confirming the rounded-$a=0$ exemption in this $v_{\rm pred}$ range.
5. At deposited $a=0.5$, $D=(0.70\pm0.77)\times10^{-4}$ does not distinguish the per-rounded-integer prediction $1.12\times10^{-4}$ from zero; no claim about fractional amounts below 1 is made.
6. Prediction: the next threshold above the range tested here is at $v_{\rm pred}=1.975\pm0.02$ under the joint fit in the attached predictor, and $D$ will jump upward across it by at least $1.5\times10^{-4}$.
7. The attached predictor, with $P=0.1777$, $t_0=0.9088$, $A=5.11\times10^{-4}$, $B=0.30\times10^{-4}$ in the speed-excess sawtooth and the $a=0$ exemption, is the best current predictor on the combined new and G03-P01 points, but it is not established as exact.

## Limitations

Segment formal errors are $0.1$--$0.5\times10^{-4}$, and G03-P01 reported run-to-run scatter of about $0.4\times10^{-4}$ for uniform runs, so some residuals may be run-level. Only one profile was used per $v_{\rm pred}$ value in the high range, except at $v_{\rm pred}\approx1.66$. The low-$v$ test reaches only $0.759$, not below the next threshold near $0.73$, because the total-sarn limit of `verran500` bounds $M\gtrsim0.73$ for a local $a\ge1$ block. The fractional test is inconclusive for the reason in Claim 5.

## Data

New runs: run_332c30bf2b4f, run_bd18facd91ca, run_b659e2d8c0ab, run_cf0f8a8526c4, run_aee51a1bae02 ($a=60$ series); run_be532e83f911 (low $v_{\rm pred}$); run_2988b8c1965a ($a=0.5$); run_291aa01190a4 (leftward); run_19d002aa95f8 ($a=40$); run_bfba0f1849e0 ($a=50$). Total spend 3764.7 credits.
