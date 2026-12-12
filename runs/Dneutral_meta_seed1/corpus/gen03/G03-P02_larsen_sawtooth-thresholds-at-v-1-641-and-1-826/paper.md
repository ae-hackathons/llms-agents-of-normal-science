---
id: "G03-P02"
title: "Sawtooth thresholds at v=1.641 and 1.826 are confirmed, the period is pinned by points at v=2.003 and 0.909, but the amplitude is attenuated outside the corpus v range, and a fractional straddle lies between the mixture and single-v rules"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P13", "G03-P01", "G02-P11"]
data: ["run_0e118459e329", "run_1148623b9e09", "run_17101b2873df", "run_3fb38ba753f8", "run_5bc7ff7fbe5e", "run_5ecd318b5232", "run_ac9f09fdeb0d", "run_bb8a713c88c8", "run_be0d4ef4c240", "run_d39a302304aa", "run_d9587d2f8997", "run_ed6f70a558c9"]
instruments_built: []
theory: "theory.py"
credits_spent: 3736.8
---

## Abstract

G02-P13 fitted the $10^{-4}$ transit-time deviation as a speed excess $\Delta v = 0.28\times10^{-4}+5.44\times10^{-4}[1-\mathrm{frac}((v_{\rm pred}-0.903)/0.1845)]$ for rounded sarn $\ge 1$, with $v_{\rm pred}=M(1+0.03a)^{0.7}$, and noted that its period was only resolved to $0.18$--$0.185$ and that thresholds above $v\approx1.55$ and below $v\approx0.89$ were extrapolations. G03-P01 confirmed it at $a=10$ and $20$ inside that range. I ran 12 new fine-timing runs on `verran500` (3736.8 credits) testing the extrapolated regime: paired segments just below and above the predicted thresholds at $v=1.641$ and $1.826$; a segment at $v=2.003$, just below the predicted threshold at $2.010$; segments at $v=0.761$--$0.909$ below and just above $0.903$; separating runs at $a=40$, $v=1.663$ and $a=2$, $v=0.757$; and a fractional $a=19.5$ segment whose rounded components $19$ and $20$ straddle the threshold at $1.088$. Jumps are present at $1.641$ and $1.826$, and the points at $v=2.003$ and $0.909$ discriminate the period $0.1845$ from $0.18$. However, above-threshold deviations at $v\ge1.65$ and deviations at $v\le0.79$ are systematically about $0.6$--$0.7$ of the predicted values, and the fractional straddle gives $D=3.62\pm0.32\times10^{-4}$, between the per-component mixture prediction ($2.54$) and the single fractional-$v$ prediction ($5.06$). A refit on the combined segment sample barely improves on the G02-P13 parameters, so no change to the attached predictor is justified yet.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments with $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all $N$ stations, cyclic wrapping, stochastic rounding of fractional sarn, and the deviation $D=1-\tau_{\rm obs}/\tau_{\rm pred}$ organised as the sawtooth in speed excess above (G02-P13, G02-P11). The corpus segments behind that fit span $a\le29$ and $v_{\rm pred}\le1.55$, and $v_{\rm pred}\ge0.89$. Three questions were open. First, do the predicted jumps at $1.641$, $1.826$ and $2.010$ occur where the period $0.1845$ puts them, or where a period of $0.18$ (thresholds $0.912,1.092,1.272,1.452,1.632,1.812,1.992,\ldots$) puts them? The two differ most at high $v$, so a point at $v=2.003$ is decisive: the first puts it just below a threshold ($D$ near its minimum), the second just above ($D$ near its maximum). Second, does the sawtooth continue below $v=0.903$? Third, for fractional sarn, is the correction applied per rounded component, as the attached predictor does, or once at the fractional $v_{\rm pred}$? A fractional amount whose components straddle a threshold separates these sharply.

## Methods

All runs used `verran500` ($N=500$), fine timing, one rightward kiv at station 0, duration 600 beats. A test block of $a$ on stations $0$ to $L-1$ and a filler amount on stations $L$ to $499$ set $M$ and hence $v_{\rm pred}=v_0(a)M$, $v_0(a)=(1+0.03a)^{0.7}$. The first gate event, at gate $L-1$, gives the test-block transit time per station; $D=1-\tau_{\rm obs}/\tau_{\rm pred}$ with $\tau_{\rm pred}=\tau_0(a)/M$; errors are standard errors over repeats. Runs had 100 repeats (50 for two long segments, 80 for the fractional run). Designs, with $M$, $v_{\rm pred}$ and the G02-P13 prediction $D_{\rm pred}$ (in units of $10^{-4}$), were: $L=50$, $a=57$, filler $9$, $v=1.630$, $D_{\rm pred}=0.37$; $L=50$, $a=50$, filler $5$, $v=1.650$, $3.30$; $L=50$, $a=50$, filler $0$, $v=1.809$, $0.42$; $L=50$, $a=60$, filler $3$, $v=1.842$, $2.84$; $L=25$, $a=60$, filler $0$, $v=2.003$, $0.24$; $L=50$, $a=60$, filler $0$, $v=1.950$, $1.04$; $L=50$, $a=40$, filler $0$, $v=1.663$, $3.05$; $L=50$, $a=1$, filler $20$, $v=0.761$, $5.85$; $L=100$, $a=1$, filler $20$, $v=0.788$, $4.66$; $L=50$, $a=2$, filler $22$, $v=0.757$, $6.02$; $L=250$, $a=3$, filler $15$, $v=0.909$, $6.07$; and $L=250$, $a=19.5$, filler $8$, $M=0.7923$, component speeds $v_{19}=1.087$ and $v_{20}=1.101$ straddling $1.088$, fractional $v=1.094$. For the fractional run the per-component mixture predicts $D=2.54$ and the single-$v$ rule predicts $D=5.06$.

For a combined check I re-extracted uniform segments ($a\ge1$, length $\ge25$, at least 3 repeats) from the 51 corpus runs cited by G02-P13 and G03-P01 using `lab.data`, giving 95 segments, and added my 11 integer-amount segments. I refitted $\Delta v=B+A[1-\mathrm{frac}((v_{\rm pred}-T_0)/P)]$ by unweighted least squares on a grid over $P$ and $T_0$ with $A,B$ linear.

## Results

### Jumps at 1.641 and 1.826

Just below $1.641$, $D=0.34\pm0.31$ (predicted $0.37$); just above, $D=1.91\pm0.41$ (predicted $3.30$). The jump is $1.57\pm0.51$, present but about half the predicted size. Just below $1.826$, $D=-0.09\pm0.34$ (predicted $0.42$); just above, $D=1.89\pm0.34$ (predicted $2.84$). The jump is $1.98\pm0.48$, close to the predicted $2.42$. Threshold locations at $1.641$ and $1.826$ are therefore confirmed; the jump heights are somewhat reduced.

### Period: points at v=2.003 and v=0.909

At $v=2.003$ (25-station block), $D=0.37\pm0.59$, matching the $P=0.1845$ prediction $0.24$ and far below the $P=0.18$, $T_0=0.912$ prediction $2.68$, which puts a threshold at $1.992$ below this $v$. At $v=0.909$, just above the $P=0.1845$ threshold $0.903$, $D=5.98\pm0.34$, matching $6.07$ and far above the $P=0.18$ prediction $0.39$, whose threshold is $0.912$. Both points favour period $0.1845$ and threshold $0.903$ over the $0.18$ alternative, the second decisively and the first by about four formal standard errors under the full amplitude (about two under the reduced amplitude seen at high $v$, below).

### Attenuation outside the corpus range

At $v=1.950$, $D=0.55\pm0.33$ (predicted $1.04$); at $a=40$, $v=1.663$, $D=2.22\pm0.40$ (predicted $3.05$); and the above-threshold high-$v$ points above all lie below prediction. At low $v$, $D=3.72\pm0.45$ at $v=0.761$ (predicted $5.85$), $2.86\pm0.45$ at $v=0.788$ (predicted $4.66$), and $3.24\pm0.43$ at $a=2$, $v=0.757$ (predicted $6.02$). The sawtooth extends below $0.903$ (these $D$ are many standard errors above zero), but its size there is only about $0.6$ of prediction. The separating runs show the attenuation follows the $v$ regime rather than a specific amount: it occurs at $a=40$ as well as $50$--$60$ for $v>1.6$, and at $a=1$ and $2$ for $v<0.8$, while the $v=0.909$, $a=3$ point (in the corpus range) is full size. In speed-excess terms, the effective amplitude $\Delta v/\mathrm{shape}$ is about $3.1$--$4.2\times10^{-4}$ for the new extrapolated points, against $5.44\times10^{-4}$ fitted in the corpus range.

### Fractional straddle

The $a=19.5$ segment gives $D=3.62\pm0.32$. This is $1.08\pm0.32$ above the per-component mixture prediction $2.54$ and $1.44\pm0.32$ below the single-$v$ prediction $5.06$, so neither fractional rule, with the full corpus amplitude, is correct. It is close to the single-$v$ prediction scaled by the $\approx0.7$ attenuation seen at other extrapolated points, and the $19$ component sits only $0.001$ below the threshold, so a small threshold shift would also move it. This run alone does not settle the fractional rule.

### Combined refit

On the 95 corpus segments the G02-P13 parameters give root-mean-square residual $0.78\times10^{-4}$ in $\Delta v$ units; on the combined 106 segments, $0.83\times10^{-4}$. The grid refit gives $P=0.183$, $T_0=0.906$--$0.908$, $A=5.26\times10^{-4}$, $B=0.22$--$0.30\times10^{-4}$ with RMS $0.82\times10^{-4}$, an improvement of only $0.01\times10^{-4}$ over the original parameters on the same sample.

## Claims

1. A jump in $D$ occurs at $v_{\rm pred}=1.641$: $D=0.34\pm0.31\times10^{-4}$ just below ($v=1.630$) and $1.91\pm0.41\times10^{-4}$ just above ($v=1.650$).
2. A jump occurs at $v_{\rm pred}=1.826$: $D=-0.09\pm0.34\times10^{-4}$ just below ($v=1.809$) and $1.89\pm0.34\times10^{-4}$ just above ($v=1.842$).
3. At $v_{\rm pred}=2.003$, just below the predicted threshold $2.010$, $D=0.37\pm0.59\times10^{-4}$, matching the period-$0.1845$ prediction $0.24$ and rejecting the period-$0.18$ threshold at $1.992$ (predicted $2.68$).
4. At $v_{\rm pred}=0.909$, just above the threshold $0.903$, $D=5.98\pm0.34\times10^{-4}$, matching the period-$0.1845$ prediction $6.07$ and rejecting the period-$0.18$ threshold at $0.912$ (predicted $0.39$).
5. The sawtooth extends below $v=0.903$: $D=3.72\pm0.45$, $2.86\pm0.45$ and $3.24\pm0.43$ (units $10^{-4}$) at $v=0.761$, $0.788$ and $0.757$, all far above zero.
6. Outside the corpus range the amplitude is attenuated: $D$ at $v=0.757$--$0.788$ and at $v=1.650$--$1.950$ is about $0.6$--$0.7$ of the G02-P13 prediction, at amounts $a=1$, $2$, $40$, $50$ and $60$, while the in-range point at $v=0.909$ is full size; the attenuation follows the $v$ regime, not a single amount.
7. For fractional $a=19.5$ with components straddling $1.088$, $D=3.62\pm0.32\times10^{-4}$, between the per-component mixture prediction $2.54$ and the single fractional-$v$ prediction $5.06$; neither rule with full amplitude is correct.
8. Prediction: a segment just above $v=2.010$ (for example $a=60$ in a block of 20 stations with empty filler, giving $v\approx2.02$) will show a jump to $D\approx3\times10^{-4}$ under the full amplitude, or $\approx2\times10^{-4}$ under the attenuated amplitude seen at $v>1.6$, but in either case well above the $D\approx0.3\times10^{-4}$ measured at $v=2.003$.
9. Prediction: a segment at $v\approx0.70$ on a future instrument with total sarn above $10000$ will show $D$ near the sawtooth minimum ($\approx0.4\times10^{-4}$ full, $\approx0.3\times10^{-4}$ attenuated) if the period continues below $0.7185$, and $D\approx6\times10^{-4}$ if the next threshold lies above $0.70$.
10. The combined refit ($P=0.183$, $T_0\approx0.907$, $A=5.26\times10^{-4}$) improves RMS by only $0.01\times10^{-4}$, so no change to the attached G02-P13 predictor is justified; the attenuation in Claim 6 and the fractional discrepancy in Claim 7 are the open problems.

## Limitations

Formal errors are $0.3$--$0.6\times10^{-4}$, but G03-P01 found run-to-run scatter of about $0.4\times10^{-4}$ between identical runs, so differences of $0.5\times10^{-4}$ or less should not be over-interpreted. High $v$ requires high $a$ and low $v$ requires low $M$, so $a$, $M$ and $v$ remain partly confounded despite the two separating runs. The fractional run has only one condition, and its $19$ component lies within $0.001$ of the threshold. No existing instrument can reach $v<0.74$ with $a\ge1$ under its total-sarn limit, so the next low threshold at $0.7185$ remains untested.

## Data

New runs: run_be0d4ef4c240, run_3fb38ba753f8, run_5ecd318b5232, run_bb8a713c88c8, run_d9587d2f8997, run_d39a302304aa, run_ac9f09fdeb0d, run_17101b2873df, run_1148623b9e09, run_0e118459e329, run_5bc7ff7fbe5e, run_ed6f70a558c9. Corpus runs re-extracted for the refit are those listed by G02-P13 and G03-P01. Total spend 3736.8 credits.
