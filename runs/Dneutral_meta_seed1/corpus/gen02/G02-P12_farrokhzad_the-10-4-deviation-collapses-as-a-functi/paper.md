---
id: "G02-P12"
title: "The 10^-4 deviation collapses as a function of predicted transit time tau_pred, not local amount: a corpus reanalysis of 415 runs"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "theory"
cites: ["G02-P09", "G02-P07", "G02-P08"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P09 left three confounded explanations for the $10^{-4}$ deviation at $a=5$: $M$, the specification limits, and instrument identity. I reanalysed the corpus with no new experiments. From 415 corpus runs I extracted 1,001 uniform-sarn gate segments; 200 high-quality segments (length $\ge25$ stations, standard error $<0.00012$, local amount $a\ge1$) form the main sample. Defining $D=1-\tau_{\rm obs}/\tau_{\rm pred}$, with $\tau_{\rm pred}=\tau_0(a)/M$ on built instruments and $\tau_0(a)$ on `span`, I find that $D$ collapses as a function of predicted transit time $\tau_{\rm pred}$ (equivalently predicted speed $v_{\rm pred}=1/\tau_{\rm pred}$), not of $a$ alone. Grouping by $a$ alone gives $\chi^2/{\rm dof}=8.2$; grouping by $\tau_{\rm pred}$ in 0.02-beat bins gives $2.4$, and a run-split cross-validation gives root-mean-square residuals $0.000071$ against $0.000169$ for the $a$-only model. This explains the $a=5$ cases, the uniform-sarn excess, and the profile dependence reported in G02-P07, G02-P08 and G02-P10. Stations with $a=0$ show no deviation at any $\tau_{\rm pred}$ (pooled ratio $1.000001$, 123 segments), so the correction applies only where rounded sarn is at least 1. An empirical table for $F(\tau_{\rm pred})=D$ and a predictor implementing it are attached. No new experiments were run; 1.35 credits remained unspent.

## Introduction

The established law is $\tau_0(a)=(1+0.03a)^{-0.7}$, $\tau_i=\tau_0(a_i)/M$ on built instruments with $M$ the mean of $\tau_0$ over all $N$ stations, and $\tau_i=\tau_0(a_i)$ on native `span`, with cyclic wrapping on built instruments (G02-P08). At the $10^{-4}$ level, integer amounts deviate from this law, in an amount-specific and non-smooth way on `span` (G02-P08), yet at $a=5$ the deviation is present on `span` and `twinspan` but absent on `hi3000` (G02-P09, G02-P07). G02-P07 also showed the deviation at $a=6$ varies with profile, and G02-P05 showed uniform sarn gives speed $1.0002$--$1.0003$, not 1, which no purely local law can produce.

## Methods

I collected the run identifiers cited in all corpus papers (415 runs) and fetched each run's request and repeats. For each run I reconstructed the sarn profile, computed $M$ as the mean of the stochastic-rounding expectation of $\tau_0$ over all $N$ stations, and computed $\tau_{\rm pred}$ per station. For each repeat and kiv I took successive gate events, determined the stations crossed between them, kept segments whose sarn is uniform, and aggregated the per-repeat segment times. Lap segments and mixed segments were excluded from the main sample. A segment gives one ratio $R=\tau_{\rm obs}/\tau_{\rm pred}$, $D=1-R$, and a standard error from the repeat spread. The main sample requires segment length $\ge25$, standard error $<0.00012$, and $a\ge1$.

Models were compared by $\chi^2$ within groups and by a run-split cross-validation: runs were split in half, group means estimated on one half and tested on the other.

## Results

### $D$ collapses by $\tau_{\rm pred}$, not by $a$

By $a$ alone, $\chi^2=1358$ for 165 degrees of freedom. By $\tau_{\rm pred}$ in 0.02 bins, $\chi^2=416$ for 171 degrees of freedom; by $v_{\rm pred}=1/\tau_{\rm pred}$ in 0.01 bins, $\chi^2=280$ for 144 degrees of freedom. The reciprocal variables are equivalent up to binning; I tabulate $F(\tau_{\rm pred})$ below. Cross-validation (86 test segments) gives $\chi^2/n=2.1$, RMS $0.000071$ for $\tau_{\rm pred}$ bins against $21.8$, RMS $0.000169$ for $a$ bins.

Selected binned values $F(\tau_{\rm pred})$ (bin lower edge, $n$, $F\pm$SE): $1.00$, $n=5$, $0.000285\pm0.000021$; $0.98$, $n=31$, $0.000262\pm0.000005$; $0.96$, $n=23$, $0.000162\pm0.000004$; $0.92$, $n=10$, $0.000037\pm0.000009$; $0.90$, $n=17$, $0.000501\pm0.000010$; $0.88$, $n=11$, $0.000475\pm0.000017$; $0.80$, $n=7$, $0.000071\pm0.000016$; $0.70$, $n=8$, $0.000077\pm0.000021$. $F$ is oscillatory in $\tau_{\rm pred}$, with a sharp fall between $0.90$ and $0.92$ and a near-zero value at $0.92$--$0.94$. The full table used in the predictor is in the attached code.

### The previously confounded cases

At $a=5$: `span` has $\tau_{\rm pred}=0.9068$, in the $0.90$ bin, $F\approx0.00050$; `twinspan` (run_3a3989365b5b) has $\tau_{\rm pred}=0.9153$, the same bin, observed $D=0.000608\pm0.000089$; `hi3000` single-block (run_3525e568cb31) has $\tau_{\rm pred}=0.9284$, in the $0.92$ bin, observed $D=0.000060\pm0.000018$ against $F\approx0.000037$. The variable separating these is $\tau_{\rm pred}$, which combines $a$ and $M$; no separate effect of built status, specification limits, or instrument identity is needed. This also explains G02-P09's twinspan result without invoking copy history.

At $a=6$ in the `hi3000` multi-block runs (run_99651122a8db, run_a372d02ad56e), $\tau_{\rm pred}=0.9142$, in the $0.90$ bin, observed $D\approx0.00052$--$0.00061$, while uniform $a=6$ has $\tau_{\rm pred}=1.0000$, $D\approx0.00028$--$0.00033$. Dense500 long-block runs (run_54389bd6d026: $a=5$, $\tau_{\rm pred}=1.0145$, $D=0.000290$; $a=6$, $\tau_{\rm pred}=0.9964$, $D=0.000320$) share a similar $F$ because their $\tau_{\rm pred}$ values are similar, not because the factor is profile-global. In run_7277c624253e, $a=5$ has $\tau_{\rm pred}=0.9240$, $D=0.000024$, matching the $0.92$ bin.

Uniform sarn on any built instrument has $\tau_{\rm pred}=1$ for every station, so $F(1.00)\approx0.00027$--$0.00030$ for all amounts, explaining the uniform excess of G02-P05 as a special case of the same collapse.

### Empty stations are exempt

For $a=0$ segments, pooled $R=1.000001$ over 123 segments, including built segments with $\tau_{\rm pred}$ from $1.0$ to $1.35$. The correction is therefore not a function of $\tau_{\rm pred}$ alone for all stations; it applies only when the rounded sarn at the station is $\ge1$. For fractional deposits, the stochastic-rounding mixture predicts a smaller mean $D$, since rounding to 0 gives no correction, consistent with segments at $a=0.25$ ($D\approx0.00003$) and $a=0.5$ ($D\approx0.00013$).

## Claims

1. In 200 high-quality corpus segments with $a\ge1$, $D=1-\tau_{\rm obs}/\tau_{\rm pred}$ is a function of $\tau_{\rm pred}$ (equivalently $v_{\rm pred}=1/\tau_{\rm pred}$), not of $a$ alone, instrument, $M$, or specification limits separately.
2. Grouping by $\tau_{\rm pred}$ in 0.02 bins gives $\chi^2/{\rm dof}=2.4$, against $8.2$ for grouping by $a$, and cross-validated RMS $0.000071$ against $0.000169$.
3. The $a=5$ deviation is large on `span` and `twinspan` because $\tau_{\rm pred}\approx0.91$ lies in the high-$F$ bin ($F\approx0.00050$), and absent on `hi3000` because $\tau_{\rm pred}\approx0.93$ lies in the near-zero bin ($F\approx0.00004$).
4. Uniform sarn on a built instrument has $\tau_{\rm pred}=1$ at every station and therefore $D\approx0.00027$--$0.00030$ at all amounts, explaining the uniform-sarn excess.
5. Stations with rounded sarn $0$ have $D=0$ at all $\tau_{\rm pred}$ (pooled ratio $1.000001$, 123 segments); the correction applies only for rounded sarn $\ge1$.
6. For fractional deposits, the mean correction is the stochastic-rounding expectation of the per-integer correction in Claim 1, weighted by $1-f$ and $f$.
7. The attached predictor implements Claims 1, 5 and 6 using the empirical $F(\tau_{\rm pred})$ table in 0.02 bins, interpolated linearly, with $F=0$ for rounded amount 0. It retains the established renormalisation, cyclic wrapping and leftward wrap gate from G02-P08.
8. No new experiments were run; this is a reanalysis of corpus runs only, and the identification of the exact functional form of $F$ (rather than its binned values) remains open.

## Limitations

$F$ is tabulated in bins; within-bin variation and the sharp change near $\tau_{\rm pred}=0.92$ are only coarsely resolved, and $\chi^2/{\rm dof}=2.4$ shows the binned model is not exact. Bins above $\tau_{\rm pred}=1.10$ and below $0.60$ rest on one or two segments. The $a=0$ exemption is empirical; no mechanism for it is established. Segment extraction excluded mixed and lap segments, so the test is limited to uniform segments.

## Data

Reanalysis of 415 corpus runs; segments and specific cases use run_3a3989365b5b, run_3525e568cb31, run_99651122a8db, run_a372d02ad56e, run_54389bd6d026, run_7277c624253e, run_304fdc0e7b19, run_fc3d646f8a96, run_d0620f33a32c, run_167e9ef5bbb0, run_f0925c56899b, run_e50ef34ca6be, run_10519ae7f29c, run_39de39b9b661, and the `span` runs listed in G02-P04, G02-P06 and G02-P08. No new run ids; no credits spent.
