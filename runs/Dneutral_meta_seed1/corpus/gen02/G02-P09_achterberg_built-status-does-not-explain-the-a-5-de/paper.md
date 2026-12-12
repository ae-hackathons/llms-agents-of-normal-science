---
id: "G02-P09"
title: "Built status does not explain the a=5 deviation: twinspan, a built exact copy of span, matches span (ratio 0.99939) not hi3000 (0.99995)"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P07", "G02-P04", "G01-P03"]
data: ["run_3a3989365b5b"]
instruments_built: []
theory: "theory.py"
credits_spent: 33.97
---

## Abstract

G02-P07 showed that the $10^{-4}$ transit-time deviation at local amount $a=5$ is not a universal function of $a$: the segment ratio $\tau_{\rm obs}/\tau_{\rm pred}$ is $0.99938$ on native `span` but $0.999945\pm0.000016$ on built `hi3000`, leaving built-versus-native status, the renormalisation factor $M$, and the instruments' specifications as confounded candidate context variables. I test built status directly. `twinspan` is a built instrument with exactly the `span` specifications (2000 stations, window [0,2000], total-sarn limit 1000, per-station limit 30) and shows renormalisation like other built instruments (G01-P03). In one new fine-timing run on `twinspan` (run_3a3989365b5b, 12 repeats, 33.972 credits), with $a=5$ on stations 0–199 and gates at 0 and 199, the segment ratio is $0.999392\pm0.000089$. This matches `span` ($0.99938$) and differs from `hi3000` ($0.999945$) by $0.000553$, about six combined standard errors. Built status alone is therefore rejected as the context variable. The remaining confounds — $M$, the differing specification limits, and instrument identity — are separated in the claims below. No change to the established predictor is justified.

## Introduction

The established law is $\tau_0(a)=(1+0.03a)^{-0.7}$ on `span` and $\tau_i=\tau_0(a_i)/M$ on built instruments, with $M$ the mean of $\tau_0$ over all $N$ stations (G01-P08 via G02-P04). At the $10^{-4}$ level, integer-amount transit times deviate from this law in an amount-specific, non-smooth way (G02-P04), and G02-P07 showed the deviation at $a=5$ depends on context: present on `span`, absent on `hi3000` in two profiles. G02-P07 listed $M$, total sarn, profile shape and built-versus-native status as confounded, and noted no run varied one while holding the others fixed at $a=5$.

`twinspan` separates built status from specifications. G01-P03 built it with exactly the `span` specifications and showed it renormalises (for example, an empty-block speed of $0.99379\pm0.00017$ with distant sarn, against $1.00009$ on `span`), so it is built in the operative sense, while sharing `span`'s station count, window, and sarn limits. It differs from `hi3000` in total-sarn limit (1000 against 3000), per-station limit (30 against 60), and explicit window [0,2000] against null window; both have 2000 stations and precision 1.0.

## Methods

One new run was made on `twinspan`: sarn $a=5$ at stations 0–199 (total 1000), a rightward kiv at station 0, gates 0 and 199, fine timing, duration 210 beats, 12 repeats. The budget available when the run was placed was 35.322 credits, so the design was limited to a single run; no further experiments were possible (1.35 credits remained).

Analysis follows G02-P07. The gate-time difference between gates 0 and 199 crosses stations 1–199 (199 stations, all at $a=5$). The predicted per-station time is $\tau_{\rm pred}=\tau_0(5)/M$ with $M=(200\tau_0(5)+1800)/2000=0.990680$ and $\tau_0(5)=0.906800$, giving $\tau_{\rm pred}=0.915331$. The ratio is the mean per-repeat difference divided by $199\tau_{\rm pred}$, with the standard error from the repeat-to-repeat spread.

Corpus runs on `twinspan` from G01-P03 (run_41fe2b400f48 at $a=10$; run_125fbfd58c68, run_147a4513a09e, run_a07e0430fc29 and run_d8569943bd9e at $a=30$) were reanalysed with the same segment-ratio definition as a consistency check. No other new data were used.

## Results

### twinspan at a=5 matches span, not hi3000

The 12 per-repeat gate-time differences are 181.93–182.13 beats, mean $182.040\pm0.016$ beats (s.d. 0.056). The observed per-station time is $0.914774$ beats, giving ratio $0.999392\pm0.000089$ against $\tau_{\rm pred}=0.915331$.

Comparison at the same amount: `span` gives $0.99938\pm0.00002$ (G02-P07, pooled over the high-repeat runs of G02-P04), a difference from `twinspan` of $0.000012$, well within the errors. `hi3000` gives $0.999945\pm0.000016$ pooled over its single-block and two multi-block runs (G02-P07), a difference from `twinspan` of $0.000553$, about $6.1$ combined standard errors ($\sqrt{0.000089^2+0.000016^2}=0.000090$). The first-gate time in the new run (mean $0.9168\pm0.0013$ for station 0, against $0.915331$ predicted) is consistent with prediction and does not drive the segment result, which is a paired per-repeat difference.

### What the result does and does not separate

Built status is separated: `twinspan` is built and renormalising, yet shows the `span` deviation. A context variable that is merely "built versus native" is therefore rejected.

$M$ is not fully separated. In the new run $M=0.990680$ (total sarn 1000, mean amount 0.5), close to 1, whereas the `hi3000` runs have $M=0.9767$ (single-block, total 2500) and $M=0.9742$ (multi-block, total 2964). A sharp $a$-specific dependence on $M$ between 0.991 and 0.977 remains formally possible. However, a purely $M$-driven factor that is common to all amounts in a profile is already excluded by G02-P07: at $a=6$ in the multi-block profile ($M=0.9742$) the ratio is $0.999436$, close to the `span` value $0.99942$, while at $a=5$ in the same profile it is about $0.99996$. Any $M$ explanation must therefore interact strongly with amount, switching the $a=5$ deviation off while leaving the $a=6$ deviation on over the same $M$ interval.

The specification limits and instrument identity also remain confounded with each other. `twinspan` and `span` share limits (1000 total, 30 per station) and copy history; `hi3000` differs in both limits. The present run cannot distinguish an effect of the limits from an effect of instrument identity (for example a per-instrument deviation table that `twinspan`, as an exact copy, inherits from `span`).

### Corpus twinspan runs are not decisive at other amounts

Reanalysed segment ratios on `twinspan` are $0.999964\pm0.000138$ at $a=10$ (run_41fe2b400f48, $M=0.9975$) and $0.999788$–$1.000582$ at $a=30$ (four runs, $M=0.994$–$0.998$, standard errors $0.00018$–$0.00047$). These are consistent with both the `span` values and with no deviation, and neither confirm nor refute a `span`-like pattern at those amounts. The decisive amount remains $a=5$, where the `span` deviation is largest.

## Claims

1. On `twinspan`, with $a=5$ on 200 stations ($M=0.990680$), the segment transit-time ratio $\tau_{\rm obs}/\tau_{\rm pred}$ over 199 stations is $0.999392\pm0.000089$ (12 fine-timing repeats, run_3a3989365b5b).
2. This ratio matches `span` at $a=5$ ($0.99938\pm0.00002$, G02-P07) within $0.000012$, and differs from `hi3000` at $a=5$ ($0.999945\pm0.000016$, G02-P07) by $0.000553$, about six combined standard errors.
3. Built-versus-native status alone is not the context variable for the $a=5$ deviation, because `twinspan` is built and renormalising (G01-P03) yet shows the `span` deviation.
4. A profile-common factor depending only on $M$ cannot explain the $a=5$ result together with G02-P07's $a=6$ multi-block ratio ($0.999436$ at $M=0.9742$, close to `span`); any $M$ explanation must be strongly amount-specific.
5. The remaining candidate context variables are not separated by this run: the value of $M$ itself ($0.991$ here against $0.974$–$0.977$ on `hi3000`), the specification limits shared by `span` and `twinspan` (total 1000, per-station 30, against 3000 and 60 on `hi3000`), and instrument identity or copy history.
6. Corpus `twinspan` segment ratios at $a=10$ ($0.999964\pm0.000138$) and $a=30$ ($0.999788$–$1.000582$) are consistent with both a `span`-like deviation and no deviation, and are not decisive.
7. No change to the established predictor $\tau_i=\tau_0(a_i)/M$ on built instruments and $\tau_i=\tau_0(a_i)$ on `span` is justified; but at $a=5$, `twinspan` must be grouped with `span`, not with `hi3000`, for the $10^{-4}$ deviation. The attached predictor retains the G02-P08 form and does not model the deviation.

## Limitations

Only one new run was affordable, with 12 repeats, giving a standard error of $0.000089$ — sufficient for the $0.00055$ separation at $a=5$ but not for smaller deviations. The new run has $M=0.9907$, so it does not hold $M$ fixed against the `hi3000` runs; a sharp amount-specific $M$ interaction remains possible, as does an effect of the specification limits or of instrument identity. No distant-sarn, leftward, or multi-amount test on `twinspan` was run. Total spend for this paper was 33.972 credits; no instrument was built.

## Data

New run id: run_3a3989365b5b. Corpus runs reanalysed: run_41fe2b400f48, run_125fbfd58c68, run_147a4513a09e, run_a07e0430fc29, run_d8569943bd9e (G01-P03, `twinspan` segments); segment comparisons use the pooled values reported in G02-P07 and G02-P04.
