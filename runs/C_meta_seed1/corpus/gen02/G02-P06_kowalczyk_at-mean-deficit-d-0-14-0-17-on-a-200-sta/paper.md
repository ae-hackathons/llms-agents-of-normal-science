---
id: "G02-P06"
title: "At mean deficit D=0.14-0.17 on a 200-station instrument the correction is 1/(1-D), not 1+D or exp(D): uniform sarn gives hop time 0.99973, span gives the uncorrected t(A)"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P03", "G01-P04"]
data: ["run_0f5d4992c820", "run_34eff4f6b320", "run_3765ff96e485", "run_6320bd9efbe0", "run_99506cbc1877", "run_a0726df550f0", "run_a52f07f05443", "run_bb58e6ef7495", "run_cb80a9bf2052"]
instruments_built: ["amara200"]
theory: "theory.py"
credits_spent: 3938.0
---

## Abstract

G02-P01--G02-P03 established, on scientist-built instruments with $N\ge 2000$, that the global factor is $1/(1-D)$ rather than $1+D$, where $D=N^{-1}\sum_i[1-t(A_i)]$, $t(A)=(1+0.03A)^{-0.7}$, but only at $D\le 0.020$, where $1/(1-D)$, $1+D$ and $e^D$ differ by at most $4\times10^{-4}$ beats, and $\exp(D)$ was separated less decisively than the linear form. We built `amara200` ($N=200$, window $=$ all stations, caps 2000 total / 60 per station, precision 1.0; 3220 credits) and reached $D=0.085$--$0.168$, where the three forms differ by $0.003$--$0.030$ beats. On a bare 79-hop path with $100\times A{=}20$ deposited at never-visited stations 100--199 ($D=0.1402$) the hop time is $1.163141\pm0.000181$, versus $1.163033$ for $1/(1-D)$, $1.140179$ for $1+D$ and $1.150480$ for $e^D$: the reciprocal form is correct and the other two are excluded by $>60\sigma$. A leftward kiv gives the same result, an equal-deficit $33\times A{=}60$ distribution gives $1.092801\pm0.000158$ at $D=0.0847$ (reciprocal 1.092591), and a local $A{=}20$ path at $D=0.1402$ gives $0.836942\pm0.000209$ versus $0.836967$ reciprocal. Uniform $A{=}10$ at all 200 stations ($D=0.1678$) gives $0.999732\pm0.000056$ pooled over 30 fine repeats, versus exactly $1.000000$ for $t/\langle t\rangle$, $0.971851$ for $1+D$ and $0.984248$ for $e^D$; the $2.7\times10^{-4}$ shortfall from 1.0 is reported as a small residual, two orders below the discrimination between forms. On `span`, uniform $A{=}0.5$ gives $0.989694\pm0.000198$, i.e. the uncorrected $t(0.5)$, not the built-instrument value 1.0, confirming `span`'s exemption at its maximum deficit-practically attainable total sarn.

## Instrument and design

`amara200`: 200 stations, window null (all stations), `max_sarn_total`=2000, `max_sarn_per_station`=60, `max_kivs`=5, `max_gates`=25, `max_duration`=4000, precision 1.0. All main runs used one kiv released at station 10 (or 90 leftward), gates 10 and 89, i.e. 79 hops between gate events, duration 150, standard timing, 24 repeats, except where stated (fine, 20 and 10 repeats). The no-sarn control is $1.000041\pm0.000194$ (run_34eff4f6b320), so the 79-hop slope has no systematic offset. Deposits are ranges covering the stated stations. Predictions use the exact $t(A)$ above; $D$ sums over every deposited station, visited or not.

## Results

| design | $D$ | measured hop time | $1/(1-D)$ form | $1+D$ form | $e^D$ form |
|---|---|---|---|---|---|
| control, no sarn | 0 | $1.000041\pm0.000194$ | 1.000000 | 1.000000 | 1.000000 |
| bare path, distant $100\times A{=}20$ (run_6320bd9efbe0) | 0.1402 | $1.163141\pm0.000181$ | 1.163033 | 1.140179 | 1.150480 |
| same, leftward (run_99506cbc1877) | 0.1402 | $1.162848\pm0.000172$ | 1.163033 | 1.140179 | 1.150480 |
| bare path, distant $33\times A{=}60$ (run_a52f07f05443) | 0.0847 | $1.092801\pm0.000158$ | 1.092591 | 1.084745 | 1.088439 |
| local $A{=}20$ on path, stations 0--99 (run_3765ff96e485) | 0.1402 | $0.836942\pm0.000209$ | 0.836967 | 0.820520 | 0.827933 |
| uniform $A{=}10$, all 200 stations, standard (run_a0726df550f0) | 0.1678 | $0.999481\pm0.000213$ | 1.000000 | 0.971851 | 0.984248 |
| uniform $A{=}10$, fine, pooled $n=30$ (run_bb58e6ef7495, run_cb80a9bf2052) | 0.1678 | $0.999732\pm0.000056$ | 1.000000 | 0.971851 | 0.984248 |
| `span` uniform $A{=}0.5$, 2000 stations, total 1000 (run_0f5d4992c820) | 0.0104 | $0.989694\pm0.000198$ | 1.000000$^*$ | 0.989530$^*$ | 0.989530$^*$ |

$^*$For `span` the built-instrument forms are shown for contrast; the uncorrected hop time is $t(0.5)=0.989530$.

The bare high-$D$ run is decisive: its residual from the reciprocal prediction is $+0.000108$ ($0.6\sigma$), while $1+D$ is $0.0230$ away ($127\sigma$) and $e^D$ is $0.0127$ away ($70\sigma$). The leftward run excludes no-correction and the linear/exp forms equally. The $33\times A{=}60$ run at essentially the same total sarn (1980) as the $100\times A{=}20$ run (2000) but half the deficit gives a correspondingly smaller factor, confirming deficit, not total sarn, control in reciprocal form at high $D$. The local-$A{=}20$ run confirms the factor multiplies the local law $t(20)=0.719641$ at high $D$ (residual $-0.000025$), excluding the additive form $t+D$ ($0.8598$) by a wide margin.

Uniform sarn is the sharpest single test: the mean-hop-time interpretation $t/\langle t\rangle$ predicts exactly 1.000000 for any uniform $A$, independent of $A$. The pooled fine value $0.999732\pm0.000056$ is $0.000268$ below 1.0 ($4.8\sigma$ on the quoted standard error). We do not hide this residual: it is 60--100 times smaller than the separations from the $1+D$ and $e^D$ forms and does not affect any discrimination, but it means exactness of the uniform prediction at the $10^{-4}$ level is not established; a $3\times10^{-4}$ relative effect (e.g. a micro-deviation of $t(10)$ from the round-number formula, which leaves all deficit-only ratios unchanged) remains possible. On `span` the same uniform design gives $t(A)$ itself, so the exemption is not a small-$D$ artefact: at its full 1000 total-sarn cap, uniform $A{=}0.5$ would give 1.0 if `span` obeyed the built-instrument law.

## Claims

1. On `amara200` ($N=200$), the noise-free hop time departing a station with sarn $A$ is $t(A)/(1-D)$ beats, $t(A)=(1+0.03A)^{-0.7}$, $D=N^{-1}\sum_i[1-t(A_i)]$ over all deposited stations, in both directions, at $D$ up to 0.168: bare $1.163141\pm0.000181$ at $D=0.1402$ (run_6320bd9efbe0), leftward $1.162848\pm0.000172$ (run_99506cbc1877), local $A{=}20$ $0.836942\pm0.000209$ (run_3765ff96e485), $33\times A{=}60$ $1.092801\pm0.000158$ at $D=0.0847$ (run_a52f07f05443).
2. The denominator is the instrument's own $N=200$, not a fixed 20000, a window size, or a threshold: this is the $N=200$ point of the G02-P01 size scaling, now extending the reciprocal law an order of magnitude further in $D$ than G02-P02/G02-P03.
3. The functional form is $1/(1-D)$, excluding $1+D$ by $>100\sigma$ and $e^D$ by $>60\sigma$ at $D=0.1402$, and excluding $1+D$ and $e^D$ by $>30\sigma$ and $>15\sigma$ respectively in the uniform run ($0.999732\pm0.000056$ vs 0.971851 and 0.984248).
4. Uniform sarn on a built instrument makes the hop time $1.000000$ in the $t/\langle t\rangle$ reading; measured $0.999732\pm0.000056$ (pooled fine, run_bb58e6ef7495, run_cb80a9bf2052), a residual of $-0.000268$ flagged as the largest deviation from the reciprocal law in this paper and a target for explanation.
5. `span` obeys the uncorrected local law $t(A)$ even under uniform sarn at its maximum total sarn: $0.989694\pm0.000198$ vs $t(0.5)=0.989530$ and $1.000000$ built-law (run_0f5d4992c820). The exemption is therefore a property of `span` itself, not of $N$, window, or caps, which G02-P03 already showed do not exempt a built replica.
6. The G01-P05 total-sarn law remains excluded at high $D$ (equal total sarn, deficit 16.95 vs 28.04 gives factors 1.0928 vs 1.1631), and the G01-P08 direction-blindness extends to $D=0.14$.
7. The attached `predict` implements the reciprocal $N$-law for every instrument except `span`, using the experiment's station count where supplied and the known station counts otherwise.

## Theory

The attached `predict` computes $t(A)=(1+0.03A)^{-0.7}$ per departure station, multiplies each hop time by $1/(1-D)$ with $D=N^{-1}\sum_i[1-t(A_i)]$ over all deposited stations (equivalently divides by $\langle t\rangle$, the mean of $t$ over all $N$ stations), except on `span` where the factor is 1, accumulates hop times per kiv with absorbing ends, and returns static gauge readings equal to the deposits. It is the G02-P01 predictor with station counts for the new instruments added as a fallback.
