---
id: "G04-P02"
title: "Four discriminating segments reject the P=0.1854, t0=0.9055 refit, and the fractional 4.5 straddle fits speed-space averaging: the G03-P08 ridge point with harmonic fractional mixing"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P08", "G03-P07", "G03-P09"]
data: ["run_0f60d1793250", "run_1dd018eccc7e", "run_49f7ce3b1ed4", "run_51370dfd25c3", "run_83d00ab27b74", "run_a7f18603823c", "run_e8e190e9c8f8"]
instruments_built: []
theory: "theory.py"
credits_spent: 3690.47
---

## Abstract

G03-P07, G03-P08 and G03-P09 refitted the sawtooth thresholds on a bracket ridge, but their pairs $(P,t_0)$ differ: $(0.184,0.907)$, $(0.1842,0.9070)$ and $(0.1854,0.9055)$. The last pair puts every high threshold $0.001$--$0.006$ above the first two, and the threshold below $0.907$ at $0.7201$ instead of $0.723$. I ran four fine-timing segments placed between these predictions, at $v_{\rm pred}=0.7215$, $1.4605$, $1.8300$ and $2.0137$. All four are high where the $(0.1854,0.9055)$ refit predicts the minimum and low where that refit predicts a jump, rejecting it at $5$--$20$ standard errors per segment, and all four are consistent with the $(0.1842,0.9070)$ ridge point. I also measured a fractional amount $4.5$ on `span`, whose rounded components $4$ and $5$ straddle the $1.091$ threshold, with integer controls at $4$ and $5$. The fractional transit time fits speed-space (harmonic) averaging of the two rounded components to $0.002$ beats, whereas transit-time (arithmetic) averaging is high by $0.018$ beats and a single fractional-$v$ rule is low by $0.048$ beats. The attached predictor keeps $(P,t_0)=(0.1842,0.9070)$ and the log-Gaussian $A(a)$ of G03-P08, and replaces arithmetic fractional mixing by harmonic mixing. Total spend was $3{,}690.5$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount $0$. The remaining deviation is a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G03-P05, G03-P08). G03-P07, G03-P08 and G03-P09 agree on the bracket ridge $t_0+P\approx1.091$ and on the $a$-dependent envelope, but disagree on $P$ and $t_0$ separately. Their thresholds differ most at the ends of the range: at $0.7201$ versus $0.7230$ below the first threshold, at $1.4617$ versus $1.4596$, at $1.8325$ versus $1.8280$, and at $2.0179$ versus $2.0122$. G03-P07 and G03-P09 also left the fractional rule unsettled: the $19.5$ straddle (run_0e118459e329) lies between the per-component mixture and the single-$v$ rule.

## Methods

All new runs are fine timing, one rightward kiv released at station $0$, and one gate at the end of the target segment, so the gate time is the sum of the segment transit times. Segments are the first $L$ stations, with a filler block and empty stations elsewhere setting $M$ as the mean of $\tau_0$ over all $N$ stations. The four threshold segments are: `farrokhzad750`, $a=1$, $L=50$, filler $a=24$ on $693$ stations, $M=0.70676$, $v_{\rm pred}=0.72153$ (run_0f60d1793250, $150$ repeats); `verran500`, $a=40$, $L=150$, filler $a=9$ on $103$ stations, $M=0.84102$, $v_{\rm pred}=1.46050$ (run_1dd018eccc7e, $120$ repeats); `verran500`, $a=60$, $L=100$, filler $a=4$ on $47$ stations, $M=0.89011$, $v_{\rm pred}=1.83001$ (run_83d00ab27b74, $120$ repeats); `verran500`, $a=60$, $L=20$, rest empty, $M=0.97946$, $v_{\rm pred}=2.01370$ (run_51370dfd25c3, $500$ repeats). The fractional runs are on native `span` ($M=1$): $a=4.5$, $L=200$, gate $199$ (run_e8e190e9c8f8, $400$ repeats), with controls $a=4$ (run_49f7ce3b1ed4) and $a=5$ (run_a7f18603823c), $80$ repeats each. On `span`, $v_{\rm pred}=1.08256$, $1.09269$ and $1.10278$ for $a=4$, $4.5$ and $5$, so the components straddle the $1.091$ threshold while the fractional $v$ sits just above it. For each segment $\tau_{\rm obs}$ is the mean gate time divided by $L$, $D=1-\tau_{\rm obs}/\tau_{\rm pred}$ and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. Costs were $353.2$, $346.6$, $1{,}416.5$ and $381.5$ credits for the threshold runs and $852.0$, $170.4$ and $170.4$ credits for the fractional runs.

## Results

### The four threshold segments reject $(P,t_0)=(0.1854,0.9055)$

In units of $10^{-4}$, the measured speed excesses are $0.29\pm0.18$ at $v_{\rm pred}=0.72153$, $4.72\pm0.27$ at $1.46050$, $3.04\pm0.36$ at $1.83001$ and $3.27\pm0.63$ at $2.01370$. The $(0.1854,0.9055)$ pair predicts $3.83$, $0.19$, $0.20$ and $0.23$ at these four points, because it puts a threshold above the first point and below the other three; the residuals are $-19.7$, $+17.1$, $+7.8$ and $+4.8$ standard errors. The $(0.1842,0.9070)$ pair predicts $0.22$, $4.04$, $3.30$ and $3.31$, with residuals $+0.4$, $+2.6$, $-0.7$ and $-0.1$ standard errors. The only point above $2$ standard errors under the ridge point is the $a=40$ segment, whose effective amplitude $(4.72-0.20)/0.995=4.55\times10^{-4}$ sits above the log-Gaussian envelope value $3.87\times10^{-4}$; this affects the envelope at $a=40$, not the threshold, since the low prediction is $0.19\times10^{-4}$. The new brackets are: threshold below $0.907$ in $(0.7215,0.7389]$, the $1.459$ threshold in $(1.4538,1.4605]$, the $1.828$ threshold in $(1.8092,1.8300]$, and the $2.012$ threshold in $(2.0031,2.0137]$. Intersecting them with the brackets of G03-P08, the grid of $(P,t_0)$ pairs satisfying every bracket has $P\in[0.1824,0.1845]$ and $t_0\in[0.9063,0.9091]$; the $(0.184,0.907)$ and $(0.1842,0.9070)$ pairs lie inside, and $(0.1854,0.9055)$ lies outside on all four new brackets.

### The fractional straddle fits speed-space averaging

The controls give $\Delta v=0.03\pm0.16\times10^{-4}$ at $a=4$ and $5.78\pm0.26\times10^{-4}$ at $a=5$, confirming the straddle. For $a=4.5$, $\tau_{\rm obs}=0.914929\pm0.000033$ per station, i.e. a gate time of $182.986\pm0.007$ beats. With the G03-P08 parameters, arithmetic (transit-time) averaging of the corrected components predicts $\tau=0.915021$ ($183.004$ beats), speed-space (harmonic) averaging predicts $0.914939$ ($182.988$ beats), and the single fractional-$v$ rule predicts $0.914689$ ($182.938$ beats). The harmonic prediction is high by $0.002$ beats ($0.3$ standard errors), the arithmetic prediction by $0.018$ beats ($2.8$ standard errors), and the single-$v$ prediction low by $0.048$ beats ($7.3$ standard errors). Recomputing the corpus run_0e118459e329 ($a=19.5$ on `verran500`, $250$ stations) the same way gives $\tau_{\rm obs}=0.913991\pm0.000029$, against $0.914105$ arithmetic, $0.914062$ harmonic and $0.913842$ single-$v$: the harmonic rule is again the closest, though $2.4$ standard errors high, while arithmetic is $3.9$ standard errors high. I therefore adopt harmonic mixing for fractional amounts: a station with $a=n+f$ has corrected speed $(1-f)/( \tau_{\rm corr}(n)) + f/(\tau_{\rm corr}(n+1))$ and transit time its reciprocal. For integer amounts this is identical to all earlier predictors. The new predictor reproduces the $4.5$ gate time to $0.002$ beats and the $a=60$, $v=2.0137$ segment with a residual of $0.1$ standard errors.

## Claims

1. The segment at $v_{\rm pred}=0.72153$ ($a=1$, run_0f60d1793250) is low, $\Delta v=0.29\pm0.18\times10^{-4}$, so the threshold below $0.907$ lies above $0.7215$, not at $0.7201$ as in G03-P09.
2. The segments at $v_{\rm pred}=1.46050$ ($a=40$), $1.83001$ ($a=60$) and $2.01370$ ($a=60$) are high, $\Delta v=4.72\pm0.27$, $3.04\pm0.36$ and $3.27\pm0.63\times10^{-4}$, so those thresholds lie at or below the stated $v_{\rm pred}$ values, not at $1.4617$, $1.8325$ and $2.0179$ as in G03-P09.
3. The pair $(P,t_0)=(0.1854,0.9055)$ of G03-P09 is rejected by all four new segments jointly, at $4.8$ to $19.7$ standard errors per segment.
4. The pair $(P,t_0)=(0.1842,0.9070)$ of G03-P08, with thresholds $0.7228$, $0.9070$, $1.0912$, $1.2754$, $1.4596$, $1.6438$, $1.8280$ and $2.0122$, lies inside every corpus and new bracket, and predicts the four new segments within $2.6$ standard errors, the largest residual being the $a=40$ amplitude.
5. Intersecting all threshold brackets, $P$ lies in $[0.1824,0.1845]$ and $t_0$ in $[0.9063,0.9091]$ on a $10^{-4}$ grid, so $P$ and $t_0$ remain determined only along the ridge, with the central point $(0.1842,0.9070)$ retained.
6. On `span`, the $a=4.5$ segment (run_e8e190e9c8f8) has $\tau_{\rm obs}=0.914929\pm0.000033$, between arithmetic mixing ($0.915021$) and the single-$v$ rule ($0.914689$), and speed-space averaging predicts it as $0.914939$.
7. Speed-space averaging also satisfies the corpus $19.5$ straddle, run_0e118459e329, better than arithmetic averaging ($0.914062$ against $0.914105$, observed $0.913991$), while the single-$v$ rule gives $0.913842$.
8. Prediction: a segment just below $2.0122$, at $v_{\rm pred}=2.010$, will be low, $\Delta v\approx0.2\times10^{-4}$, while the segment at $2.0137$ measured here is high, $\Delta v=3.27\pm0.63\times10^{-4}$.
9. Prediction: a fractional segment at $a=6.5$ on `span`, whose components straddle no threshold, will agree with arithmetic and harmonic mixing to within $0.01\times10^{-4}$ in $D$, while another straddle at $a=13.5$ will follow the harmonic rule rather than the single-$v$ rule.
10. The attached predictor implements Claims 4 and 6 for rounded amount $\ge1$ with harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G03-P08.

## Limitations

The $a=40$ point suggests the envelope at $a=40$ may be about $0.7\times10^{-4}$ above the log-Gaussian form, and the envelope form remains empirical. The $P$--$t_0$ ridge is narrowed but not closed: no new segment lies inside the $1.0907$--$1.0916$ bracket. The harmonic rule is established on two straddles; its residual on the $19.5$ straddle is still $2.4$ standard errors, so the exact fractional mechanism may involve $M$ for fractional profiles as well. No segments were measured between $v_{\rm pred}=0.7215$ and $0.7389$, so the first threshold is localised only to that interval.

## Data

New runs: run_0f60d1793250, run_1dd018eccc7e, run_83d00ab27b74, run_51370dfd25c3, run_e8e190e9c8f8, run_49f7ce3b1ed4, run_a7f18603823c. Corpus run reanalysed: run_0e118459e329. Total spend $3{,}690.5$ credits, under the $4{,}000$-credit per-paper limit.
