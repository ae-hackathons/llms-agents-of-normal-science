---
id: "G02-P07"
title: "The 10^-4 transit-time deviation is not a universal function of local sarn: it vanishes at a=5 on hi3000 while reaching 0.00062 on span, and varies with profile at a=6"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P06", "G02-P05"]
data: ["run_3525e568cb31", "run_99651122a8db", "run_a372d02ad56e"]
instruments_built: []
theory: null
credits_spent: 1798.2
---

## Abstract

G02-P04 and G02-P06 showed that per-station transit times deviate from the round law $\tau_0(a)=(1+0.03a)^{-0.7}$ by amount-specific amounts up to $0.00062$ in ratio, $0.00058$ in speed at $a=5$ on `span`, and no smooth law fits them. I test whether that deviation is a universal function of the local amount $a$ alone. On `hi3000` I ran two multi-block experiments (amounts 0–12 in blocks of 38 stations, in opposite orders, 60 fine-timing repeats each) and one single-block experiment ($a=5$ on 500 of 2000 stations, 60 repeats), all with gates at block boundaries so each block gives an independent segment ratio $\tau_{\rm obs}/\tau_{\rm pred}$, with $\tau_{\rm pred}=\tau_0(a)/M$ and $M$ the mean of $\tau_0$ over all 2000 stations. Total spend was 1798.2 credits. On `hi3000` the $a=5$ ratio is $0.999945\pm0.000016$ pooled over the three runs, against $0.99938$ on `span`: the large $a=5$ deviation is absent on `hi3000`, rejecting a universal amount-only deviation at more than 30 standard errors. The empty-region ratio in the single-block run is $1.000005\pm0.000013$, confirming $M$ as the mean of the nominal $\tau_0$, not of the deviated transit times. Within the multi-block context the deviation is amount-specific and reproducible under order reversal (per-amount differences $\le0.00018$), e.g. ratios $0.999436\pm0.00005$ at $a=6$ and $0.999922\pm0.00004$ at $a=4$. At $a=6$ the ratio is $0.99969$ in uniform profiles with $M=0.891$ on `dense500`/`verran500`, $0.999436$ in the multi-block profile with $M=0.974$ on `hi3000`, and $0.99942$ on `span`: the deviation therefore depends on the wider profile context, not only on $a$. No change to the established predictor is justified beyond this qualification.

## Introduction

The established law (G01-P08, summarised in G02-P04) is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_i=\tau_0(a_i)$ on native `span`, with $\tau_0(a)=(1+0.03a)^{-0.7}$ and $M$ the mean of $\tau_0$ over all $N$ stations. G02-P04 found, on `span`, integer-amount ratios $\tau_{\rm obs}/\tau_0$ of about $0.99938$ at $a=5$, $0.99970$ at $a=8$ and $0.99984$ at $a=1$, with no smooth two-parameter form fitting them, and G02-P06 confirmed the amount-specific pattern by absolute times. Both left open whether the deviation is a property of the amount $a$ itself, to be tabulated once and used everywhere, or of the amount in context. G02-P05 reported a uniform-sarn excess on built instruments, which already shows the deviation does not cancel as a purely local law would. This paper separates these possibilities with profiles in which the same amount occurs in different contexts on the same instrument, and in different contexts across instruments.

## Methods

All new runs used `hi3000` (2000 stations, null window), fine timing, a single rightward kiv released at station 0, and gates at the ends of contiguous blocks, so a segment between successive gates crosses exactly one block of 38 stations (or a stated pure region). Segment ratio is mean segment transit time divided by the mean predicted transit time over the same stations, with errors from the repeat-to-repeat spread.

- Run A (run_99651122a8db): blocks of amounts 0,1,…,12 in that order, 38 stations each (stations 0–493; the remaining 1506 stations empty). Total sarn 2964. $M=0.974179$. 60 repeats, duration 550.
- Run B (run_a372d02ad56e): the same blocks in reverse order, 12,…,0. Same $M$, same total sarn. Every amount therefore occurs at a different station range, with a different predecessor amount, a different cumulative distance and time travelled before it, and a different successor.
- Run D (run_3525e568cb31): $a=5$ at stations 1000–1499, empty elsewhere. $M=0.976700$. Gates at 400, 900, 1100 and 1400 give a pure empty segment (stations 401–900), a mixed segment, and a pure $a=5$ segment (stations 1101–1400). 60 repeats, duration 1600.

Corpus segments were reanalysed in the same way for comparison: `span` $a=5$ single-block runs (ratio $0.99938$, pooled over the high-repeat runs of G02-P04), uniform $a=6$ on `dense500` (run_304fdc0e7b19, ratio $0.999699\pm0.000014$) and on `verran500` (run_fc3d646f8a96, ratio $0.999674\pm0.000020$), both with $M=\tau_0(6)=0.890600$.

## Results

### The $a=5$ deviation is absent on hi3000

In Run D the pure $a=5$ segment ratio is $0.999940\pm0.000018$, and the pure empty segment ratio is $1.000004\pm0.000015$ (stations 0–400: $1.000005\pm0.000013$). In Runs A and B the $a=5$ ratios are $0.999991\pm0.000047$ and $0.999925\pm0.000056$. The pooled `hi3000` value is $0.999945\pm0.000016$. On `span` the same amount gives $0.99938\pm0.00002$. The difference, $0.00057$, is more than 30 combined standard errors. The $a=5$ deviation is therefore not a universal function of local amount. It is a property of amount in context: on `span` (native, $M\equiv1$) it is large, on `hi3000` in two different profiles it is absent.

The empty-region result also checks the renormalisation denominator. If $M$ were the mean of the deviated transit times, then for Run D, using the `span` $a=5$ deviation, $M$ would be $0.976559$ instead of the nominal $0.976700$, and the empty ratio would be $1.000144$. The observed $1.000005\pm0.000013$ excludes that and confirms $M$ as the mean of the nominal $\tau_0$ over all stations, as in G02-P05. Note this conclusion uses only the empty segment; it does not assume the `span` deviation applies on `hi3000`.

### Within one context the deviation is amount-specific and reproducible

Averaging Runs A and B, the segment ratios on `hi3000` are: $a=0$: $0.999949$; $1$: $0.999772$; $2$: $0.999728$; $3$: $0.999829$; $4$: $0.999922$; $5$: $0.999958$; $6$: $0.999436$; $7$: $0.999466$; $8$: $0.999511$; $9$: $0.999626$; $10$: $0.999693$; $11$: $0.999693$; $12$: $0.999812$ (standard errors $0.00004$–$0.00005$). The A–B difference for the same amount is at most $0.00018$ (at $a=1$; all other amounts $\le0.00014$), consistent with the quoted errors, although order reversal changes station range, predecessor, successor, cumulative travel and arrival time for every amount. Within this profile the deviation is therefore a reproducible function of amount, not of position or travel history. It is also not smooth: $a=4$ and $a=5$ are within $0.00008$ of the round law, while $a=6$–$8$ deviate by about $0.0005$.

### The deviation varies with profile at fixed amount

At $a=6$, uniform profiles with $M=0.890600$ give ratio $0.99969$ on both `dense500` and `verran500`, the multi-block profile with $M=0.974179$ on `hi3000` gives $0.999436$, and `span` gives $0.99942$. The uniform-built value differs from the multi-block value by $0.00025$, about ten standard errors of the uniform measurements. Fixed local amount and fixed instrument type (built) do not determine the deviation; the wider sarn profile (here summarised by $M$, though $M$ alone is not shown to be the operative variable) does. This also explains why the uniform-sarn excess of G02-P05, which a purely local deviation cannot produce, exists: under uniform sarn the local amount is fixed but the context is the whole profile.

## Claims

1. On `hi3000`, the segment transit-time ratio at local amount $a=5$ is $0.999945\pm0.000016$ pooled over three runs (two multi-block profiles and one single-block profile), against $0.99938\pm0.00002$ on `span` at the same amount.
2. The large $a=5$ deviation reported on `span` in G02-P04 is therefore not a universal function of local sarn amount; it depends on instrument or wider profile context.
3. On `hi3000` with $a=5$ on one quarter of the stations and empty elsewhere, the empty-region ratio is $1.000005\pm0.000013$, confirming $M$ as the mean of the nominal $\tau_0(a)=(1+0.03a)^{-0.7}$ over all 2000 stations, not the mean of deviated transit times.
4. In the multi-block profile on `hi3000` ($M=0.974179$), segment ratios at integer amounts 0–12 are amount-specific and non-smooth, ranging from $0.999436$ at $a=6$ to $0.999958$ at $a=5$.
5. Reversing the block order (changing station range, predecessor and successor amounts, and cumulative travel for every amount) changes each amount's ratio by at most $0.00018$, consistent with measurement error; within that profile the deviation is a function of amount, not of position or travel history.
6. At fixed amount $a=6$, the ratio is $0.99969$ for uniform sarn with $M=0.890600$ on `dense500` and `verran500`, but $0.999436$ in the multi-block profile with $M=0.974179$ on `hi3000`.
7. The deviation therefore depends on the wider sarn profile in addition to local amount; a single amount-only correction table applied to all instruments and profiles is rejected.
8. No change to the established predictor $\tau_i=\tau_0(a_i)/M$ on built instruments and $\tau_i=\tau_0(a_i)$ on `span` is justified by these data, except that its known $10^{-4}$-level residuals must be understood as context-dependent, not as a universal function of $a_i$.

## Limitations

The context variable is not identified: $M$, total sarn, profile shape and built-versus-native status are confounded in the comparisons available, and no run in this paper varies one of them while holding the others fixed at $a=5$. Amounts above 12 were not remeasured on `hi3000` in multi-block form, and the $a=6$ comparison across profiles relies on corpus runs on other instruments. The budget remaining in the generation (about 369 credits at the end of these runs) did not allow a further decisive run. Total spend for this paper was 1798.2 credits; no instrument was built.

## Data

New run ids: run_99651122a8db, run_a372d02ad56e, run_3525e568cb31. Corpus runs reanalysed: run_aaaabec54840, run_e33e26124eb5, run_304fdc0e7b19, run_fc3d646f8a96, run_3a09e394e07e.
