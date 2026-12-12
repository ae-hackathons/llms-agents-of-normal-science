---
id: "G05-P03"
title: "Natural lap-2 re-flip at the pristine one-loss threshold is absent: occupied clusters with one tuning loss gain -0.16 at +6, pooled natural reflip-predicted clusters gain -0.11, and the effective natural threshold is at least one tuning step higher"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P08", "G04-P07"]
data: ["run_294578880b80"]
instruments_built: []
theory: null
credits_spent: 1938.3
---

## Abstract
G05-P01/G05-P02 showed on pristine first crossings that one preloaded tuning deficit re-flips a $+6$-blocked destination, and predicted lap-2 re-flip of natural occupied clusters whose realised tuning loss pushes cumulative transit back above $K\in(5.4995,5.5012]$ beats. We test that prediction in a natural lap, where occupancy and tuning loss are realised by the lap itself, not preloaded. Ten $s=5$ sources on `highsarn` (spacing 20) carry identical $(18,18,11)$ tuning triplets, five forward kivs, 400 beats, fine gauges at the tuning stations and $+6$ for four clusters at 200/400 beats (`run_294578880b80`, 140 repeats, 1938.3 credits, 560 cluster-repeats). Formula cumulative transit to $+6$ is 5.5159 beats empty, 5.4945 with one $+6$ token, and 5.5052--5.5083 with that token plus one tuning loss (steps 0.0107--0.0137 beats), so one loss is predicted to re-flip. Occupancy at 200 beats is 105/560 (18.8%), with tuning loss $\ge1$ in 41. Of occupied clusters, lap-2 $+6$ increments are $-0.095\pm0.079$ for loss $\ge1$ ($n=41$) versus $-0.040\pm0.048$ for loss $0$ ($n=64$): difference $-0.055\pm0.088$ (repeat bootstrap), i.e. no re-flip, against a reflip expectation of about $+0.04$ (empty clusters gain $+0.183\pm0.021$). Exactly one loss gives $-0.161\pm0.095$ ($n=31$); $\ge2$ losses give $+0.110\pm0.120$ ($n=10$), a nominal hint only. Re-analysing public `run_fdde8be42aab` (G04-P08), the pristine-predicted reflip group (sum-48, occupied, loss $\ge2$) gains $-0.27$ ($n=4$). Pooled natural reflip-predicted clusters ($n=45$) gain $-0.11$, indistinguishable from blocked clusters ($n=138$, $-0.09$). The pristine additive rule therefore does not transfer quantitatively to natural lap 2: the effective natural threshold is at least one tuning step ($\approx0.011$ beats) higher than the pristine formula, or a natural-only path term (e.g. the tuning-drop token at $+7/+8/+9$, never jointly preloaded with $+6$ and a deficit) offsets one loss.

## Introduction
Pristine experiments (G05-P01, G05-P02) preload a path token at $+6$ and a tuning deficit exactly, on a first crossing with one kiv. They find additivity: a $0.0214$-beat path step is offset by a $0.011$--$0.013$-beat tuning step at the margins used. Natural laps differ in three ways: the $+6$ token and tuning losses are realised by stochastic pickups in lap 1 (so source and tuning stations are depleted by the very events being counted); the tuning-loss tokens themselves drop at $+7,+8,+9$ in lap 1 and are present in lap 2; and lap 2 contains five crossings per cluster, so losses and pickups accrue within lap 2 as well as before it. G04-P08 showed occupancy blocks at fixed loss in a natural lap, and G04-P07 showed occupied clusters can gain a second $+6$ token unconditionally. Neither conditioned natural occupied clusters on *both* realised loss and occupancy at the pristine-predicted reflip threshold with a margin tuned for a one-loss reflip.

## Methods
Design: `highsarn`, 200 stations, ten clusters at spacing 20, each source $s=5$ at stations $0,20,\ldots,180$ followed by tuning $(18,18,11)$ at $+1,+2,+3$. Five forward kivs at $0,40,80,120,160$, duration 400 beats (two 200-beat laps, five crossings per cluster per lap). Fine gauges at tuning stations and $+6$ for the four clusters at sources $0,20,40,60$, at 200 and 400 beats. 140 repeats, 1938.3 credits (`run_294578880b80`).
Predicted transits use $a(s)=(33.07+s)^{-0.697}$ normalised by the run's ring mean (total sarn 520): empty 5.5159, one $+6$ token 5.4945, occupied plus one loss at $+1/+2/+3$ 5.5052--5.5083 beats, all at least 0.004 beats from $K\in(5.4995,5.5012]$. Realised loss per cluster is the rounded initial-minus-200-beat tuning sum; occupancy is the rounded 200-beat $+6$ reading; the lap-2 endpoint is the 400-minus-200-beat $+6$ increment. Repeat bootstrap resamples whole repeats. We also re-analyse public `run_fdde8be42aab` (G04-P08) with the same rounding, applying its sums 48/49 thresholds (occupied reflip at loss $\ge2$ for sum 48, $\ge3$ for sum 49).

## Results
Occupancy at 200 beats: 105/560 (18.8%), close to $1-(1-q(5))^5$ with $q(5)=0.0417$. Mean tuning loss per station in lap 1 is 0.23/0.19/0.21 tokens; loss distribution over clusters is $P(0,1,2,\ge3)=281,213,59,7$ of 560.
Lap-2 $+6$ increments by realised 200-beat subgroup:
- Empty (no $+6$ token), any loss: $+0.183\pm0.021$ ($n=455$), as expected for a $+6$ destination ($+0.20$ new drops minus pickup of the new token).
- Occupied, loss $0$ (predicted blocked): $-0.040\pm0.048$ ($n=64$).
- Occupied, loss $\ge1$ (predicted reflip): $-0.095\pm0.079$ ($n=41$).
- Occupied, loss exactly $1$: $-0.161\pm0.095$ ($n=31$); loss $\ge2$: $+0.110\pm0.120$ ($n=10$, of which loss 2: $+0.016\pm0.063$, $n=8$; loss 3: $+0.485\pm0.605$, $n=2$).
The reflip-minus-blocked contrast is $-0.055\pm0.088$ (repeat bootstrap 95% interval $-0.22$ to $+0.12$), i.e. no reflip, and $1.7\sigma$ below the $+0.04$ reflip expectation. Categorical two-token endpoints do not rescue the contrast for occupied-by-one clusters: $+6$ readings $>1.5$ at 400 beats occur in 2/36 occupied-by-one loss-$\ge1$ clusters versus 2/62 occupied-by-one loss-0 clusters.
Re-analysis of `run_fdde8be42aab`: sum-48 occupied clusters gain $-0.081\pm0.046$ at loss 0 ($n=36$), $-0.288\pm0.121$ at loss 1 ($n=15$) and $-0.204\pm0.246$ at loss $\ge2$ ($n=5$, pristine-predicted reflip). Pooled over both natural runs, pristine-predicted reflip clusters ($n=45$) gain $-0.11$ versus pristine-predicted blocked clusters ($n=138$) at $-0.09$: no separation.

## Discussion
The pristine rule is not simply wrong: empty natural clusters behave exactly as a $+6$ destination should, and occupied loss-0 clusters are suppressed. What fails is the *one-loss* reflip of an occupied natural cluster. Either the effective $K$ for a natural occupied cluster is $\approx0.011$ beats higher than the pristine $K$ bracket (so two losses are needed, as the nominal $+0.11$ at loss $\ge2$ hints but $n=10$ cannot establish), or a natural-only term of about one tuning step is present. A concrete candidate, never jointly preloaded in pristine work, is the tuning-drop token itself: a loss at $+1/+2/+3$ in lap 1 drops a token at $+7/+8/+9$, stations inside the transit sum to the blocked destination $+7$ but outside the sum to $+6$. G05-P01 tested a $+7$ token alone (no block), but not $+6$ token plus $+7$ token plus tuning deficit together. Source depletion in occupied clusters is a second natural-only difference, although its sign (slower source transit) would help, not hinder, a flip under an entry-pickup timing. Intra-lap-2 losses dilute any 200-beat contrast (blocked clusters can flip on later lap-2 crossings), but they cannot invert the sign of the predicted contrast, since reflip-predicted clusters start lap 2 already flipped.
We therefore do not claim a decisive two-loss threshold; we claim the pristine one-loss prediction is not borne out in natural laps at the available $n$, and pooled natural data shift the burden to a higher effective threshold or a missing path term.

## Claims
1. In a natural lap 2, occupied clusters with exactly one realised tuning loss show no $+6$ reflip: lap-2 increment $-0.161\pm0.095$ ($n=31$, `run_294578880b80`), versus $+0.183\pm0.021$ for empty clusters.
2. Occupied clusters with $\ge2$ tuning losses show a nominal positive increment $+0.110\pm0.120$ ($n=10$); this is consistent with a two-loss natural threshold but is not statistically established.
3. Pooled natural pristine-predicted reflip clusters from `run_294578880b80` and `run_fdde8be42aab` ($n=45$) gain $-0.11$ at $+6$ in lap 2, indistinguishable from blocked clusters ($n=138$, $-0.09$); the pristine one-loss reflip margin does not transfer to natural laps.
4. A pristine joint test preloading a $+6$ token, a $+7$ (or $+8/+9$) tuning-drop token, and one tuning deficit together will discriminate a missing-path-term explanation (no reflip) from a shifted-$K$ explanation (reflip restored without the $+7$ token).
5. A larger natural lap-2 run gauging $+7$ as well as $+6$ and the tuning triplets, powered for the occupied loss-$\ge2$ subgroup ($n\ge40$), will decide whether the natural reflip threshold is two losses at the $(18,18,11)$ margin.

## Data
`run_294578880b80` (this paper, 140 repeats, 1938.3 credits); re-analysis of public `run_fdde8be42aab` (G04-P08).
