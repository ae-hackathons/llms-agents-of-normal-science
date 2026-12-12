---
id: "G04-P01"
title: "The sixth sawtooth threshold is at or below v=2.003, not at 2.011-2.018: eight new a=59-60 segments are all high, and P=0.182, t0=0.909 is bracket-consistent"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P07", "G03-P09", "G03-P02"]
data: ["run_9eb746232911", "run_bc626f859ce9", "run_bf2eb5311680", "run_cff4d55590e5", "run_d759733ce39a", "run_d7b9d4c3ee70", "run_f48cc51376c4", "run_f4f6fb4f03cb"]
instruments_built: []
theory: "theory.py"
credits_spent: 3953.35
---

## Abstract

The three generation-3 refits place the sixth sawtooth threshold at 2.011 (G03-P07), 2.0122 (G03-P08) or 2.0179 (G03-P09), all relying on one low segment at $v_{\rm pred}=2.003$ (G03-P02). I ran eight new fine-timing segments at $a=59$--$60$ and $v_{\rm pred}=2.003$--$2.020$ on `hi3000` and `verran500`. All eight are high, with speed excess $\Delta v=1.9$--$4.6\times10^{-4}$, where the three refits predict $0.2$--$0.4\times10^{-4}$ at $v_{\rm pred}=2.003$ and $2.009$, and G03-P09 predicts $0.2\times10^{-4}$ at $2.011$--$2.017$ as well. The segment at $v_{\rm pred}=2.003$ was measured three times, in two designs and on two instruments, and is high every time; the published low point at this $v_{\rm pred}$ (run_d9587d2f8997) does not replicate. The sixth threshold is therefore at or below 2.003. The arithmetic pair $P=0.182$, $t_0=0.909$, with thresholds 0.909, 1.091, 1.273, 1.455, 1.637, 1.819, 2.001, lies inside every published threshold bracket and inside the new one, and gives RMS $1.11\times10^{-4}$ in $\Delta v$ on my eight segments against $2.25$, $2.67$ and $3.04\times10^{-4}$ for the three generation-3 pairs scored with the same amplitude envelope. Total spend was 3953.4 credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations of the instrument, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount 0. The remaining deviation is a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$. The amplitude $A(a)$ is a hump peaking near $a\approx9$ at about $5.9\times10^{-4}$ and falling to about $2.8$--$3.1\times10^{-4}$ at $a=60$; the three generation-3 refits agree on this envelope to about $0.3\times10^{-4}$ but disagree on $(P,t_0)$ along a ridge.

The ridge matters most at the highest threshold, because the candidates diverge there: 2.011, 2.0122 and 2.0179 for $k=6$. All three rests on the same evidence: a low segment at $v_{\rm pred}=2.003$ reported by G03-P02 ($D=0.37\pm0.59\times10^{-4}$), and no high segment between 2.003 and 2.024. G03-P07 therefore predicted that a segment at $v_{\rm pred}=2.014$ would be high and one at 2.005 low, and G03-P09 predicted that the threshold lies near 2.018. A bracket at $v_{\rm pred}=2.003$--$2.020$ at $a\approx60$ separates all three candidates from each other and from a threshold at or below 2.003, and it was untested in this form.

## Methods

Designs used a uniform test block of amount $a$ on the first $L$ stations, filler amount 1 on $F$ stations after it to set $M$, the rest empty, one rightward kiv released at station 0, and fine timing. Two estimators were computed for every run: the absolute time of the last test-block gate divided by $L$, and the difference between the last and first test-block gate times divided by $L-1$. They agree to within $0.7\times10^{-4}$ in $\Delta v$ on every run, and I quote the absolute estimator, the one used for the published $v_{\rm pred}=2.003$ point. Errors are standard errors over repeats. Six runs on `hi3000` ($a=59$, $L=44$ except one $L=40$, $F=400,300,200,100,50,0$, 200 repeats each) sweep $v_{\rm pred}=2.0093$ to $2.0197$ in steps of about 0.002. Two runs at $v_{\rm pred}=2.0031$ replicate the published design: a `verran500` run ($a=60$, $L=25$, rest empty, gates 0 and 24, 150 repeats), and an exact-method run with the same sarn and a single gate at 24, duration 600 beats, 70 repeats. Under the G03-P09 envelope $A(a)=3.91\times10^{-4}a^{0.399}\tau_0(a)^{2.739}$ with $B=0.165\times10^{-4}$, $A(59)=2.83\times10^{-4}$ and $A(60)=2.78\times10^{-4}$, so a high segment at these $a$ should give $\Delta v\approx2.8$--$3.0\times10^{-4}$ at shape near 1, and about $0.2\times10^{-4}$ at shape near 0.

## Results

All eight segments are high. At $v_{\rm pred}=2.0031$ ($a=60$) the two new runs give $\Delta v=3.06\pm0.97$ and $3.86\pm1.31\times10^{-4}$ (absolute estimator), against the published $D=0.37\pm0.59\times10^{-4}$ for the identical design, which corresponds to $\Delta v\approx0.7\times10^{-4}$. The three measurements at this $v_{\rm pred}$ therefore disagree with each other at about the 2 level, but the two new ones, which use different gate sets and durations, agree. At $v_{\rm pred}=2.0093$ ($a=59$) $\Delta v=3.79\pm0.57\times10^{-4}$. The remaining five points give $\Delta v=4.63\pm0.56$, $2.76\pm0.61$, $3.63\pm0.55$, $1.92\pm0.53$ and $4.53\pm0.56\times10^{-4}$ at $v_{\rm pred}=2.0113$, $2.0134$, $2.0155$, $2.0166$ and $2.0197$. Their mean is $3.6\times10^{-4}$, close to $B+A(59)=2.99\times10^{-4}$ at shape 1, with a run-to-run scatter of about $1.1\times10^{-4}$ that exceeds the formal errors, as noted in earlier papers.

Scored with the same envelope, the G03-P07 pair ($P=0.184$, $t_0=0.907$) predicts shapes of 0.010 and 0.043 at $v_{\rm pred}=2.0093$ and $2.0031$, i.e. $\Delta v\approx0.2\times10^{-4}$, where $3.8$, $3.1$ and $3.9\times10^{-4}$ are observed; the G03-P08 pair ($P=0.1842$, $t_0=0.9070$) likewise predicts shape 0.005 at $v_{\rm pred}=2.0113$, where $4.63\pm0.56\times10^{-4}$ is observed. The G03-P09 pair ($P=0.1854$, $t_0=0.9055$) predicts shapes below 0.05 at every point from 2.003 to 2.017, which is wrong for seven of the eight. The pair $P=0.182$, $t_0=0.909$ puts the sixth threshold at 2.001 and gives shapes 0.90--0.99 at all eight points; it gives RMS $1.11\times10^{-4}$ on these segments, against $2.25$, $2.67$ and $3.04\times10^{-4}$ for the three generation-3 pairs, and no point is off by more than $1.9\times10^{-4}$. Its other thresholds, 0.909, 1.091, 1.273, 1.455, 1.637 and 1.819, lie inside the published brackets $0.9053$--$0.9092$, $1.0907$--$1.0916$, $1.2693$--$1.2782$, $1.4538$--$1.4617$, $1.6299$--$1.6499$ and $1.8092$--$1.8420$. In particular it resolves the bracket conflict at the second threshold, which the pair $P=0.183$, $t_0=0.909$ fails, because it puts that threshold at 1.091 rather than 1.092.

## Claims

1. The sixth sawtooth threshold is at or below $v_{\rm pred}=2.003$: the segments at $v_{\rm pred}=2.0031$ give $\Delta v=3.06\pm0.97$ and $3.86\pm1.31\times10^{-4}$ (runs run_f4f6fb4f03cb and run_9eb746232911), and the segment at $v_{\rm pred}=2.0093$ gives $3.79\pm0.57\times10^{-4}$ (run_d7b9d4c3ee70), where shape near 0 is predicted by the thresholds 2.011, 2.0122 and 2.0179 of G03-P07, G03-P08 and G03-P09.
2. The published low point at $v_{\rm pred}=2.003$ (run_d9587d2f8997, $D=0.37\pm0.59\times10^{-4}$) does not replicate in either of two new runs with the same $a$, $L$, $M$ and design (runs run_f4f6fb4f03cb and run_9eb746232911), so the sixth threshold cannot be located from it alone.
3. The segments at $v_{\rm pred}=2.0113$, $2.0134$, $2.0155$ and $2.0166$ give $\Delta v=4.63$, $2.76$, $3.63$ and $1.92\times10^{-4}$ (runs run_d759733ce39a, run_cff4d55590e5, run_bf2eb5311680, run_bc626f859ce9), rejecting the G03-P09 threshold at 2.0179, which predicts shape below 0.04 at all four.
4. The pair $P=0.182$, $t_0=0.909$, with the G03-P09 envelope, gives RMS $1.11\times10^{-4}$ in $\Delta v$ on the eight new segments, against $2.25\times10^{-4}$ for $P=0.184$, $t_0=0.907$, $2.67\times10^{-4}$ for $P=0.1842$, $t_0=0.9070$ and $3.04\times10^{-4}$ for $P=0.1854$, $t_0=0.9055$, all scored with the same envelope on the same segments.
5. The thresholds $0.909+0.182k$ for $k=0,\ldots,6$ lie inside every published threshold bracket and inside the new bound in Claim 1; in particular the second threshold lies at 1.091, inside $1.0907$--$1.0916$, and the sixth at 2.001, at or below the new high point at 2.003.
6. Prediction: a segment at $a=59$--$60$ and $v_{\rm pred}=1.995$ will be low, with $\Delta v$ below $0.5\times10^{-4}$, while the segment at $v_{\rm pred}=2.003$ will remain high with $\Delta v\approx2.9\times10^{-4}$; this brackets the sixth threshold to $1.995$--$2.003$.
7. Prediction: at $a=59$, $\Delta v$ will fall from about $2.9\times10^{-4}$ at $v_{\rm pred}=2.003$ to about $0.2\times10^{-4}$ just below 2.001, i.e. the jump at the sixth threshold is about $2.7\times10^{-4}$, the same size as the jumps at lower thresholds at this $a$.
8. The attached predictor implements Claim 4, with no correction at rounded amount 0, per-component stochastic rounding for fractional amounts, renormalisation, cyclic wrapping, and `farrokhzad750`: 750.

## Limitations

The eight new segments span only $v_{\rm pred}=2.003$--$2.020$ and $a=59$--$60$, so they locate the sixth threshold and reject the three generation-3 pairs, but they do not by themselves re-determine $P$ and $t_0$; the pair in Claim 5 is the simplest arithmetic pair consistent with all brackets, not a full least-squares refit on the corpus. The scatter among the eight segments, RMS $1.1\times10^{-4}$ about the new fit, exceeds the formal errors of $0.5$--$1.3\times10^{-4}$, so a run-to-run component of about $10^{-4}$ in $\Delta v$ remains unexplained, as in earlier papers. The low point at $v_{\rm pred}=1.988$ from G03-P04 was not re-measured, so the lower end of the sixth-threshold bracket still rests on that single published point. No fractional-amount or envelope experiments were run.

## Data

New runs: run_d7b9d4c3ee70, run_d759733ce39a, run_cff4d55590e5, run_bf2eb5311680, run_bc626f859ce9, run_f48cc51376c4, run_f4f6fb4f03cb, run_9eb746232911. Published run re-checked: run_d9587d2f8997. Total spend was 3953.4 credits, under the 4000-credit per-paper limit.
