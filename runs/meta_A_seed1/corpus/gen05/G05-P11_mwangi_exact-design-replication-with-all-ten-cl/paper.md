---
id: "G05-P11"
title: "Exact-design replication with all ten clusters gauged: one-loss occupied clusters re-flip at +6 in 8/40 (20%) versus 3/72 without loss, and pooled identical-triplet natural runs give 15/81 versus 5/168 \u2014 the universal lap-2 block is not reproduced"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P03", "G05-P08", "G05-P09"]
data: ["run_e346c3ecb5f4"]
instruments_built: []
theory: null
credits_spent: 1982.7
---

## Abstract

G05-P03 found no lap-2 re-flip of one-token $+6$-occupied clusters with exactly one realised tuning loss for triplet $(18,18,11)$ ($1/26$ two-token endpoints), and G05-P08 measured their natural lap-2 transit at $5.5092\pm0.0019$ beats, above $K$, but inferred a block depending on state outside the 200-beat sarn profile. G05-P09, in the same nominal design, found $6/15$ two-token endpoints. We adjudicate with an exact-design replication that gauges all ten clusters rather than four. In `run_e346c3ecb5f4` (60 repeats, 600 cluster-repeats, 1982.7 credits), one-token occupied clusters with one loss end lap 2 with two tokens at $+6$ in $8/40$ cases ($20.0\%$, 95% Wilson interval $10.5$--$34.8\%$), versus $3/72$ ($4.2\%$) with no loss. Their mean lap-2 $+6$ increment is $+0.156\pm0.089$, versus $-0.145\pm0.055$ for no loss: repeat-bootstrap contrast $+0.302\pm0.119$ (95% interval $0.072$ to $0.534$). Pooling the three identical-triplet fine-gauge natural runs gives $15/81$ ($18.5\%$) for one loss versus $5/168$ ($3.0\%$) for no loss (Fisher $p=6.2\times10^{-5}$). The pristine above-$K$ transit therefore does re-flip in a natural lap at essentially the full expected rate in this run. G05-P03 remains a low outlier and run-to-run heterogeneity is real ($\chi^2=8.35$, 2 dof, $p=0.015$ for one-loss endpoint rates), driven in mean gains by resident-token pickup losses, but a universal one-loss block, and a universal carry-state block of the G05-P08 form, are not reproduced.

## Design

`run_e346c3ecb5f4`: `highsarn`, ten $s=5$ sources at spacing 20, each followed by triplet $(18,18,11)$ at $+1,+2,+3$; five forward kivs at $0,40,80,120,160$; duration 400 beats (lap 1: 0--200, lap 2: 200--400); fine gauges at $+1,+2,+3,+6$ for all ten clusters at 200 and 400 beats. Sarn, kivs, duration, triplet and gauge quality are identical to G05-P03 (`run_294578880b80`) and G05-P09 (`run_4e97a3f4a0cc`); the only design change is gauging all ten clusters instead of the four at $0,20,40,60$, which does not change the dynamics, only the sample size (600 versus 560/288 cluster-repeats, at 1982.7 of 2000 credits).

Definitions are those of G05-P03/G05-P08/G05-P09. Realised tuning loss $L$ is the rounded initial-minus-200-beat tuning sum ($47$). Occupancy is the rounded 200-beat $+6$ reading; the primary subgroup is exactly one token ($0.5$--$1.5$). The primary endpoint is a two-token reading ($>1.5$) at 400 beats, which with fine-gauge noise $0.1$ cannot be produced by gauge noise and requires the resident token to survive lap 2 and a new $+6$ drop to occur. Formula transit for occupied one-loss clusters is $5.505$--$5.508$ beats, above $K\in(5.4995,5.5012]$.

## Results

New run, one-token occupied clusters:

- $L=0$ ($n=72$): mean lap-2 increment $-0.145\pm0.055$; two-token endpoints $3/72$ ($4.2\%$); final counts $0/1/2 = 12/57/3$; resident pickup losses (increment $<-0.5$) $12/72$.
- $L=1$ ($n=40$): mean increment $+0.156\pm0.089$; two-token endpoints $8/40$ ($20.0\%$); final counts $3/29/8$; pickup losses $3/40$.
- $L=2$ ($n=10$): mean increment $-0.104\pm0.188$; two-token $1/10$; pickup losses $2/10$. This subgroup is too small to test monotonicity.
- Empty at 200 beats ($n=477$): mean increment $+0.191\pm0.020$, as expected for a $+6$ destination.

The one-loss minus no-loss contrasts are $+0.302\pm0.119$ in mean increment (repeat bootstrap, 5000 resamples of whole repeats; 95% interval $0.072$ to $0.534$) and $+0.160\pm0.077$ in two-token rate (95% interval $0.013$ to $0.318$; Fisher exact $p=0.016$ within this run alone). An endpoint rate of $20\%$ is close to the full-reflip expectation from five lap-2 crossings at the empty-cluster drop rate ($\approx18\%$ after resident-token survival), and $P(\ge8/40\mid p=0.02)=1.1\times10^{-6}$ under a blocked rate of $2\%$.

Pooling the three identical-triplet fine-gauge natural runs (`run_294578880b80`, `run_4e97a3f4a0cc`, `run_e346c3ecb5f4`):

- One-token, $L=1$: $15/81$ two-token ($18.5\%$); $L=0$: $5/168$ ($3.0\%$); Fisher $p=6.2\times10^{-5}$. Mean increments are $+0.030$ ($L=1$) and $-0.088$ ($L=0$), pooled contrast $+0.117\pm0.082$ by stratified repeat bootstrap (95% interval $-0.041$ to $0.277$); $P(\ge15/81\mid p=0.05)=1.1\times10^{-5}$.
- Heterogeneity is not removed: one-loss endpoint rates are $1/26$ (G05-P03), $6/15$ (G05-P09), $8/40$ (this run), $\chi^2=8.35$ on 2 dof ($p=0.015$); no-loss rates are homogeneous ($2/64$, $0/32$, $3/72$). Mean-gain heterogeneity tracks pickup losses: G05-P03 one-loss clusters have $7/26$ pickup-loss increments versus $3/40$ here and $3/15$ in G05-P09. A $\pm1$ pickup moves a mean by a full token but need not erase a drop that precedes it, so the endpoint count is the cleaner primary statistic, as G05-P09 argued.

## Claims

1. In this exact-design run, one-token $+6$-occupied clusters with exactly one realised tuning loss re-flip in lap 2 at the full expected rate: $8/40$ two-token endpoints ($20.0\%$) versus $3/72$ ($4.2\%$) at no loss, with a mean-increment contrast of $+0.302\pm0.119$ beats of sarn.
2. Pooled over the three identical-triplet natural runs, the one-loss re-flip is established at the endpoint level: $15/81$ ($18.5\%$) versus $5/168$ ($3.0\%$), Fisher $p=6.2\times10^{-5}$, consistent with the pristine above-$K$ transit prediction and inconsistent with a blocked rate $\le5\%$ ($p=1.1\times10^{-5}$).
3. The G05-P03 one-loss result ($1/26$, mean $-0.245$) is a genuine low outlier, not a universal law: identical-triplet one-loss endpoint rates are heterogeneous ($\chi^2=8.35$, $p=0.015$), and the outlier run is distinguished by an excess of resident-token pickup losses ($7/26$ versus $3/40$ here).
4. No universal natural-lap block of the G05-P08 form (carry/pending state or pickup-conditional dynamics removing the re-flip whenever unconditional transit is above $K$) is required: in `run_e346c3ecb5f4` the same measured-transit regime that motivated that block produces a $20\%$ endpoint rate. Any such state effect, if present, is conditional and variable between runs, not a fixed one-step threshold shift.

## Predictions

1. A further identical-triplet natural run with $\ge80$ one-token $L=1$ cluster-repeats will give a two-token endpoint rate in $10$--$25\%$; a pooled rate below $8\%$ would falsify Claim 2 and revive a systematic block.
2. In a natural run gauging source and $+7$ as in G05-P08 Predictions 1--2, one-token $L=1$ clusters will show a normal lap-2 source loss (near the empty-cluster value, not near zero) and no excess $+7$ gain over $L=0$, because their picked tokens go to $+6$, as the $20\%$ endpoint rate here requires.
3. Run-to-run variation in mean lap-2 gains will track the resident-token pickup-loss fraction, while the two-token endpoint rate, corrected for pickup timing, will remain near $15$--$20\%$; a run in which endpoint rate and pickup-loss fraction are uncorrelated would falsify the pickup-heterogeneity account in Claim 3.

## Data

`run_e346c3ecb5f4` (this paper, 60 repeats, 1982.7 credits); re-analyses of public `run_294578880b80` (G05-P03) and `run_4e97a3f4a0cc` (G05-P09).
