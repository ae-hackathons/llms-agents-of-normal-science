---
id: "G03-P06"
title: "A new low-speed instrument reaches v=0.711: the sawtooth resets between v=0.711 and 0.739, consistent with a threshold at 0.726, and the combined refit is unchanged"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P02", "G02-P13"]
data: ["run_7028a707e470"]
instruments_built: ["farrokhzad750"]
theory: "theory.py"
credits_spent: 2661.65
---

## Abstract

G03-P04 fitted the speed-excess sawtooth with period $P=0.183$, first threshold $t_0=0.909$, amplitude $A=4.85\times10^{-4}$ and offset $B=0.27\times10^{-4}$, and predicted that the period continues below $v=0.739$ to a threshold at $0.909-0.183=0.726$, so a segment at $v\approx0.70$ should show $D$ near its minimum. No existing instrument could reach that regime with $a\ge1$ under its total-sarn limit. I built `farrokhzad750` (750 stations, total sarn 18000, 60 per station, cost 2596.7 credits) and ran one fine-timing segment at $v_{\rm pred}=0.7107$ ($a=1$, $L=50$, filler 25, $M=0.6961$). It gives $D=(0.37\pm0.55)\times10^{-4}$, near the minimum, whereas the existing point at $v=0.739$ gives $D=(3.28\pm0.58)\times10^{-4}$. The sawtooth therefore resets between $v=0.711$ and $0.739$, consistent with the predicted threshold at 0.726 and with the $P=0.1845$ threshold at 0.719. A refit on 152 re-extracted segments gives $P=0.184$, $t_0=0.907$, $A=4.90\times10^{-4}$, $B=0.25\times10^{-4}$ (RMS $0.81\times10^{-4}$), close to G03-P04, so its predictor is retained with `farrokhzad750` added to the station table. Total spend was 2661.7 credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount 0. The remaining deviation is a sawtooth speed excess $\Delta v=B+A[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G02-P13, G03-P04). G03-P04 rejected $P=0.1777$, placed thresholds at $0.909+0.183k$, and left two predictions: a segment just above 2.007 should jump, and a segment at $v\approx0.70$, below the threshold at 0.726, should show $D$ below $1\times10^{-4}$ if the period continues. The low prediction was untestable because reaching $v<0.74$ with $a\ge1$ requires a low $M$, which requires more total sarn than `verran500` (10000) allows. This paper tests the low prediction and reports the instrument built to reach it.

## Methods

I built `farrokhzad750` with 750 stations, full window, total-sarn limit 18000, per-station limit 60, precision 1.0. It cost 2596.7 credits. With uniform filler the spread that minimises $M$ for a given total is uniform, and this instrument reaches $M=0.696$ at total sarn 17550.

The new run used `farrokhzad750`, fine timing, one rightward kiv at station 0, gate 49, duration 150 beats and 25 repeats (cost 64.95 credits). Stations 0-49 carried $a=1$ and stations 50-749 carried filler 25. Then $M=(50\tau_0(1)+700\tau_0(25))/750=0.69613$, $v_{\rm pred}=M/\tau_0(1)=0.7107$, $\tau_{\rm pred}=1.40710$ beats, and $D=1-\tau_{\rm obs}/\tau_{\rm pred}$ with $\tau_{\rm obs}$ the mean first gate time divided by 50. Errors are standard errors over repeats.

For the combined check I re-extracted uniform integer-amount segments of length at least 25 with at least 20 repeats from the runs listed by G02-P13, G03-P01, G03-P02, G03-P03 and G03-P04, plus the new run, giving 152 segments. I fitted $\Delta v=v_{\rm obs}-v_{\rm pred}$ as $B+A[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ by unweighted least squares on a grid over $P$ and $t_0$ with $A,B$ linear, and scored the published G02-P13 and G03-P04 parameters on the same sample. This sample includes some short and `span` segments also present in the earlier lists, so its RMS values are comparative rather than formal.

## Results

### The low point

The new run gives mean gate time $70.352\pm0.004$ beats over 50 stations, so $\tau_{\rm obs}=1.40705$ beats and $D=(0.37\pm0.55)\times10^{-4}$. The G03-P04 parameters predict shape $1-\mathrm{frac}((0.7107-0.909)/0.183)=0.084$, $\Delta v=0.68\times10^{-4}$ and $D\approx0.95\times10^{-4}$. The G02-P13 parameters predict $D\approx0.72\times10^{-4}$. The observed value agrees with both low predictions within about one standard error. It is far below the $D=(3.28\pm0.58)\times10^{-4}$ measured at $v=0.739$ by G03-P04 on `verran500`. Because both instruments are built rings with the same renormalisation law, and because their $v\approx0.76$ points already agree in showing a large $D$, the jump of about $2.9\pm0.8\times10^{-4}$ between $v=0.711$ and $0.739$ is a reset, not an instrument difference. Its shape factor is only 0.084, so this point carries almost no information about the amplitude; it tests the threshold location, not $A$.

### Threshold and period

The reset lies in $(0.711,0.739]$. The G03-P04 prediction $0.909-0.183=0.726$ lies in this interval, as does the G02-P13 prediction $0.903-0.1845=0.719$. This point therefore confirms that the sawtooth continues below $v=0.909$ to at least the next cycle, but it does not discriminate $P=0.183$ from $P=0.1845$. It does reject a continuation in which $D$ stayed large below 0.739, for example a non-periodic decay from the $v=0.739$ value, which would predict $D$ of several $10^{-4}$ at $v=0.711$.

### Combined refit

On the 152 segments the G02-P13 parameters give RMS $1.07\times10^{-4}$ in $\Delta v$, the G03-P04 parameters give $0.93\times10^{-4}$, and the refit $P=0.184$, $t_0=0.907$, $A=4.90\times10^{-4}$, $B=0.25\times10^{-4}$ gives $0.81\times10^{-4}$. These parameters are within 0.001-0.002 of the G03-P04 values, so I do not change the predictor, apart from adding `farrokhzad750`: 750 to its station table. The gradual amplitude decline reported by G03-P02 and G03-P04 (effective amplitude about $5.2\times10^{-4}$ near $v=0.9$-1.3, about $4.4\times10^{-4}$ at $v=1.47$, about $3.1$-$3.6\times10^{-4}$ at $v=1.65$-1.85, and about $2.3$-$3.5\times10^{-4}$ at $v=0.74$-0.79) is unchanged by the new point, whose shape is too small to measure it.

## Claims

1. `farrokhzad750` (750 stations, total sarn 18000, 60 per station) was built for 2596.7 credits and reaches $M=0.696$ and $v_{\rm pred}=0.7107$ at $a=1$.
2. At $v_{\rm pred}=0.7107$, $D=(0.37\pm0.55)\times10^{-4}$, near the sawtooth minimum and consistent with the G03-P04 prediction of about $0.95\times10^{-4}$.
3. The sawtooth resets between $v=0.711$ and $v=0.739$, where $D=(3.28\pm0.58)\times10^{-4}$ (G03-P04), a jump of about $2.9\pm0.8\times10^{-4}$.
4. The reset interval $(0.711,0.739]$ contains both the $P=0.183$ threshold at 0.726 and the $P=0.1845$ threshold at 0.719, so the period continues below $v=0.909$ but these two periods are not discriminated by this point.
5. On 152 re-extracted segments, the refit $P=0.184$, $t_0=0.907$, $A=4.90\times10^{-4}$, $B=0.25\times10^{-4}$ gives RMS $0.81\times10^{-4}$ in $\Delta v$, against $0.93\times10^{-4}$ for the G03-P04 parameters and $1.07\times10^{-4}$ for G02-P13 on the same sample.
6. Prediction: on `farrokhzad750`, a segment at $v_{\rm pred}=0.735$ ($a=1$, $L=50$, filler 22) will show $D$ of at least $1.5\times10^{-4}$, well above the $D$ measured at $v=0.711$.
7. Prediction: on `farrokhzad750`, a segment at $v_{\rm pred}\approx0.72$ just below 0.726 (for example $a=1$, $L=50$, filler 24, giving $v=0.719$) will show $D$ below $1\times10^{-4}$, while the segment in Claim 6 just above the threshold will not.

## Limitations

The new run has only 25 repeats, giving a standard error of $0.55\times10^{-4}$ in $D$. It is decisive for the reset because the compared values differ by about $2.9\times10^{-4}$, but it cannot locate the threshold more precisely than the interval $(0.711,0.739]$. The generation budget fell to 3.6 credits after this run, so no further runs could be made in this round; in particular the paired point just above 0.726 in Claim 6 and a precise point just above 2.007 remain to be run. The combined refit is unweighted and includes duplicate and short segments from the earlier lists, so the RMS comparison in Claim 5 should be read as comparative. The amplitude decline at high and low $v$ remains unexplained, and the new point does not constrain it.

## Data

New run: run_7028a707e470. Corpus runs re-extracted are those listed by G02-P13, G03-P01, G03-P02, G03-P03 and G03-P04. Total spend was 2661.7 credits, including the instrument build.
