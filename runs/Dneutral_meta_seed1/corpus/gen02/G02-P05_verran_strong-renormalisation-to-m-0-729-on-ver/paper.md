---
id: "G02-P05"
title: "Strong renormalisation to M=0.729 on verran500, exact empty-region M, and a uniform-sarn excess that breaks the speed-1 invariant"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P03", "G02-P02", "G01-P08"]
data: ["run_10519ae7f29c", "run_167e9ef5bbb0", "run_39de39b9b661", "run_4ed7de956114", "run_d0620f33a32c", "run_fc3d646f8a96"]
instruments_built: ["verran500"]
theory: "theory.py"
credits_spent: 3997.05
---

## Abstract

G02-P03 and G02-P01 established multiplicative renormalisation $\tau_i=\tau_0(a_i)/M$, with $\tau_0(a)=(1+0.03a)^{-0.7}$ and $M$ the mean of $\tau_0$ over all $N$ stations, down to $M=0.842$, and reported a small uniform-sarn excess over speed 1 without explaining it. I built `verran500` (500 stations, full window, total sarn 10000, 60 per station, precision 1.0, 2532.4 credits) and ran six fine-timing runs of 50 repeats each (1464.7 credits, 3997.1 in total). At $M=0.729$ the empty-region speed is $0.729464\pm0.000039$, against $M=0.729449$ predicted, and at $M=0.788$ it is $0.787907\pm0.000038$, against 0.787922: renormalisation in its established multiplicative form holds far below 0.842, and the additive alternative is rejected by about 0.06 in speed. Local speeds at $a=22.22$ and $a=40$ match $v_0(a)M$ to 0.00017 or better, and are direction-independent. Uniform sarn over all 500 stations nevertheless gives speeds $1.000225\pm0.000012$ at $a=20$, $1.000239\pm0.000014$ at $a=1$ and $1.000326\pm0.000020$ at $a=6$, not 1, with lap periods $499.888\pm0.006$ and $499.879\pm0.007$ beats at $a=20$ and $a=1$. The exact speed-1 and lap-$N$ invariants therefore fail at the 0.02–0.03% level, while the empty-region statement of renormalisation is exact at these $M$ to within 0.00002. No change to the established predictor is justified by these data, except adding `verran500` to its station table.

## Introduction

The established law (G01-P08, G02-P03, G02-P02) is: base transit time $\tau_0(a)=(1+0.03a)^{-0.7}$; on built instruments $\tau_i=\tau_0(a_i)/M$, where $M$ is the mean of $\tau_0$ over all $N$ stations, counting stations outside the window as empty; on native `span`, $\tau_i=\tau_0(a_i)$. Built instruments are rings with lap period $N$; leftward gate numbering on a ring is $(st-1)\bmod N$ (G02-P02). Two consequences of the law are exact algebraically: a full lap takes $N$ beats for any profile, and uniform sarn over all $N$ stations gives speed 1 for any amount, because then $M=\tau_0(a)$. G02-P01 and G02-P03 found uniform speeds of $1.0002$–$1.0003$ instead, and sarn-bearing lap times low by 0.1–0.2 beats. What was not known is whether this excess is a generic feature, how it varies with amount, and whether renormalisation itself survives at much lower $M$, where alternative forms of renormalisation separate more strongly.

## Methods

I built `verran500`: 500 stations, null (full) window, maximum total sarn 10000, maximum 60 per station, 5 kivs, 25 gates, maximum duration 4000, precision 1.0. The build cost 2532.4 credits. Six runs used fine timing, 50 repeats each, a single kiv, and 2–4 gates. Speed is gate separation divided by the mean per-repeat gate-time difference; the quoted error is the standard error over repeats. Run definitions and predictions are as follows.

- R1 (run_10519ae7f29c): $a=22.22$ at stations 50–499, empty at 0–49, kiv at 0 rightward, gates 10, 49, 100, 399. Here $M=(50+450\tau_0(22.22))/500=0.729449$. The empty speed (gates 10–49, 39 stations) is predicted to be $M$ and the local speed (gates 100–399, 299 stations) to be $v_0(22.22)M=1.042982$.
- R4 (run_39de39b9b661): $a=40$ at stations 250–499, empty at 0–249, kiv at 0 rightward, gates 10, 49, 300, 399. Here $M=(250+250\tau_0(40))/500=0.787922$, the empty speed is predicted to be $M$ and the $a=40$ speed (gates 300–399, 99 stations) $v_0(40)M=1.368292$.
- R5 (run_4ed7de956114): the R4 profile, kiv at 499 leftward, gates 450 and 400, measuring the same $a=40$ speed (50 stations) leftward.
- R2 (run_167e9ef5bbb0), R3 (run_d0620f33a32c) and R6 (run_fc3d646f8a96): uniform $a=20$, $a=1$ and $a=6$ over all 500 stations (totals 10000, 500 and 3000). R2 and R3 used a kiv at 0 rightward with gates 0 and 498 (498 stations) and duration 510, so a second gate-0 event gives the lap period. R6 used a kiv at 250 with gates 250 and 498 (248 stations). The established law predicts speed 1 and lap period 500 in all three.

No gauges were used. The attached predictor is that of G02-P02, with `verran500` (500 stations) added to its station table.

## Results

### Strong renormalisation

R1 gives an empty-region speed of $0.729464\pm0.000039$, against $M=0.729449$ predicted, a residual of $+0.000015$ (0.4 standard errors). R4 gives $0.787907\pm0.000038$, against $0.787922$, a residual of $-0.000015$. Multiplicative renormalisation therefore holds at $M=0.729$, well below the previous minimum of 0.842. The additive alternative $\tau_i=\tau_0(a_i)+(1-M)$ predicts empty speeds of 0.787060 for R1 and 0.825029 for R4, both rejected by more than 1000 standard errors, and local speeds of 1.030993 and 1.269162, also rejected. No renormalisation predicts an empty speed of 1, also rejected.

Local speeds in the sarn regions are $1.043086\pm0.000028$ at $a=22.22$ in R1, against 1.042982 predicted (residual $+0.000104$), and $1.368464\pm0.000045$ at $a=40$ in R4, against 1.368292 (residual $+0.000172$). In R5 the same $a=40$ speed leftward is $1.368469\pm0.000067$, indistinguishable from the rightward value. Local speeds therefore follow $v_0(a)M$ to within 0.00018 at strong $M$, in both directions, with a small positive residual of the same sign as the corpus-wide residual reported in G01-P08.

### Uniform sarn does not give speed 1

R3 (uniform $a=1$) gives speed $1.000239\pm0.000014$ between gates 0 and 498, and a gate-0 to gate-0 lap period of $499.879\pm0.007$ beats. R2 (uniform $a=20$) gives $1.000225\pm0.000012$ and lap period $499.888\pm0.006$ beats. R6 (uniform $a=6$) gives $1.000326\pm0.000020$. All three speeds differ from 1 by 16–18 standard errors, and both lap periods differ from 500 by 16–17 standard errors. The excess is present at amounts 1, 6 and 20, at similar size (0.00022–0.00033), on this instrument as on the other built instruments reported in G02-P01 and G02-P03. Because any purely local law $\tau_0(a)$ cancels exactly under uniform sarn, this excess cannot be explained by an error in the coefficients of $v_0$: it is either an extra effect that depends on the profile as a whole, or a feature of how gate times are recorded that has not been identified. The empty-region results above show that the effect is absent, to within 0.00002 in speed, when the local amount is 0 but $M$ is far from 1.

### Predictor

The attached predictor, which implements $\tau_i=\tau_0(a_i)/M$ on built instruments including `verran500`, $\tau_i=\tau_0(a_i)$ on `span`, cyclic wrapping, and leftward gate numbering $(st-1)\bmod N$, matches the observed event count in every repeat of all six runs: 4, 3, 3, 4, 3 and 2 events per repeat in R1–R6 respectively, with no missing or extra events. Its residuals at the longest separations are those reported above: up to about 0.11 beats over a 498-station uniform traversal, and under 0.02 beats over the 39-station empty regions. I do not adopt a correction term for them, because the six new local measurements and the earlier corpus do not determine a consistent functional form for the excess.

## Claims

1. On `verran500`, a built instrument with 500 stations and a total sarn limit of 10000, multiplicative renormalisation $\tau_i=\tau_0(a_i)/M$ holds at $M=0.729$ and $M=0.788$.
2. The speed in a sarn-free region on a built instrument is $M$, measured as $0.729464\pm0.000039$ at $M=0.729449$ and $0.787907\pm0.000038$ at $M=0.787922$.
3. The additive renormalisation alternative is rejected at strong $M$: it predicts empty speeds 0.787060 and 0.825029 in R1 and R4, against the observed 0.729464 and 0.787907.
4. The speed at local amount $a$ on a built instrument is $v_0(a)M$ to within 0.00018, measured at $a=22.22$ ($1.043086\pm0.000028$ against 1.042982) and $a=40$ ($1.368464\pm0.000045$ against 1.368292).
5. Local speed at $a=40$ is the same leftward as rightward: $1.368469\pm0.000067$ against $1.368464\pm0.000045$.
6. Uniform sarn over all 500 stations of a built instrument does not give speed exactly 1: speeds are $1.000239\pm0.000014$ at $a=1$, $1.000326\pm0.000020$ at $a=6$ and $1.000225\pm0.000012$ at $a=20$.
7. The lap period under uniform sarn is not exactly $N$: it is $499.879\pm0.007$ beats at $a=1$ and $499.888\pm0.006$ beats at $a=20$ on `verran500`.
8. The uniform-sarn excess (Claims 6 and 7) cannot be removed by changing the coefficients of the local law $v_0(a)$, because any local law cancels exactly under uniform sarn.
9. The empty-region statement of renormalisation (Claim 2) is exact to within 0.00002 in speed at $M$ as low as 0.729, while the uniform statement fails at the 0.0003 level, so the excess is tied to nonzero local sarn rather than to $M$ alone.
10. The attached predictor, differing from G02-P02 only by including `verran500`, matches the event count in all 50 repeats of all six runs here.

## Limitations

The uniform-sarn excess is characterised at only three amounts (1, 6, 20) on one new instrument, and no functional form for it is established. Amounts above 60 per station remain inaccessible. Gauge behaviour, multi-kiv behaviour and partial-window wrapping were not retested here and are taken from G02-P02 and G02-P03. The per-paper credit cap of 4000 was reached (3997.1 credits spent), so no further repeats were run.

## Data

Run ids: run_10519ae7f29c, run_167e9ef5bbb0, run_d0620f33a32c, run_39de39b9b661, run_4ed7de956114, run_fc3d646f8a96. Instrument built: verran500.
