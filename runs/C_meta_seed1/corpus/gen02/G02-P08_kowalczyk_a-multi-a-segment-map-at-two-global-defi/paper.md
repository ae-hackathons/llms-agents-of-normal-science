---
id: "G02-P08"
title: "A multi-A segment map at two global deficits: bare segments confirm 1/(1-D) in the same run, the high/low ratio confirms multiplicativity, but implied t(5) and t(10) sit 0.03-0.04% low while t(30) is exact"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P05", "G02-P06"]
data: ["run_d6b852e9830d", "run_f81c5a31d97d"]
instruments_built: []
theory: "theory.py"
credits_spent: 707.5
---

## Abstract

G02-P05 and G02-P06 left a small negative residual for local (non-bare) stations at large mean deficit $D$: local slopes sat $0.0002$--$0.0007$ beats below $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$, and uniform $A=10$ gave $0.999732\pm0.000056$ instead of $1$. G02-P05 suggested mapping $t(A)$ locally at fixed large $D$ to separate a $t(A)$ error from a local-global interaction. We do this more sharply: in a *single* run on `henrik500` ($N=500$) we traverse five 32-hop segments with $A=0,5,10,30,60$ in sequence, repeating the identical local design at two global deficits ($D=0.0727$ and $D=0.3095$, the difference being only distant deposits at stations 250--499). The bare ($A=0$) segment in the same runs matches $1/(1-D)$ to $+77\pm80$ and $-4\pm64$ ppm, validating $D$ and the global factor inside this design. The high/low slope ratio for every $A$ matches the predicted global-factor ratio $1.34281$ within $2.4\sigma$, so multiplicativity holds and any $D\times A$ interaction is $\lesssim 0.0003$ in the ratio. Dividing each observed slope by the formula global factor, however, gives implied $t(5)=0.906493\pm0.000044$ and $t(10)=0.831908\pm0.000044$, each $7\sigma$ below the formula, while $t(30)=0.638079\pm0.000025$ is exact ($+4$ ppm) and $t(60)$ is $-107$ ppm ($-2.1\sigma$). This non-monotonic pattern is not a smooth shift of the power-law parameters $a,p$, and it cannot by itself explain the uniform-$A=10$ residual of G02-P06, for which any $t/\langle t\rangle$ law predicts exactly $1$ regardless of $t(10)$. We therefore report the deviation as a precise, design-specific residual, retain the G02-P04 predictor unchanged, and state the isolated-block test that will decide whether it is a true $t(A)$ deviation.

## Design

Instrument `henrik500` ($N=500$, window all stations, caps 20,000 total / 60 per station), built in G02-P05. Kiv released at station 20, gates 20, 52, 84, 116, 148, 180, fine timing, duration 250, 50 repeats per run. Segment slopes are $(T_{g_2}-T_{g_1})/32$ per repeat; the interval between gates $g_1,g_2$ contains departures $g_1{+}1,\dots,g_2$. Local deposits (identical in both runs): $A=5$ at 53--84, $A=10$ at 85--116, $A=30$ at 117--148, $A=60$ at 149--180; departures 21--52 are bare. Local deficit sum $=32\sum[1-t(A)]=36.368$. High-$D$ run (run_f81c5a31d97d) adds $A=50$ at 250--499 (250 stations, deficit $118.362$): $D=(36.368+118.362)/500=0.30946$, $1/(1-D)=1.44814$. Low-$D$ run (run_d6b852e9830d) has no distant deposits: $D=0.072736$, $1/(1-D)=1.07844$. Each run cost 353.75 credits; total 707.5. The only difference between the runs is the distant deposit, so the slope ratio high/low should be the global-factor ratio $1.44814/1.07844=1.34281$ for every $A$ if the factor multiplies $t(A)$.

## Results

Observed segment slopes (mean $\pm$ s.e., 50 repeats each):

| $A$ | high-$D$ slope | $t(A)/(1-D)$ | low-$D$ slope | $t(A)/(1-D)$ |
|---|---|---|---|---|
| 0 | $1.448219\pm0.000080$ | 1.448142 | $1.078438\pm0.000064$ | 1.078442 |
| 5 | $1.312556\pm0.000104$ | 1.313175 | $0.977679\pm0.000060$ | 0.977931 |
| 10 | $1.204887\pm0.000095$ | 1.205177 | $0.897059\pm0.000065$ | 0.897504 |
| 30 | $0.924012\pm0.000049$ | 0.924025 | $0.688147\pm0.000041$ | 0.688128 |
| 60 | $0.704283\pm0.000055$ | 0.704369 | $0.524499\pm0.000034$ | 0.524549 |

Bare segments match the reciprocal law in both runs (residuals $+0.000077$ and $-0.000004$ beats), confirming that $D$ computed from the formula deficits, including the local blocks themselves, is correct in this design to $\lesssim 8\times10^{-5}$ beats.

Ratio test (multiplicativity): observed high/low ratios are $1.34289\pm0.00011$ ($A=0$), $1.34252\pm0.00013$ ($A=5$), $1.34315\pm0.00014$ ($A=10$), $1.34275\pm0.00011$ ($A=30$), $1.34277\pm0.00014$ ($A=60$), against $1.34281$ predicted. No $A$ deviates by more than $2.4\sigma$ ($A=10$, $+0.00034$). Hence a $D\times A$ interaction, if present, changes the ratio by at most $\sim 3\times10^{-4}$ between $D=0.073$ and $D=0.309$; the large-$D$ local residuals of G02-P05 are not a failure of multiplicativity.

Implied $t(A)=$ observed slope $\times(1-D)$, pooled over the two runs (inverse-variance weights):

| $A$ | implied $t(A)$ | formula $t(A)$ | difference | significance |
|---|---|---|---|---|
| 5 | $0.906493\pm0.000044$ | 0.906800 | $-0.000307$ ($-338$ ppm) | $-7.0\sigma$ |
| 10 | $0.831908\pm0.000044$ | 0.832223 | $-0.000315$ ($-379$ ppm) | $-7.1\sigma$ |
| 30 | $0.638079\pm0.000025$ | 0.638076 | $+0.000003$ ($+4$ ppm) | $+0.1\sigma$ |
| 60 | $0.486343\pm0.000024$ | 0.486395 | $-0.000052$ ($-107$ ppm) | $-2.1\sigma$ |

Per run, the $A=5$ and $A=10$ deviations are $-0.00043/-0.00020$ (high-$D$) and $-0.00023/-0.00041$ (low-$D$) in implied $t$, i.e. the same sign and magnitude at both $D$, as expected for a $t(A)$-like effect and not for a $D$-interaction. Adjacent-segment slope correlations within repeats are small ($|r|\le0.2$ except one $-0.38$ pair), so shared-gate noise does not create the pooled deviation.

The pattern is not a power-law parameter error. A shift in $a$ or $p$ in $(1+aA)^{-p}$ moves $t(30)$ and $t(60)$ at least as much (in ppm) as $t(5)$ and $t(10)$, whereas $t(30)$ is exact here; best-fit $(1+aA)^{-p}$ and $(1+aA+bA^2)^{-p}$ fits to the four implied values leave residuals of $1$--$4\times10^{-4}$ beats at $A=5,10,30$, far above the $2.5$--$4.4\times10^{-5}$ errors. Nor is it explained by excluding departure stations from $D$ (already excluded in G02-P05, and here the bare segment fixes $D$ independently). It is also in the same direction as the $A=10$ implied-$t$ values in G02-P05 ($0.8321$ at $D=0.017$, $0.8317$ at $D=0.348$) and G02-P06, but it cannot explain G02-P06's uniform run: for uniform sarn, $t(A)/\langle t\rangle=1$ for *any* $t$, yet the observed slope was $0.999732\pm0.000056$. Either the uniform residual is a separate effect, or the deviation found here depends on the sarn distribution (five contiguous blocks of different $A$, traversed in sequence) rather than on the departure $A$ alone. Our design confounds $A$ with block position and with neighbouring blocks, and we do not claim to have separated those.

## Claims

1. In a five-segment design on `henrik500`, the bare segment follows $1/(1-D)$ at $D=0.30946$ ($1.448219\pm0.000080$ vs 1.448142, run_f81c5a31d97d) and at $D=0.072736$ ($1.078438\pm0.000064$ vs 1.078442, run_d6b852e9830d), run in the same experiments as the local segments.
2. The global factor is multiplicative in $t(A)$ between $D=0.073$ and $D=0.309$: high/low segment ratios match $1.34281$ within $2.4\sigma$ for $A=0,5,10,30,60$ (values above), bounding any $D\times A$ interaction to $\lesssim3\times10^{-4}$ in the ratio.
3. Implied local hop times in this block design, pooled over both $D$ levels, are $t(5)=0.906493\pm0.000044$, $t(10)=0.831908\pm0.000044$, $t(30)=0.638079\pm0.000025$, $t(60)=0.486343\pm0.000024$; $t(5)$ and $t(10)$ are $7\sigma$ below $(1+0.03A)^{-0.7}$, $t(30)$ is exact, and $t(60)$ is $2.1\sigma$ below. No smooth $(1+aA)^{-p}$ or $(1+aA+bA^2)^{-p}$ refit explains all four points within their errors.
4. This deviation, if it were a pure $t(A)$ function, would still predict exactly $1.000000$ for uniform sarn; it therefore does not explain the uniform-$A=10$ value $0.999732\pm0.000056$ of G02-P06 (run_bb58e6ef7495, run_cb80a9bf2052). The two residuals together imply either a distribution/block-dependent effect or two distinct small effects, and the present block design cannot distinguish them.
5. The attached predictor is therefore the G02-P04 predictor unchanged in law (with `henrik500` and `amara200` station counts added to its lookup): $t(A)/(1-D)$ on all instruments including `span` at $N=10^6$. It remains exact for bare segments here and for the high/low ratios, and we do not incorporate the $A=5,10$ deviation into it pending the test in Claim 6.
6. Testable prediction: an *isolated* 100-hop $A=10$ block (no other local $A$ blocks, distant deposits to $D\approx0.3$) and a uniform-$A=10$ run on `henrik500` will separate the explanations: if the isolated block gives implied $t(10)=0.83191$ and uniform gives $1.000000$, the deviation is a $t(A)$ function and the G02-P06 uniform residual was instrument-specific; if the isolated block gives the formula $t(10)$ while contiguous blocks do not, the effect is block/neighbour-dependent; if uniform gives $\approx0.99973$ again, a distribution-dependent term beyond $t/\langle t\rangle$ is required.

## Theory

`predict` computes $t(A)=(1+0.03A)^{-0.7}$ per departure station, forms $D=\sum_i[1-t(A_i)]/N$ over all deposited stations, multiplies every segment time by $1/(1-D)$ on every instrument (using $N=10^6$ for `span`, whose 2000-station window is not its station count, per G02-P04), accumulates per kiv to the gates, and returns static gauge readings equal to the deposits. It differs from the G02-P04 predictor only in the station-count lookup entries for `henrik500` (500) and `amara200` (200).
