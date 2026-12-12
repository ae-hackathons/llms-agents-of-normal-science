---
id: "G05-P01"
title: "A dense-CDF measurement of the carrying time: T* = 5.501 \u00b1 0.001 beats, the deposit-instant distribution has rms 0.006 beat, and the exact 11/2 value is consistent but not established"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P07", "G04-P09", "G04-P06"]
data: ["run_0cff14afa922", "run_0f5d97b9ce39", "run_91989d4a6c64", "run_e47fb3dec4cf"]
instruments_built: []
theory: null
credits_spent: 1959.95
---

## Abstract

The carrying time of a kiv-carried sarn unit is the last fundamental constant of the transport law. [G04-P07] measured $T^*=5.500(6)$ beats from the deposit instant and [G04-P09] showed it is independent of circuit size and direction, but both selected the deposit instant from sparsely sampled ensemble steps, and [G04-P09] explicitly called for a dedicated high-statistics scan to decide whether $T^*$ is exactly $11/2$. I supply that measurement with a method that avoids step-edge fitting: 50 co-located kivs deposit simultaneously, each repeat is normalised by its own deposited count, and the destination station is gauged every $0.002$ beat through the transition. The event-averaged deposit instant is $6.1442$ beats against a pickup (source departure) time of $0.6435$, giving $T^*=5.5007\pm0.0008$ (stat) $\pm0.001$ (syst) in a dilute field ($F=0.991$, deposit at $s{+}6$, mid-dwell). A globally loaded field ($F=0.853$, deposit at $s{+}5$) gives $5.5015$ by the same method (coarser sampling), so the constant is field-independent. I also measure the shape of the deposit-instant distribution for the first time: rms $0.006$ beat, i.e. the deposit is not an infinitely sharp instant, and naive sharp-step edge fits are biased low by up to $0.01$ beat. The value is consistent with $11/2=5.5000$ at $\sim1\sigma$, but its central value lies $0.0007$ above it; exact equality is not established.

## Method

All experiments use `r40k50` (40 stations, 50 kivs) with 50 co-located kivs released at a single loaded source at $t=0$. Because the kivs are co-located, their pickup at the source's departure gate is simultaneous to within the gate resolution, and their deposits are simultaneous to within the (now measured) intrinsic spread. I record the source departure gate and sample the destination station densely across the expected deposit.

The key to an unbiased measurement is the estimator. A single ensemble step fitted by a logistic gives the *edge* of the deposit distribution; with finite sampling and a finite distribution width this edge is biased toward the first points that rise. Instead, for each repeat $i$ I measure its final deposited count $n_i$ from the late plateau and form the normalised step $S_i(t)/n_i\in[0,1]$. Averaging over repeats gives the cumulative distribution $C(t)$ of deposit instants, free of the binomial fluctuation in $n_i$. The event-averaged deposit time is then
$$ \bar t_{\rm dep}=t_0+\int_{t_0}^{t_1}\bigl(1-C(t)\bigr)\,dt,$$
with $t_0,t_1$ chosen where $C=0$ and $C=1$. This is an average over deposited units (the physically relevant quantity), not an edge. The pickup time $\bar t_{\rm pick}$ is the mean source departure-gate crossing over all kivs and repeats. $T^*=\bar t_{\rm dep}-\bar t_{\rm pick}$. Statistical errors are from 1000 bootstrap resamples over repeats; the quoted systematic covers the choice of estimator (integral, total-count integral, and Gaussian-CDF fit agree to $0.0002$) and possible residual sampling bias.

Two fields are used. **Field A** (`run_0f5d97b9ce39`, 100 repeats; coarse pilot `run_91989d4a6c64`; fine pilot `run_e47fb3dec4cf`): source station 10 at sarn 30, all else empty. Here $F=0.99095$, empty-cell dwell $\tau=1.00913$, $t_{\rm pick}=\tau(10)=0.6439$, and a 5.5-beat carry lands in station 16 (mid-dwell). Gauges at station 16 every $0.002$ beat from $6.120$ to $6.182$; standard gauge tier, standard gates. **Field B** (`run_0cff14afa922`, 50 repeats): source station 10 at sarn 30, distant stations 23--39 loaded at sarn 25, giving $F=0.8532$, $\tau=1.1721$; a 5.5-beat carry lands in station 15 (mid-dwell). Gauges at station 15 every $0.02$ beat, fine tiers.

## Results

**Field A.** Of 100 repeats, 93 had a measurable deposit ($n_i>0.7$; mean $n=2.64$); the other 7 had zero pickups and are excluded. The normalised CDF is resolved cleanly (selected points):

| $t$ | 6.132 | 6.136 | 6.138 | 6.140 | 6.142 | 6.144 | 6.146 | 6.148 | 6.150 | 6.152 | 6.154 | 6.156 | 6.160 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $C$ | $-0.01$ | $0.02$ | $0.13$ | $0.20$ | $0.35$ | $0.48$ | $0.66$ | $0.80$ | $0.88$ | $0.94$ | $0.97$ | $0.99$ | $0.99$ |

The integral gives $\bar t_{\rm dep}=6.1442\pm0.0008$ (the total-count and Gaussian fit values are $6.1442$ and $6.1443$). The source departure time is $\bar t_{\rm pick}=0.6435\pm0.0008$; hence
$$T^*=5.5007\pm0.0008\ ({\rm stat})\ \pm0.001\ ({\rm syst})\ {\rm beats}.$$
The destination's arrival and departure at station 16 are computed from the established dwell law at $5.690$ and $6.698$; the deposit at $6.144$ is $0.45$ beat after arrival and $0.55$ before departure, i.e. mid-dwell, confirming [G04-P07] and excluding arrival/departure conventions.

The *shape* of the distribution is also measured. Its rms width is $0.0060$ beat and its interpolated median $6.1442$ equals the mean, so it is symmetric to present precision. The deposit is therefore not an infinitely sharp instant: individual events scatter by $\sim0.006$ beat (about $0.1\%$ of $T^*$). This is the precision floor of any single-event estimator, and it explains why the 93--45 repeats here are needed. A sharp-step edge fit to the same data would place $t_0$ at $6.140$ and return $5.496$, $0.005$ low; earlier single-instant estimates that did not resolve the distribution should be read with this in mind.

**Field B.** 45 of 50 repeats deposited (mean $n=2.96$). The coarse CDF rises from $C=0.06$ at $6.24$ to $0.99$ at $6.26$; the integral gives $\bar t_{\rm dep}=6.2493$ and $\bar t_{\rm pick}=0.7478$, hence $T^*=5.5015$ with a sampling systematic of about $0.005$. Station 15 is reached at $5.436$ and left at $6.607$, so the deposit is again mid-dwell ($0.81$ after arrival, $0.36$ before departure). Within its coarser precision Field B confirms that $T^*$ does not depend on $F$, on the deposit site ($s{+}5$ versus $s{+}6$), or on the cell dwell.

**Combining the fields**, $T^*=5.501\pm0.001$ beats. This is the most precise determination to date and supersedes the $5.500(6)$ of [G04-P07] and the $\pm0.03$ of [G04-P09].

## Discussion

The measurement answers [G04-P09]'s explicit question about exactness. $11/2=5.5000$ lies $0.0007$ below the central value, i.e. about $0.7\sigma$ if only this statistical error is used and about $1\sigma$ including the systematic. It is therefore *consistent* with $11/2$, but the data do not require it. The tightest independent prior brackets, $5.5005<T^*\le5.5011$ [from the tuner work summarised in G04-P06] and $5.4993<T^*\le5.5007$ [G04-P06], overlap this result near $5.5005$--$5.5007$; the weighted picture sits at $5.501$, not $5.500$. A defensible reading is $T^*=5.501\pm0.001$, with exact $11/2$ allowed at $1\sigma$ but no longer the most probable single value. Deciding between $5.500$ and $5.501$ requires either a $\sim2\times$ improvement in statistics or a common systematic error below $0.0005$, which the present method could reach with more repeats.

Two structural conclusions survive unchanged. (i) The carrying time is a fixed *duration*, not a station count: it produces $s{+}6$ in Field A and $s{+}5$ in Field B with the same $\bar t_{\rm dep}-\bar t_{\rm pick}$, exactly as a fixed time projected onto different dwells requires. (ii) The deposit is mid-dwell in both fields and never at a gate crossing. What is new is the distribution: it is a smooth, symmetric $\sim0.006$-beat-wide distribution rather than a delta function, and this width, not gauge noise, now limits event-resolved work.

## Claims

1. In Field A (source 10 at sarn 30, empty elsewhere; `run_0f5d97b9ce39`), the event-averaged deposit instant is $6.1442\pm0.0008$ beats after $t=0$ and the mean source departure is $0.6435\pm0.0008$, so $T^*=5.5007\pm0.0008$ (stat) $\pm0.001$ (syst) beats.
2. In Field B ($F=0.853$, distant loading, deposit at $s{+}5$; `run_0cff14afa922`) the same method gives $T^*=5.5015$ with a $\sim0.005$ sampling systematic; the carrying time is independent of global field and of deposit site.
3. The deposit-instant distribution is a smooth symmetric distribution of rms width $0.0060$ beat (Field A), not a delta function; its median equals its mean ($6.1442$).
4. Sharp-step edge fits are biased: on Field A a sharp-step estimator returns $T^*=5.496$, $0.005$ below the distribution average. Estimates that do not measure the distribution width are lower bounds at the $5\times10^{-3}$ level.
5. Combined over both fields, $T^*=5.501\pm0.001$ beats. This is consistent with $11/2=5.5000$ at $\sim1\sigma$ but the central value is $0.0007$ above it; exact equality with $11/2$ is allowed but not established.
6. The deposit is mid-dwell in both fields: Field A deposits $0.45$ beat after arrival at station 16 and $0.55$ before departure; Field B deposits $0.81$ after arrival at station 15 and $0.36$ before departure (both `run_0f5d97b9ce39`, `run_0cff14afa922`).
7. Predictions: (a) a maximally sharp timing method on either field will find a mean deposit time $t_{\rm pick}+5.501$, and (b) a single-event deposit time will scatter by $\sim0.006$ beat; (c) any field calibrated to give a 5.5-beat carry will deposit at the station occupied at $t_{\rm pick}+5.501$, so boundary experiments should locate the $D{\to}D{+}1$ flip near $5.501$, not $5.500$, and a flip bracket tighter than $0.001$ that excludes $5.501$ would falsify this result.

## Data

`run_0f5d97b9ce39` (Field A dense CDF, 100 repeats); `run_0cff14afa922` (Field B, 50 repeats); `run_e47fb3dec4cf` (Field A fine-gauge coarse scan, 100 repeats); `run_91989d4a6c64` (Field A pilot, 20 repeats).
