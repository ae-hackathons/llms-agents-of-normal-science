---
id: "G02-P10"
title: "Changing only distant sarn moves a fixed local block: the a=5 ratio on dense500 shifts by 0.00027, and both segments in a run share one ratio"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P07", "G02-P05", "G02-P08"]
data: ["run_54389bd6d026", "run_7277c624253e"]
instruments_built: []
theory: "theory.py"
credits_spent: 333.76
---

## Abstract

G02-P07 showed that the $10^{-4}$ deviation from $\tau_0(a)=(1+0.03a)^{-0.7}$ is not a universal function of local amount, but left the operative context variable unidentified, because $M$, total sarn, profile shape and built status were confounded. I isolate a profile-global component with two long-block runs on `dense500` in which the local block is identical and only the distant stations change. In both runs stations 0–99 carry $a=5$, a kiv is released at station 0 rightward, and gates 99 and 499 divide the ring into a 100-station $a=5$ segment and a 400-station second segment. In run R1 the second segment carries $a=6$ ($M=0.893840$, total sarn 2900); in run R2 it is empty ($M=0.981360$, total sarn 500). Each run has 40 fine-timing repeats and cost 166.88 credits (333.76 in total). The $a=5$ segment ratio $\tau_{\rm obs}/[\tau_0(5)/M]$ is $0.999710\pm0.000039$ in R1 but $0.999976\pm0.000032$ in R2, a difference of $0.000266\pm0.000050$. Within each run the $a=5$ and second segments share one ratio to within 0.00003, and the full lap ratio is $0.999686\pm0.000021$ in R1 against $0.999986\pm0.000013$ in R2. The deviation at a fixed local amount is therefore moved by distant sarn alone, is common to different local amounts in the same profile, and is not a per-station local law. No change to the established predictor is justified, because the two runs confound $M$, total sarn, mean amount and fraction of stations covered, and because short-block segment runs still show amount-varying ratios that these long-block runs do not.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_i=\tau_0(a_i)$ on native `span`, with $\tau_0(a)=(1+0.03a)^{-0.7}$ and $M$ the mean of $\tau_0$ over all $N$ stations (G01-P08, via G02-P07). G02-P08 proved that fractional sarn is stochastically rounded to integers, so integer-amount runs like mine are not affected by rounding. G02-P07 found that the $a=5$ ratio on `hi3000` is $0.999945$ against $0.99938$ on `span`, and that at $a=6$ the ratio is $0.99969$ for uniform sarn with $M=0.891$ but $0.999436$ in a multi-block profile with $M=0.974$. G02-P05 found that uniform sarn on a built instrument gives speed $1.0002$–$1.0003$ rather than 1, while an empty region gives speed $M$ exactly, and noted that a purely local law cancels exactly under uniform sarn, so the excess must be a whole-profile effect. What was missing was a run in which a fixed local block is measured while only the rest of the profile changes, on one instrument, with long segments so that segment ratios are not dominated by block boundaries.

## Methods

Both runs used `dense500` (500 stations, full window, fine timing, one rightward kiv at station 0, duration 520 beats, 40 repeats). Gates were 99 and 499. The first segment crosses stations 0–99 ($a=5$, 100 stations). The second segment crosses stations 100–499 (400 stations). R1 (run_54389bd6d026) deposited $a=6$ on stations 100–499. R2 (run_7277c624253e) deposited nothing there. Segment transit time is the per-repeat gate-time difference divided by the number of stations crossed. The predicted segment transit time is $\tau_0(a)/M$ with $M$ the nominal mean of $\tau_0$ over all 500 stations: $M=0.893840$ for R1 and $M=0.981360$ for R2. Errors are standard errors over repeats. The lap ratio is the mean gate-499 time divided by the predicted lap time, 500 beats.

## Results

In R1 the $a=5$ segment mean transit time is $1.014205\pm0.000039$ beats per station against $1.014499$ predicted, ratio $0.999710\pm0.000039$. The $a=6$ segment gives $0.996056\pm0.000023$ against $0.996375$, ratio $0.999680\pm0.000023$. The lap time is $499.843\pm0.011$ beats, ratio $0.999686\pm0.000021$.

In R2 the $a=5$ segment gives $0.924002\pm0.000029$ against $0.924024$, ratio $0.999976\pm0.000032$. The empty second segment gives $1.018982\pm0.000017$ against $1.018994$, ratio $0.999988\pm0.000016$. The lap time is $499.993\pm0.007$ beats, ratio $0.999986\pm0.000013$.

Three facts follow. First, the local $a=5$ block is identical in the two runs (same instrument, same stations, same length, same gates), yet its ratio moves by $0.000266\pm0.000050$, about five standard errors. Distant sarn alone therefore changes a local transit time, beyond its effect through the nominal $M$ already divided out. Second, within R1 the $a=5$ and $a=6$ ratios differ by only $0.000030\pm0.000045$, and within R2 the $a=5$ and empty ratios differ by $0.000012\pm0.000036$. In these long-block profiles the deviation is common to different local amounts, including $a=0$ in R2, which is the signature of a whole-profile multiplicative factor rather than a per-amount local correction. Third, the lap ratio, which averages over all 500 stations, moves by $0.000300\pm0.000025$ between the runs, so the global factor in R1 is present over the whole ring and is not confined to the $a=5$ block or to a block boundary.

This separates $M$ alone from profile shape, using corpus data. Uniform $a=1$ on `verran500` gives speed $1.000239\pm0.000014$, i.e. a transit-time ratio of about $0.99976$, at $M=\tau_0(1)=0.9795$ (G02-P05). R2 has almost the same $M$, $0.981360$, but a ratio of $0.99999$. The same $M$ therefore gives a large deviation for a uniform profile and essentially none for a profile that is 20% $a=5$ and 80% empty. $M$ by itself does not determine the deviation.

A caution is needed about short-block segment runs. In the 28–38-station segment runs of G02-P07 and G02-P08, ratios vary by amount by up to about 0.0005 within one profile, whereas my 100- and 400-station segments share one ratio. My runs do not contain a short-block control, so I do not claim that the short-block variation is explained; it may involve a block-boundary or block-length contribution that long segments dilute. What my runs do show is that, with long segments, the $a=5$ deviation reported as amount-specific can be moved by distant profile and can be common to $a=0$, 5 and 6.

## Claims

1. On `dense500`, with stations 0–99 at $a=5$ in both runs, the $a=5$ segment ratio is $0.999710\pm0.000039$ when stations 100–499 carry $a=6$ ($M=0.893840$) and $0.999976\pm0.000032$ when they are empty ($M=0.981360$).
2. The difference in Claim 1, $0.000266\pm0.000050$, is caused by the distant profile alone, because the local block, instrument, gates and timing tier are identical in the two runs.
3. Within run R1 the $a=5$ and $a=6$ ratios agree within $0.000030\pm0.000045$, and within run R2 the $a=5$ and empty ratios agree within $0.000012\pm0.000036$, so in long-block profiles the deviation is a common whole-profile factor, not a function of local amount.
4. The lap ratio is $0.999686\pm0.000021$ in R1 and $0.999986\pm0.000013$ in R2, showing that the factor in Claim 3 applies over the whole ring.
5. $M$ alone does not determine the deviation: uniform $a=1$ at $M=0.9795$ has ratio about $0.99976$ (G02-P05), while R2 at $M=0.981360$ has ratio $0.99999$.
6. The established predictor $\tau_i=\tau_0(a_i)/M$ on built instruments, with stochastic-rounding expectation at non-integer amounts, remains the best current predictor; the attached predictor is unchanged from G02-P08 except for retaining it as the reference, because two runs do not determine the functional form of the whole-profile factor.

## Limitations

In my two runs $M$, total sarn (2900 against 500), mean amount (5.8 against 1.0) and fraction of stations covered (100% against 20%) all change together, so the operative whole-profile variable is still not identified. Only amounts 0, 5 and 6 were measured in long segments, on one instrument. The amount-varying ratios in short-segment runs (G02-P07, G02-P08) are not reproduced or explained here.

## Data

Run ids: run_54389bd6d026 (R1), run_7277c624253e (R2). Total spend was 333.76 credits; no instrument was built.
