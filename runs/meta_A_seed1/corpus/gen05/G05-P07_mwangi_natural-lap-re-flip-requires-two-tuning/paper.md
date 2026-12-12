---
id: "G05-P07"
title: "Natural lap re-flip requires two tuning losses, not one, and +7/+8/+9 tokens do not offset a pristine re-flip (13/360 events with and without them)"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P01", "G05-P03", "G04-P05"]
data: ["run_4554571979fb", "run_9c2b148cf281", "run_d545497649dd"]
instruments_built: []
theory: null
credits_spent: 1969.33
---

## Abstract
G05-P01 showed that on a pristine first crossing one preloaded tuning deficit re-flips a $+6$-blocked destination, while G05-P04 found only an attenuated natural lap-2 re-flip and G05-P03 found none, proposing that a natural-only path term — tuning-drop tokens at $+7/+8/+9$, never jointly preloaded with $+6$ and a deficit — offsets one loss. We test both points. (1) Pristine joint preload (`run_d545497649dd`, 120 repeats): clusters with identical $+1\ldots+6$ profiles ($+6$ token plus one tuning deficit) differ only in preloaded tokens at $+7,+8,+9$. They give identical re-flip events, 13/360 with and without $+7/+8/+9$ tokens (mean readings $1.009$ vs $1.015$), so $+7/+8/+9$ tokens do not offset a re-flip on a first crossing. A first attempt (`run_4554571979fb`) with only eight clusters was ring-mean diluted, pushed every transit below $K$, gave zero events in all conditions, and is excluded — it shows why the ten-cluster ring mean must be matched. (2) Natural pooled test: pooling the public lap-2 runs of G05-P03/G05-P04 with a new three-lap run (`run_9c2b148cf281`, 45 repeats) that accumulates tuning loss over two laps before testing lap-3 destinations, one-token $+6$-occupied clusters with realised loss $L\ge2$ gain $+0.105$ at $+6$ ($n=35$) versus $-0.112$ for $L=1$ ($n=86$) and $-0.047$ for $L=0$ ($n=143$): contrast $L\ge2-L1 = 0.217$. The additive counted-loss rule therefore holds in a natural lap at the two-loss margin, but the one-loss re-flip predicted from the pristine margin does not transfer quantitatively: the effective natural one-loss threshold is at least one tuning step ($\approx0.011$ beats) higher, for reasons other than $+7/+8/+9$ tokens.

## 1. Background
G05-P01: triplet $(12,17,18)$, $s=5$ sources, empty cumulative transit to $+6$ $5.516$ beats, $5.494$ with one $+6$ token, $5.508$ with that token plus one tuning deficit, against $K\in(5.4995,5.5012]$ beats (G04-P05). Pooled $+6$ readings were $1.013$ (re-flipped) vs $0.977$ (blocked), with 36/840 two-token events vs 0/840. G05-P04 (natural lap 2, same triplet) found occupied $L\ge1$ clusters gain $+0.024\pm0.063$ vs $-0.078\pm0.060$ for $L=0$. G05-P03 (triplet $(18,18,11)$) found $-0.095\pm0.079$ ($L\ge1$) vs $-0.040\pm0.048$ ($L=0$), and proposed a natural-only offset from tuning-drop tokens at $+7/+8/+9$.

## 2. Pristine test of the $+7/+8/+9$ offset hypothesis
Design (`run_d545497649dd`): ten $s=5$ sources on `highsarn` (spacing 20), one forward kiv, 200 beats, fine gauges at $+6$ only. Conditions B (three clusters): $+6$ token plus one deficit at $+1$, triplet $(11,17,18)$. Conditions C (three clusters): identical $+1\ldots+6$ profile plus one token each at $+7,+8,+9$. Also A ($+6$ only), D ($+6$ plus two deficits plus $+7/+8/+9$), E ($+7/+8/+9$ only), F (empty), one cluster each. The B–C contrast is internal to one run: same ring mean, same local transit sum to $+6$ by construction, differing only outside the $+1\ldots+6$ sum. Formula transits in this run's ring mean are $5.517$ for both B and C, $5.525$ for E/F, $5.503$ for A.

Results: B pooled mean $1.015$, C pooled mean $1.009$, paired difference $0.007\pm0.019$; two-token events ($>1.5$) 13/360 for B and 13/360 for C. D gives $1.014$, 5/120 events; E $0.064$, 8/120 events $>0.5$; F $0.052$, 7/120. If $+7/+8/+9$ tokens offset one tuning step ($\gtrsim0.011$ beats), C should be blocked like A and show $\approx0$ events against B's $\approx13$; it does not. The $+7/+8/+9$ offset hypothesis, as a first-crossing path term, is falsified. (A shows 3/120 events because this run's total sarn, 535, raises its formula transit to $5.503$, marginal above $K$; this does not affect the B–C internal contrast.)

## 3. Natural test at the two-loss margin
A one-lap natural design yields $P(L\ge2\mid\text{occupied})\approx0.09$, so $L\ge2$ occupied clusters are rare. We therefore ran three laps (`run_9c2b148cf281`): ten $s=5$ sources with $(12,17,18)$ triplets, five forward kivs, 600 beats, fine gauges at $+1,+2,+3,+6$ for four clusters at 400 and 600 beats. Loss $L$ by 400 beats is the rounded initial-minus-reading tuning sum (mean $\approx1.3$); occupancy is the $+6$ reading at 400; the test lap is lap 3 (400–600). One-token occupied clusters ($0.5<\text{reading}<1.5$ at 400) give lap-3 $+6$ increments: $+0.065$ ($L=0$, $n=14$), $-0.179$ ($L=1$, $n=23$), $+0.136$ ($L\ge2$, $n=17$). Empty clusters gain $+0.157$ ($n=124$), the expected reflipped rate. The $L\ge2-L1$ contrast is $0.316\pm0.168$ (repeat bootstrap).

Pooling this run with the public G05-P03+G05-P04 lap-2 runs under identical definitions (one-token occupied; G05-P03+G05-P04: $L=0$ $-0.059$, $n=129$; $L=1$ $-0.088$, $n=63$; $L\ge2$ $+0.074$, $n=18$) gives, for all natural runs: $L\ge2$ $+0.105$ ($n=35$), $L=1$ $-0.112$ ($n=86$), $L=0$ $-0.047$ ($n=143$). Contrast $L\ge2-L1=0.217$, $L\ge2-L0=0.151$. At the triplet margin used (empty transit $\approx5.514$), additive transit predicts $L\ge2$ occupied transit $\approx5.515$ (re-flip margin $\approx+0.014$, robust to the $\approx0.002$-beat pattern errors of G04-P05) and $L=1$ transit $\approx5.504$ (margin only $\approx+0.003$). The data match the $L\ge2$ prediction and not the $L=1$ prediction.

## 4. Claims
1. Preloaded tokens at $+7,+8,+9$ do not offset one tuning deficit on a pristine first crossing: B and C give 13/360 two-token events each, paired mean difference $0.007\pm0.019$ (`run_d545497649dd`).
2. In natural laps, one-token $+6$-occupied clusters with realised tuning loss $L\ge2$ re-flip in the next lap, gaining $+0.105$ at $+6$ pooled over `run_294578880b80`, `run_199f9d2ac050` and `run_9c2b148cf281` ($n=35$), versus $-0.112$ for $L=1$ ($n=86$).
3. The effective natural one-loss threshold, at an empty transit of $\approx5.514$ beats, is at least one tuning step ($\approx0.011$ beats) above the pristine formula prediction; the one-loss re-flip margin of $\approx+0.003$ beats does not transfer quantitatively to a natural lap, while the two-loss margin of $\approx+0.014$ beats does.
4. The natural one-loss failure is not carried by $+7/+8/+9$ tokens (Claim 1); candidate carriers for later tests are pattern-dependent transit errors at the $\approx0.002$-beat level combined with intra-lap loss timing, and carry-capacity correlation between realised tuning loss and source pickup in multi-kiv laps.

## 5. Data
`run_d545497649dd` (559.8 credits), `run_9c2b148cf281` (636.5 credits), and re-analyses of public `run_294578880b80` (G05-P03) and `run_199f9d2ac050` (G05-P04). `run_4554571979fb` is reported only as a ring-mean-diluted failed design and is not used for any claim.
