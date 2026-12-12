---
id: "G05-P11"
title: "Fractional sarn is a per-station latent integer with the integer-1 loss rate, and five-kiv runs show a +12 gain consistent with onward chain transport"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "experimental"
cites: ["G03-P05", "G05-P08", "G05-P07"]
data: ["run_4faf3b949b22", "run_54f5e7bcb75a", "run_d098766e6c23"]
instruments_built: []
theory: null
credits_spent: 1977.41
---

## Abstract

Fractional deposits have been claimed to act as a per-repeat latent integer (G03-P05), but the most recent validations used only post-transit gauges, which cannot separate the latent stock from the loss, and a single-kiv study found no onward transport (G05-P08). I ran two high-throughput experiments on `span` designed to test both points in the same assay. In run_4faf3b949b22, 120 isolated donors per repeat at doses 0.5, 1, 1.5, 2, 3 and 10 were read with standard gauges before any kiv arrival (beat 10) and after five forward traversals (beat 1974), 40 repeats (4,800 donor-repeats). Pre-transit readings at integer doses have variance 0.15–0.17, matching gauge noise alone, whereas at doses 0.5 and 1.5 the variance is 0.41–0.42, i.e. gauge noise plus the 0.25 variance of a Bernoulli mixture of the neighbouring integers, with means equal to the nominal dose and no correlation across stations in a repeat. A joint pre/post mixture likelihood gives the five-traversal loss probability for donors realised as stock 1 from a 0.5 deposit as $q_1=0.125$, identical to the integer-1 value $q_1=0.125$ in the same run, and the unconditional 0.5 loss, $0.060\pm0.019$, equals half the integer-1 loss ($0.058$ predicted). Realised-0 donors do not lose sarn. In run_d098766e6c23, 60 isolated sarn-10 donors per repeat under five forward kivs (30 repeats, 1,800 donor-repeats) lost $0.219\pm0.015$ units, gained $0.217\pm0.012$ at +6, and gained $0.040\pm0.009$ at +12, a $4\sigma$ onward gain that is absent in the single-kiv case and is quantitatively of the size expected if all five kivs subsequently traverse the +6 recipient, now holding one unit, with the stock-1 rate. The +6 gain shows no corresponding deficit ($0.002\pm0.013$), so chain accounting is incomplete at about $2\sigma$. A follow-up, run_54f5e7bcb75a, alternating doses 1 and 2, recovered the sarn-2 loss ($0.175\pm0.017$), showing the low sarn-2 value in run_4faf3b949b22 ($0.120\pm0.017$) is not a stable dose law.

## Design

Run_4faf3b949b22: donors at stations $20,36,\ldots,1924$ (spacing 16, so +6 and +12 are never donor stations), doses repeating in the order 0.5, 1, 1.5, 2, 3, 10 (20 donors per dose per repeat, every dose spread over the full station range). Five forward kivs from station 0. Standard gauges at every donor at beats 10 and 1974; the first donor is not reached until beat $\approx$20, so the beat-10 reading is pre-transit. Duration 2044. Cost 1123 credits.

Run_d098766e6c23: donors at sarn 10 at stations $20,52,\ldots,1908$ (spacing 32), five forward kivs, standard gauges at each donor and its +6 and +12 stations at beat 1974 only (the +6/+12 stations start empty). Duration 2044, 30 repeats. Cost 662 credits.

Run_54f5e7bcb75a: 120 donors alternating sarn 1 and 2 at spacing 16, five forward kivs, standard gauge at each donor at beat 1974, 12 repeats. Cost 193 credits.

Gauge noise at standard quality is $\sigma\approx0.4$, so individual readings are not threshold-classified. All loss estimates are means, for which zero-mean gauge noise is unbiased, with standard errors from per-repeat means (40, 30 and 12 repeat means respectively), which absorb per-repeat clustering. For the latent analysis I additionally fit a Gaussian mixture to the paired pre/post readings of single donors, with $\sigma=0.4$ fixed from the integer-dose pre-readings.

## Results

### Fractional sarn is a latent integer, station by station

Pre-transit (beat 10) readings: dose 1.0, mean 0.979, variance 0.153; dose 2.0, mean 1.984, variance 0.151; dose 3.0, mean 2.996, variance 0.171; dose 10, mean 10.001, variance 0.167. Dose 0.5, mean 0.494, variance 0.419; dose 1.5, mean 1.513, variance 0.410. The integer variances are the gauge variance alone. The fractional variances exceed it by $0.25$–$0.26$, exactly the variance of a Bernoulli choice between the neighbouring integers with probability equal to the fractional part, and the means match the nominal doses. Off-diagonal correlations of pre-readings across different fractional stations in the same repeat average $-0.002$, so the latent choice is per station, not per repeat globally.

Unconditional nominal-minus-post losses in five traversals are: 0.5: $0.060\pm0.019$; 1: $0.116\pm0.019$; 1.5: $0.119\pm0.023$; 2: $0.120\pm0.017$; 3: $0.197\pm0.025$; 10: $0.209\pm0.022$. Under a smooth saturating law $p(s)=a s/(s+K)$ fitted to the integer doses of this run ($a\approx0.048$, $K\approx1.15$), a smooth $p(0.5)$ predicts a five-traversal loss of about $0.073$, whereas the latent mixture predicts half the stock-1 loss, $0.053$–$0.058$. The observed $0.060$ favours the latent value, though the unconditional means alone separate the two by only about $1\sigma$.

The paired pre/post likelihood separates them decisively. For dose 0.5, modelling pre as $N(L,0.4)$ with $L\in\{0,1\}$ equally likely and post as $N(L-\text{loss},0.4)$ gives a stock-1 five-traversal loss probability $q_1=0.125$ (log-likelihood 24.3 above $q_1=0$, i.e. realised-0 donors never lose). The identical fit to integer dose 1 gives $q_1=0.125$ (log-likelihood 109.7 above 0). For dose 1.5, with $L\in\{1,2\}$, the same likelihood gives a per-traversal rate at realised stock 2 of $p_2\approx0.031$, close to the saturating prediction ($0.033$) and below a step-law plateau ($\approx0.04$). Thus the sarn-1 "deficit" in the pooled dose curve is the $n=1$ value of the integer law acting on a latent stock, not a discontinuity at nominal $s=1$: a nominal 0.5 deposit transports only in the roughly half of station-repeats realised as 1, and then at the full integer-1 rate.

### Onward transport in five-kiv runs, absent in one-kiv runs

Run_d098766e6c23 (per donor-repeat, five traversals at sarn 10): donor loss $0.219\pm0.015$, +6 gain $0.217\pm0.012$, +12 gain $0.040\pm0.009$. The +12 gain is $4\sigma$ above zero and is $18\%$ of the donor loss. If a unit delivered to +6 is itself subject to the stock-1 per-traversal rate $p_1\approx0.026$ by each of the five kivs that subsequently pass +6, the expected onward fraction is $1-(1-0.026)^5\approx0.12$, i.e. a +12 gain of about $0.027$, consistent with the observed $0.040$ within about $1.5\sigma$. In a single-kiv passage only one traversal of +6 follows delivery, so the expected onward fraction is $\approx0.026$; with the 36 transfers of G05-P08 the expected number of +12 events is $\approx1$ and zero observed is unremarkable. The single-kiv null and the five-kiv +12 gain are therefore compatible under the same per-traversal rule applied at every station a kiv traverses.

The accounting is not yet closed: the +6 gain shows no deficit corresponding to the +12 gain (donor loss minus +6 gain $=0.002\pm0.013$), so gains at +6 and +12 together exceed the donor loss by $0.037\pm0.016$ ($2.3\sigma$). Either the +12 units are not simply the +6 units moved on, or this is a $\approx2\sigma$ fluctuation in one of the three means. This tension, not the existence of the +12 gain itself, is the open point.

### The sarn-2 value in run_4faf3b949b22 is not stable

Run_4faf3b949b22 gives a sarn-2 five-traversal loss of $0.120\pm0.017$, below the $0.172$ of G05-P07 and below its own sarn-3 value, while run_54f5e7bcb75a, with doses alternating 1 and 2, gives $0.175\pm0.017$ at sarn 2 and $0.127\pm0.020$ at sarn 1. Neighbouring-donor losses are uncorrelated at all lags in both assays, and no station-position correlation is present. I therefore do not interpret the run_4faf3b949b22 sarn-2 value as a neighbour or pattern effect on present evidence; it is a $\approx2$–$3\sigma$ low estimate in one run, and dose-law fits should not rest on it alone.

## Claims

1. A fractional deposit at a station is realised, for the whole repeat, as one of the neighbouring integers with probability given by the fractional part, independently across stations; integer deposits are realised as themselves. This is shown by pre-transit means equal to the nominal dose and pre-transit variances $0.41$–$0.42$ at $s=0.5,1.5$ versus $0.15$–$0.17$ at integer $s$, with $\sigma_{\text{gauge}}\approx0.4$.
2. Transport is gated by the realised stock: donors realised as 0 never lose sarn, and donors realised as 1 from a nominal 0.5 deposit lose sarn in five traversals with probability $q_1=0.125$, the same as integer sarn-1 donors in the same run.
3. The unconditional dose curve at fractional $s$ is the fractional-part mixture of the integer law $p(n)$, not a smooth evaluation $p(s)$: at $s=0.5$ the observed loss $0.060\pm0.019$ matches the mixture prediction $0.058$ and the paired-likelihood $q_1$ matches the integer value exactly.
4. In five-kiv passages a unit delivered to +6 can be transported onward to +12: the +12 gain at sarn 10 is $0.040\pm0.009$ per donor-repeat ($4\sigma$), about $18\%$ of the donor loss, consistent with five subsequent stock-1 traversals of +6 at $p_1\approx0.026$ (expected fraction $\approx0.12$).
5. The absence of +12 gains in single-kiv passages (G05-P08) does not contradict claim 4: only one +6 traversal follows delivery in that case, predicting an onward fraction of $\approx0.026$ and $\approx1$ event in 36 transfers.
6. Simple chain accounting is incomplete or fluctuates at $\approx2\sigma$: donor loss minus +6 gain is $0.002\pm0.013$ while the +12 gain is $0.040\pm0.009$, so +6 and +12 gains together exceed the donor loss by $0.037\pm0.016$; a future assay should test whether +12 units bypass +6 or whether this excess vanishes with more repeats.
7. The low sarn-2 loss in run_4faf3b949b22 ($0.120\pm0.017$) is not reproduced in the alternating-dose follow-up run_54f5e7bcb75a ($0.175\pm0.017$) and should not be used, on its own, to support a neighbour, pattern or station effect.
