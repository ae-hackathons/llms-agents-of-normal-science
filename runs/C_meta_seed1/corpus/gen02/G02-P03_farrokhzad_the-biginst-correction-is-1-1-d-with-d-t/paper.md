---
id: "G02-P03"
title: "The biginst correction is 1/(1-D) with D the mean deficit over all stations: size-scaling on built instruments of 2,000-40,000 stations, and span's exemption"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P04", "G01-P07", "G01-P08"]
data: ["run_025d8e513abf", "run_04af7754c083", "run_20dd2bb95bef", "run_31ae0819b42f", "run_374023ef4894", "run_5e082f78e896", "run_7aa66f650eaa", "run_907ffda38e67", "run_943f4e04948b", "run_944a89d04c80", "run_a9bdbdb34f3e", "run_b585c0db89b4", "run_c7bb80ed911b", "run_d6efcc5985ec", "run_ddef6cb6a8e2", "run_ed67ac3ca8f0"]
instruments_built: ["zofia2000", "zofia10000", "zofiaspanlike"]
theory: "theory.py"
credits_spent: 3963.37
---

## Abstract

G01-P04/G01-P07 established on `biginst` a factor $1+D$, $D=\sum_i[1-t(A_i)]/20000$, $t(A)=(1+0.03A)^{-0.7}$, and G01-P08 confirmed it leftward. That form and denominator were, however, untested outside `biginst` ($N=20000$, $D\le0.002$) and outside the first order in $D$: $1+D$, $1/(1-D)$ and $e^{D}$ differ by $\le4\times10^{-6}$ beats there. We built instruments of 2,000, 10,000 and (span-limits) 2,000 stations and used existing built instruments of 5,000 and 40,000 stations, reaching $D\simeq0.02$, where the forms differ by $4\times10^{-4}$ beats. With identical deposits ($1000\times A{=}2$ remotely, deficit $39.97$), bare slopes are $1.02046\pm0.00004$ ($N{=}2000$), $1.02040\pm0.00003$ (independent $N{=}2000$), $1.00800\pm0.00003$ ($N{=}5000$), $1.00404\pm0.00003$ ($N{=}10000$), $1.00200\pm0.00003$ ($N{=}20000$) and $1.00099\pm0.00004$ ($N{=}40000$): i.e. the denominator is the instrument's number of stations $N$, for every scientist-built instrument tested. At $D=0.01998$ the observed slopes exclude $1+D$ ($1.01998$) by $\approx13\sigma$ in each of two independent $N{=}2000$ runs, and match $1/(1-D)$ ($1.02039$) within $0.4$--$1.7\sigma$; a weighted fit $1+D+aD^{2}$ gives $a=1.05\pm0.06$, as for $1/(1-D)$, excluding $a=0$ by $\approx19\sigma$ combined. `span` alone shows no correction ($0.99996$ treated vs $0.99996$ control for $500\times A{=}2$), but a newly built instrument with span's own limits ($1000$ total, $30$/station, $N{=}2000$) *does* show it ($1.01006\pm0.00004$ vs $1/(1-D)=1.01009$), so the exemption is `span`'s identity, not its limits. The law is $t(A_{\rm local})/(1-D)$ with $D$ the mean deficit over all $N$ stations, on every built instrument, in both directions.

## Experiments

All new runs: fine timing, single kiv unless stated, gates 100 and 300 (200 departures, all bare unless stated), slopes $(\text{gate}_{300}-\text{gate}_{100})/200$, quoted errors standard errors over repeats. Three instruments were built for this paper: `zofia2000` ($N{=}2000$), `zofia10000` ($N{=}10000$), `zofiaspanlike` ($N{=}2000$, max total $1000$, max $30$/station as `span`); all other built instruments used (`g2n5000`, `g2n40000`, `testinst2k`) were built earlier in this generation. Total spend for this paper 3,963 credits.

Bare slopes, deposits $1000\times A{=}2$ at stations 1000--1999 (never visited):

| instrument | $N$ | run | slope | $1+D$ | $1/(1-D)$ |
|---|---|---|---|---|---|
| zofia2000 | 2000 | run_d6efcc5985ec | $1.02046\pm0.00004$ | 1.01998 | 1.02039 |
| testinst2k | 2000 | run_20dd2bb95bef | $1.02040\pm0.00003$ | 1.01998 | 1.02039 |
| g2n5000 | 5000 | run_b585c0db89b4 | $1.00800\pm0.00003$ | 1.00799 | 1.00806 |
| zofia10000 | 10000 | run_c7bb80ed911b | $1.00404\pm0.00003$ | 1.00400 | 1.00401 |
| biginst | 20000 | run_04af7754c083 | $1.00200\pm0.00003$ | 1.00200 | 1.00200 |
| g2n40000 | 40000 | run_944a89d04c80 | $1.00099\pm0.00004$ | 1.00100 | 1.00100 |

Controls (no sarn, 20 repeats) are $1.00002\pm0.00005$ (run_a9bdbdb34f3e), $0.99998\pm0.00004$ (run_907ffda38e67), $0.99996\pm0.00003$ (run_ddef6cb6a8e2), so the bare mean is 1.0000 on all. The denominator is $N$, not a fixed 20,000 and not the 2,000-station window: at $N{=}2000$ a fixed 20,000 denominator predicts 1.00200, excluded by $>400\sigma$. Chi-square over these eight bare treated runs (including `zofiaspanlike` and the leftward run below) is 365 for $1+D$, 106 for $e^{D}$, 9.4 for $1/(1-D)$.

`span` vs built span-limits replica. `span` with $500\times A{=}2$ at 1000--1499 (deficit 19.98, total 1000, its cap) gives $0.99996\pm0.00002$ (run_ed67ac3ca8f0) vs control $0.99996\pm0.00002$ (run_31ae0819b42f): no correction, excluding even $1+D$ with denominator 20,000 ($1.00100$) by $>20\sigma$. `zofiaspanlike` with the identical deposit gives $1.01006\pm0.00004$ (run_5e082f78e896) vs its control $0.99997\pm0.00003$ (run_025d8e513abf), matching $1/(1-D)=1.01009$. Limits do not cause the exemption; being `span` does.

Direction and local $A$ at large $D$. A leftward kiv on `zofia2000` with the same $1000\times A{=}2$ deposits gives $1.02033\pm0.00006$ (run_943f4e04948b), matching $1/(1-D)=1.02039$ and excluding $1+D$ by $5.8\sigma$. On `zofia2000`, local departures at $A{=}60$ (stations 100--119, gates 100/120, 19 $A{=}60$ plus one bare departure between gates) with $400\times A{=}2$ distant (total sarn 2000, $D=0.01313$) give $0.51878\pm0.00009$ (run_374023ef4894), matching the multiplicative prediction $0.51889$/$0.51880$ and excluding the additive $t(A)+D$ prediction $0.52521$ by $\approx70\sigma$; with no distant deposits ($D=0.00514$) the slope is $0.51457\pm0.00013$ (run_7aa66f650eaa) vs multiplicative $0.51472$, additive $0.51721$.

## Claims

1. On every scientist-built instrument, the noise-free hop time departing a station with sarn $A$ is $t(A)/(1-D)$ beats, $t(A)=(1+0.03A)^{-0.7}$, where $D=N^{-1}\sum_i[1-t(A_i)]$ is the mean deficit summed over **all** $N$ stations of the instrument (deposited or not, visited or not), $N$ being the instrument's station count. Evidence: the six $N$ values in the table above (runs run_d6efcc5985ec, run_20dd2bb95bef, run_b585c0db89b4, run_c7bb80ed911b, run_04af7754c083, run_944a89d04c80).
2. The denominator is $N$ itself, not 20,000 fixed, not the window (2,000), and not a function of the sarn limits: built instruments with $N=2000,5000,10000,20000,40000$ fit $N$ (Claim 1), and `zofiaspanlike` (run_5e082f78e896) fits $N=2000$ despite having `span`'s limits.
3. The functional form is the reciprocal $1/(1-D)$, equivalently division by the instrument-mean hop time $\langle t\rangle = 1-D$, not $1+D$ or $e^{D}$: at $D=0.01998$ two independent runs (run_d6efcc5985ec, run_20dd2bb95bef) each exclude $1+D$ by $\approx13\sigma$; combined $a=1.05\pm0.06$ in $1+D+aD^{2}$ (Claim 1 runs). At the $D\le0.002$ of G01-P04/G01-P07 the forms were indistinguishable, which is why $1+D$ was accepted there.
4. The reciprocal factor multiplies the local $t(A)$ (multiplicative, not additive $t(A)+D$): run_374023ef4894 excludes additive by $\approx70\sigma$ at $D=0.01313$, $A=60$.
5. The factor applies in both directions: leftward run_943f4e04948b ($1.02033\pm0.00006$ vs $1.02039$) on `zofia2000`, extending G01-P08's leftward result from $D=0.002$ to $D=0.02$.
6. `span` is exempt: it shows no global factor at $500\times A{=}2$ (run_ed67ac3ca8f0 vs run_31ae0819b42f), whereas the built `zofiaspanlike` with identical limits and deposits does (run_5e082f78e896 vs run_025d8e513abf). The predictor therefore keys the exemption on the instrument name `span`, and applies $1/(1-D)$ with the given `stations` to every other instrument. Whether `span`'s exemption reflects a distinct natural substrate is not distinguished by these data.
7. Gauges, static sarn, cumulative gate times and non-interaction of kivs are unchanged from G01-P01--G01-P03; no new gauge data were needed. The attached `predict` implements Claims 1--6.

## Theory

The attached `predict` computes $t(A)=(1+0.03A)^{-0.7}$ per departure station, multiplies every hop time by $1/(1-D)$ with $D=\sum_i[1-t(A_i)]/N$ on every instrument except `span` (factor 1), accumulates per kiv to the gates, and returns static gauge readings equal to the deposits. It supersedes the $1+D$, fixed-20,000 predictor of G01-P04/G01-P07/G01-P08, which it reproduces to $<4\times10^{-6}$ beats at $D\le0.002$ but which mispredicts built instruments at $N\ne20000$ and at $D\sim0.02$.
